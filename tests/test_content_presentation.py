from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "app" / "static"
DOCS = ROOT / "docs"


class ContentPresentationTests(unittest.TestCase):
    def setUp(self):
        self.html = (STATIC / "index.html").read_text(encoding="utf-8")
        self.renderer = (STATIC / "content-presentation.js").read_text(encoding="utf-8")
        self.styles = (STATIC / "content-presentation.css").read_text(encoding="utf-8")
        self.templates = (STATIC / "content-templates.js").read_text(encoding="utf-8")

    def test_shared_assets_are_wired_into_application_shell(self):
        self.assertIn('/content-presentation.css', self.html)
        self.assertIn('/content-presentation.js', self.html)
        self.assertIn('/content-templates.js', self.html)
        self.assertIn('window.AMSContent.render(source)', self.html)

    def test_prompt_lab_uses_shared_renderer(self):
        self.assertIn('class="ams-content prompt-content"', self.html)
        self.assertIn('renderLessonContent(p.content)', self.html)

    def test_renderer_supports_learning_callouts(self):
        for marker in (
            "ams-callout-definition", "ams-callout-example",
            "ams-callout-error", "ams-callout-task",
            "ams-callout-acceptance", "ams-callout-warning"
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.renderer + self.styles)

    def test_renderer_supports_interactive_flowcharts(self):
        for marker in (
            "renderDiagram", "flowchart", "ams-diagram-svg",
            "data-diagram-node", "data-diagram-select",
            'tabindex="0"', "aria-pressed"
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.renderer)
        self.assertIn(".ams-diagram-canvas", self.styles)

    def test_renderer_creates_heading_anchors_for_toc(self):
        self.assertIn("data-reading-heading", self.renderer)
        # The reader creates separate panel/modal TOCs at render time.
        self.assertIn('lesson-toc-"+suffix', self.html)
        self.assertIn("data-heading-link", self.html)
        self.assertIn("is-active", self.html)

    def test_reading_progress_and_position_are_persisted_locally(self):
        self.assertIn('class="lesson-reading-progress"', self.html)
        self.assertIn(".lesson-reading-progress{position:relative;top:auto", self.styles)
        self.assertIn("height:4px;margin:0 0 24px", self.styles)
        self.assertIn("z-index:auto", self.styles)
        # Position is scoped by locale and lesson ID in the unified curriculum.
        self.assertIn("function readingStorageKey(id)", self.html)
        self.assertNotIn("lesson-version-controls", self.html)
        self.assertNotIn("Stack A", self.html)
        self.assertNotIn("Stack B", self.html)
        self.assertIn('localStorage.getItem(key)', self.html)
        self.assertIn('localStorage.setItem(key', self.html)
        self.assertIn('readingStorageKey(l.id)+(isModal?":modal":":page")', self.html)
        self.assertIn("target.onscroll=update", self.html)

    def test_academy_lessons_open_in_side_panel_and_support_fullscreen_navigation(self):
        self.assertIn('id="academy-lesson-panel"', self.html)
        self.assertIn('class="panel lesson-panel-reader"', self.html)
        self.assertIn('function openLessonFullscreen()', self.html)
        self.assertIn('async function navigateLesson(direction,fullscreen=true)', self.html)
        self.assertIn('navigateLesson(-1,true)', self.html)
        self.assertIn("lesson-next-'+position", self.html)
        self.assertIn('nextLessonButton("top",true)', self.html)
        self.assertIn('nextLessonButton("bottom",isModal)', self.html)
        self.assertIn('renderLessonInto("academy-lesson-panel"', self.html)
        self.assertIn('renderLessonInto("lesson-modal-body"', self.html)
        self.assertIn(".lesson-panel-reader", self.styles)

    def test_bilingual_template_registry_has_seven_document_types(self):
        for template_id in (
            'id:"course"', 'id:"module"', 'id:"lesson"', 'id:"article"',
            'id:"research"', 'id:"technical"', 'id:"assignment"'
        ):
            with self.subTest(template=template_id):
                self.assertIn(template_id, self.templates)
        self.assertIn('content:{', self.templates)
        self.assertIn('window.AMSTemplates', self.templates)
        self.assertIn('AMSTemplates.list', self.html)
        self.assertIn('AMSTemplates.get', self.html)

    def test_template_library_is_available_in_academy(self):
        self.assertIn('id="show-content-templates"', self.html)
        self.assertIn('id="content-template-panel"', self.html)
        self.assertIn('id="content-template-select"', self.html)
        self.assertIn('id="copy-content-template"', self.html)
        self.assertIn('initContentTemplates()', self.html)

    def test_renderer_escapes_text_and_restricts_urls(self):
        self.assertIn("escapeHTML", self.renderer)
        self.assertIn('safeURL(url,"link")', self.renderer)
        self.assertIn('safeURL(image[2],"image")', self.renderer)
        self.assertIn('rel="noopener noreferrer"', self.renderer)

    def test_theme_and_responsive_styles_remain_available(self):
        self.assertIn('id="theme-toggle"', self.html)
        self.assertIn('localStorage.setItem("ams-theme"', self.html)
        self.assertIn(':root[data-theme="light"]', self.styles)
        self.assertIn('@media(max-width:900px)', self.styles)
        self.assertIn('@media(max-width:740px)', self.styles)

    def test_authoring_documentation_exists(self):
        doc = (DOCS / "CONTENT_EXPERIENCE.md").read_text(encoding="utf-8")
        self.assertIn("Interactive diagrams", doc)
        self.assertIn("Editorial template library", doc)
        self.assertIn("not full Mermaid compatibility", doc)


if __name__ == "__main__":
    unittest.main()
