/* AMS Content Presentation Engine v2 — safe Markdown, callouts and interactive diagrams. */
(function(){
"use strict";
let diagramSequence=0;
const escapeHTML=function(value){return String(value==null?"":value).replace(/[&<>"']/g,function(ch){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]})};
const safeURL=function(value,kind){
 const raw=String(value||"").trim();
 if(/^https:\/\//i.test(raw)||/^http:\/\//i.test(raw))return raw;
 if(kind==="image"&&/^\/(?!\/)[a-zA-Z0-9_./?%#=&+-]*$/.test(raw))return raw;
 if(kind==="link"&&/^(mailto:|tel:)/i.test(raw))return raw;
 return null;
};
const slugify=function(value){return String(value||"section").toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g,"").replace(/[^a-z0-9а-яё]+/gi,"-").replace(/^-|-$/g,"")||"section"};
const inline=function(source){
 let text=escapeHTML(source);
 text=text.replace(/\x60([^\x60]+)\x60/g,"<code>$1</code>");
 text=text.replace(/\[([^\]]+)\]\((https?:\/\/[^ )]+|mailto:[^ )]+|tel:[^ )]+)(?:\s+"([^"]*)")?\)/gi,function(_,label,url,title){
  const safe=safeURL(url,"link");if(!safe)return label;
  return '<a href="'+escapeHTML(safe)+'" title="'+escapeHTML(title||"")+'" target="_blank" rel="noopener noreferrer">'+label+"</a>";
 });
 text=text.replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>").replace(/__(.+?)__/g,"<strong>$1</strong>");
 text=text.replace(/~~(.+?)~~/g,"<del>$1</del>");
 text=text.replace(/(?<!\*)\*([^*]+)\*(?!\*)/g,"<em>$1</em>").replace(/(?<!_)_([^_]+)_(?!_)/g,"<em>$1</em>");
 return text;
};
const tableCells=function(line){return line.trim().replace(/^\|/,"").replace(/\|$/,"").split("|").map(function(x){return x.trim()})};
const tableRule=function(line){return line.trim().startsWith("|")&&line.trim().endsWith("|")&&tableCells(line).every(function(cell){return /^:?-{3,}:?$/.test(cell)})};
const labels={
 en:{NOTE:"Note",TIP:"Tip",IMPORTANT:"Important",WARNING:"Warning",CAUTION:"Caution",DEFINITION:"Definition",EXAMPLE:"Example",ERROR:"Common error",TASK:"Practical task",ACCEPTANCE:"Acceptance criteria"},
 ru:{NOTE:"Примечание",TIP:"Совет",IMPORTANT:"Важно",WARNING:"Предупреждение",CAUTION:"Осторожно",DEFINITION:"Определение",EXAMPLE:"Пример",ERROR:"Типичная ошибка",TASK:"Практическое задание",ACCEPTANCE:"Критерии приёмки"}
};
const currentLocale=function(){try{return localStorage.getItem("ams-academy-locale")==="ru"?"ru":"en"}catch(_){return "en"}};
const renderCallout=function(type,body){
 const kind=type.toUpperCase(),locale=currentLocale(),label=(labels[locale]&&labels[locale][kind])||kind;
 return '<aside class="ams-callout ams-callout-'+kind.toLowerCase()+'" role="note"><div class="ams-callout-label">'+escapeHTML(label)+'</div><div class="ams-callout-body">'+body+"</div></aside>";
};
const renderDiagram=function(source){
 const lines=String(source||"").split("\n"),direction=(lines.find(function(line){return /^\s*(flowchart|graph)\s+(LR|RL|TB|TD|BT)\s*$/i.test(line)})||"flowchart LR").trim().split(/\s+/).pop().toUpperCase();
 const nodes=[],edges=[];
 const addNode=function(id,label){if(!nodes.some(function(node){return node.id===id}))nodes.push({id:id,label:label||id})};
 lines.forEach(function(line){
  const edge=line.match(/([A-Za-z0-9_-]+)\s*\[([^\]]+)\]\s*-->\s*([A-Za-z0-9_-]+)\s*\[([^\]]+)\]/);
  if(edge){addNode(edge[1],edge[2]);addNode(edge[3],edge[4]);edges.push([edge[1],edge[3]]);return}
  const node=line.match(/^\s*([A-Za-z0-9_-]+)\s*\[([^\]]+)\]\s*$/);
  if(node)addNode(node[1],node[2]);
 });
 if(!nodes.length)return '<div class="ams-diagram-fallback">Diagram syntax not recognized. Use flowchart LR and connections such as A[Input] --&gt; B[Output].</div>';
 const vertical=direction==="TB"||direction==="TD"||direction==="BT";
 const width=vertical?250:Math.max(250,nodes.length*190+30),height=vertical?nodes.length*112+35:142;
 const positions={},reverse=direction==="RL"||direction==="BT";
 nodes.forEach(function(node,index){const slot=reverse?nodes.length-1-index:index;positions[node.id]=vertical?{x:48,y:18+slot*112}:{x:20+slot*190,y:35}});
 const marker="ams-arrow-"+(++diagramSequence),parts=['<svg class="ams-diagram-svg" viewBox="0 0 '+width+" "+height+'" role="group" aria-label="Interactive process diagram"><defs><marker id="'+marker+'" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3 z" fill="currentColor"></path></marker></defs>'];
 edges.forEach(function(edge){
  const a=positions[edge[0]],b=positions[edge[1]];if(!a||!b)return;
  const forward=vertical?a.y<b.y:a.x<b.x;
  const x1=vertical?a.x+76:(forward?a.x+152:a.x-10),y1=vertical?(forward?a.y+58:a.y-10):a.y+29,x2=vertical?b.x+76:(forward?b.x-10:b.x+152),y2=vertical?(forward?b.y-10:b.y+58):b.y+29;
  parts.push('<path class="ams-diagram-edge" d="M'+x1+" "+y1+" L"+x2+" "+y2+'" marker-end="url(#'+marker+')"></path>');
 });
 nodes.forEach(function(node){
  const p=positions[node.id],label=String(node.label),words=label.split(/\s+/),chunks=[];let current="";
  words.forEach(function(word){if((current+" "+word).trim().length>19&&current){chunks.push(current);current=word}else current=(current+" "+word).trim()});if(current)chunks.push(current);
  const text=chunks.slice(0,2).map(function(chunk,index){return '<tspan x="75" dy="'+(index===0?(chunks.length>1?-7:4):17)+'">'+escapeHTML(chunk)+'</tspan>'}).join("");
  parts.push('<g class="ams-diagram-node" data-diagram-node="'+escapeHTML(node.id)+'" tabindex="0" role="button" aria-label="'+escapeHTML(node.label)+'" aria-pressed="false"><rect x="'+p.x+'" y="'+p.y+'" width="152" height="58" rx="11"></rect><text x="'+(p.x+76)+'" y="'+(p.y+29)+'">'+text.replace(/x="75"/g,'x="'+(p.x+76)+'"')+"</text></g>");
 });
 parts.push("</svg>");
 const first=nodes[0];
 return '<div class="ams-diagram" data-diagram><div class="ams-diagram-heading">Interactive diagram <span>· select a step</span></div><div class="ams-diagram-canvas">'+parts.join("")+'</div><div class="ams-diagram-detail" aria-live="polite"><strong>'+escapeHTML(first.label)+'</strong><span> · '+escapeHTML(first.id)+'</span></div><ol class="ams-diagram-key">'+nodes.map(function(node){return '<li><button type="button" data-diagram-select="'+escapeHTML(node.id)+'">'+escapeHTML(node.label)+'</button></li>'}).join("")+"</ol></div>";
};
const render=function(source){
 const lines=String(source||"").replace(/\r\n?/g,"\n").split("\n");
 const out=[];let paragraph=[],list=null,code=null,codeLanguage="",headingCounts={};
 const closeList=function(){if(list){out.push("</"+list+">");list=null}};
 const flushParagraph=function(){if(paragraph.length){out.push("<p>"+paragraph.map(inline).join("<br>")+"</p>");paragraph=[]}};
 const flushText=function(){flushParagraph();closeList()};
 for(let i=0;i<lines.length;i++){
  const raw=lines[i],line=raw.trim();
  if(code!==null){
   if(/^\x60\x60\x60/.test(line)){
    if(codeLanguage.toLowerCase()==="mermaid"||codeLanguage.toLowerCase()==="ams-flow")out.push(renderDiagram(code.join("\n")));
    else{
     const lang=escapeHTML(codeLanguage||"Code"),payload=escapeHTML(code.join("\n"));
     out.push('<div class="ams-code-block"><div class="ams-code-toolbar"><span>'+lang+'</span><button type="button" class="ams-copy-code" aria-label="Copy code" data-copy-code>Copy</button></div><pre><code>'+payload+"</code></pre></div>");
    }
    code=null;codeLanguage="";continue;
   }
   code.push(raw);continue;
  }
  const fence=line.match(/^\x60\x60\x60([a-zA-Z0-9_+#.-]*)\s*$/);
  if(fence){flushText();code=[];codeLanguage=fence[1]||"Code";continue}
  if(!line){flushText();continue}
  const image=line.match(/^!\[([^\]]*)\]\(([^ )]+)(?:\s+"([^"]*)")?\)$/);
  if(image){
   flushText();const src=safeURL(image[2],"image");
   if(src){const alt=escapeHTML(image[1]),caption=escapeHTML(image[3]||image[1]);out.push('<figure class="ams-figure"><img src="'+escapeHTML(src)+'" alt="'+alt+'" title="'+caption+'" loading="lazy"><figcaption>'+caption+"</figcaption></figure>")}
   continue;
  }
  if(i+1<lines.length&&line.startsWith("|")&&tableRule(lines[i+1])){
   flushText();const headers=tableCells(line),align=tableCells(lines[i+1]).map(function(cell){return cell.startsWith(":")?(cell.endsWith(":")?"center":"left"):(cell.endsWith(":")?"right":"left")});
   let table='<div class="ams-table-wrap"><table class="ams-table"><thead><tr>';
   headers.forEach(function(cell,j){table+='<th style="text-align:'+(align[j]||"left")+'">'+inline(cell)+"</th>"});
   table+="</tr></thead><tbody>";i+=2;
   while(i<lines.length&&lines[i].trim().startsWith("|")&&lines[i].trim().endsWith("|")){
    const row=tableCells(lines[i]);table+="<tr>";
    headers.forEach(function(_,j){table+='<td style="text-align:'+(align[j]||"left")+'">'+inline(row[j]||"")+"</td>"});
    table+="</tr>";i++;
   }
   i--;table+="</tbody></table></div>";out.push(table);continue;
  }
  const heading=line.match(/^(#{1,4})\s+(.+)$/);
  if(heading){
   flushText();const level=heading[1].length+1,base=slugify(heading[2]);headingCounts[base]=(headingCounts[base]||0)+1;
   const id=base+(headingCounts[base]>1?"-"+headingCounts[base]:"");
   out.push('<h'+level+' id="section-'+id+'" data-reading-heading>'+inline(heading[2])+"</h"+level+">");continue;
  }
  if(/^([-*_])\1\1+$/.test(line)){flushText();out.push("<hr>");continue}
  if(line.startsWith(">")){
   flushText();const quote=[];
   while(i<lines.length&&lines[i].trim().startsWith(">")){quote.push(lines[i].trim().replace(/^>\s?/,""));i++}
   i--;const first=(quote[0]||"").match(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION|DEFINITION|EXAMPLE|ERROR|TASK|ACCEPTANCE)\]\s*(.*)$/i);
   if(first){
    const body=[first[2]].concat(quote.slice(1)).filter(Boolean).join("\n");
    out.push(renderCallout(first[1],render(body)));
   }else out.push("<blockquote>"+quote.map(inline).join("<br>")+"</blockquote>");
   continue;
  }
  const bullet=line.match(/^[-*+]\s+(.+)$/),numbered=line.match(/^\d+[.)]\s+(.+)$/);
  if(bullet||numbered){
   flushParagraph();
   const kind=bullet?"ul":"ol",item=(bullet||numbered)[1];
   if(list!==kind){closeList();out.push("<"+kind+">");list=kind}
   const task=item.match(/^\[([ xX])\]\s+(.+)$/);
   if(task)out.push('<li class="ams-task"><span class="ams-task-mark">'+(task[1].toLowerCase()==="x"?"✓":"○")+"</span>"+inline(task[2])+"</li>");
   else out.push("<li>"+inline(item)+"</li>");
   continue;
  }
  closeList();paragraph.push(line);
 }
 flushText();
 if(code!==null)out.push('<div class="ams-code-block"><pre><code>'+escapeHTML(code.join("\n"))+"</code></pre></div>");
 return out.join("\n");
};
const selectDiagramNode=function(root,id){
 const nodes=root.querySelectorAll("[data-diagram-node]");
 nodes.forEach(function(node){const selected=node.getAttribute("data-diagram-node")===id;node.classList.toggle("is-selected",selected);node.setAttribute("aria-pressed",String(selected))});
 const button=root.querySelector('[data-diagram-select="'+CSS.escape(id)+'"]');
 const detail=root.querySelector(".ams-diagram-detail");
 if(button&&detail){detail.textContent=button.textContent;const strong=document.createElement("strong");strong.textContent=button.textContent;detail.textContent="";detail.appendChild(strong)}
};
document.addEventListener("click",function(event){
 const node=event.target.closest("[data-diagram-node]"),button=event.target.closest("[data-diagram-select]");
 if(node){selectDiagramNode(node.closest("[data-diagram]"),node.getAttribute("data-diagram-node"));return}
 if(button){selectDiagramNode(button.closest("[data-diagram]"),button.getAttribute("data-diagram-select"));return}
 const copy=event.target.closest("[data-copy-code]");if(!copy)return;
 const block=copy.closest(".ams-code-block"),code=block&&block.querySelector("pre code");if(!code)return;
 const value=code.textContent||"",done=function(){copy.textContent="Copied";setTimeout(function(){copy.textContent="Copy"},1400)};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(value).then(done).catch(function(){copy.textContent="Copy failed"});
 else{const area=document.createElement("textarea");area.value=value;area.style.position="fixed";area.style.opacity="0";document.body.appendChild(area);area.select();try{document.execCommand("copy");done()}catch(_){copy.textContent="Copy failed"}area.remove()}
});
document.addEventListener("keydown",function(event){
 const node=event.target.closest&&event.target.closest("[data-diagram-node]");
 if(node&&(event.key==="Enter"||event.key===" ")){event.preventDefault();selectDiagramNode(node.closest("[data-diagram]"),node.getAttribute("data-diagram-node"))}
});
window.AMSContent={render:render,escapeHTML:escapeHTML,version:"2.0.0"};
})();