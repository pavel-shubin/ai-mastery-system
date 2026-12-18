from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "app" / "static"


class ContentPresentationTests(unittest.TestCase):
    def test_shared_assets_are_wired_into_application_shell(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        self.assertIn('/content-presentation.css', html)
        self.assertIn('/content-presentation.js', html)
        self.assertIn('window.AMSContent.render(source)', html)

    def test_prompt_lab_uses_shared_renderer(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        self.assertIn('class="ams-content prompt-content"', html)
        self.assertIn('renderLessonContent(p.content)', html)

    def test_renderer_supports_core_editorial_blocks(self):
        source = (STATIC / "content-presentation.js").read_text(encoding="utf-8")
        for marker in (
            "ams-code-block", "data-copy-code", "ams-table",
            "ams-figure", "ams-callout", "<blockquote>",
            "<strong>", "<em>", "<del>"
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, source)

    def test_renderer_escapes_text_and_restricts_urls(self):
        source = (STATIC / "content-presentation.js").read_text(encoding="utf-8")
        self.assertIn("escapeHTML", source)
        self.assertIn('safeURL(url,"link")', source)
        self.assertIn('safeURL(image[2],"image")', source)
        self.assertIn('rel="noopener noreferrer"', source)

    def test_theme_toggle_is_persistent_and_accessible(self):
        html = (STATIC / "index.html").read_text(encoding="utf-8")
        css = (STATIC / "content-presentation.css").read_text(encoding="utf-8")
        self.assertIn('id="theme-toggle"', html)
        self.assertIn('localStorage.setItem("ams-theme"', html)
        self.assertIn(':root[data-theme="light"]', css)
        self.assertIn('aria-pressed', html)


if __name__ == "__main__":
    unittest.main()
