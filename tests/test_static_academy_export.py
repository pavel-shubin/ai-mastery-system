import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StaticAcademyExportTests(unittest.TestCase):
    def test_export_contains_all_courses_lessons_and_locales_in_one_track(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "academy.sqlite"
            output = Path(directory) / "academy-data.json"
            env = os.environ.copy()
            env["DATABASE_URL"] = f"sqlite:///{database}"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_academy_static.py"),
                 "--output", str(output)],
                cwd=ROOT, env=env, check=True, capture_output=True, text=True,
            )
            payload = json.loads(output.read_text(encoding="utf-8"))

        courses = payload["courses"]["en"]["unified"]
        self.assertEqual(len(courses), 5)
        self.assertEqual(sum(course["lesson_count"] for course in courses), 44)
        self.assertEqual(len(payload["courses"]["ru"]["unified"]), 5)
        self.assertIn("A2 — Prompt Engineering", [course["title"] for course in courses])
        self.assertEqual(payload["schema_version"], 2)
        foundation = next(course for course in courses if course["title"] == "AI Foundations")
        first_foundation_id = str(foundation["lessons"][0]["id"])
        foundation_content = payload["lessons"]["en"]["unified"][first_foundation_id]["content"]
        self.assertNotIn("Advanced practice lab", foundation_content)
        self.assertNotIn("advanced_available", foundation)

        a2 = next(course for course in courses if course["title"] == "A2 — Prompt Engineering")
        self.assertEqual(len(a2["lessons"]), 10)

        first_lesson_id = str(a2["lessons"][0]["id"])
        self.assertTrue(payload["lessons"]["en"]["unified"][first_lesson_id]["content"])
        self.assertTrue(payload["lessons"]["ru"]["unified"][first_lesson_id]["content"])
        merged = payload["lessons"]["en"]["unified"][first_lesson_id]["content"]
        self.assertIn("Additional conceptual depth", merged)
        self.assertNotIn("Deep Track B", merged)
        self.assertEqual(merged.count("## Common mistakes"), 1)


if __name__ == "__main__":
    unittest.main()
