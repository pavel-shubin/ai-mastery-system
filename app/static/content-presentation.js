/* AMS Content Presentation Engine */
(function(){
 "use strict";
 const escapeHTML=function(value){return String(value==null?"":value).replace(/[&<>"']/g,function(ch){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]})};
 const safeURL=function(value,kind){
  const raw=String(value||"").trim();
  if(/^https?:\/\//i.test(raw))return raw;
  if(kind==="image"&&/^\/(?!\/)[a-zA-Z0-9_./?%#=&+-]*$/.test(raw))return raw;
  if(kind==="link"&&/^(mailto:|tel:)/i.test(raw))return raw;
  return null;
 };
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
 const render=function(source){
  const lines=String(source||"").replace(/\r\n?/g,"\n").split("\n");
  const out=[];let paragraph=[],list=null,code=null,codeLanguage="";
  const closeList=function(){if(list){out.push("</"+list+">");list=null}};
  const flushParagraph=function(){if(paragraph.length){out.push("<p>"+paragraph.map(inline).join("<br>")+"</p>");paragraph=[]}};
  const flushText=function(){flushParagraph();closeList()};
  for(let i=0;i<lines.length;i++){
   const raw=lines[i],line=raw.trim();
   if(code!==null){
    if(/^\x60\x60\x60/.test(line)){
     const lang=escapeHTML(codeLanguage||"Code"),payload=escapeHTML(code.join("\n"));
     out.push('<div class="ams-code-block"><div class="ams-code-toolbar"><span>'+lang+'</span><button type="button" class="ams-copy-code" aria-label="Copy code" data-copy-code>Copy</button></div><pre><code>'+payload+'</code></pre></div>');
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
   if(heading){flushText();const level=heading[1].length+1;out.push("<h"+level+">"+inline(heading[2])+"</h"+level+">");continue}
   if(/^([-*_])\1\1+$/.test(line)){flushText();out.push("<hr>");continue}
   if(line.startsWith(">")){
    flushText();const quote=[];
    while(i<lines.length&&lines[i].trim().startsWith(">")){quote.push(lines[i].trim().replace(/^>\s?/,""));i++}
    i--;const first=(quote[0]||"").match(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$/i);
    if(first){
     const type=first[1].toLowerCase(),body=[first[2]].concat(quote.slice(1)).filter(Boolean).map(inline).join("<br>");
     out.push('<aside class="ams-callout ams-callout-'+type+'"><div class="ams-callout-label">'+type.toUpperCase()+'</div><div>'+body+"</div></aside>");
    }else out.push("<blockquote>"+quote.map(inline).join("<br>")+"</blockquote>");
    continue;
   }
   const bullet=line.match(/^[-*+]\s+(.+)$/),numbered=line.match(/^\d+[.)]\s+(.+)$/);
   if(bullet||numbered){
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
  if(code!==null)out.push('<div class="ams-code-block"><div class="ams-code-toolbar"><span>'+escapeHTML(codeLanguage||"Code")+'</span></div><pre><code>'+escapeHTML(code.join("\n"))+"</code></pre></div>");
  return out.join("\n");
 };
 document.addEventListener("click",function(event){
  const button=event.target.closest("[data-copy-code]");if(!button)return;
  const block=button.closest(".ams-code-block"),code=block&&block.querySelector("pre code");if(!code)return;
  const value=code.textContent||"",done=function(){button.textContent="Copied";setTimeout(function(){button.textContent="Copy"},1400)};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(value).then(done).catch(function(){button.textContent="Copy failed"});
  else{const area=document.createElement("textarea");area.value=value;area.style.position="fixed";area.style.opacity="0";document.body.appendChild(area);area.select();try{document.execCommand("copy");done()}catch(_){button.textContent="Copy failed"}area.remove()}
 });
 window.AMSContent={render:render,escapeHTML:escapeHTML,version:"1.0.0"};
})();