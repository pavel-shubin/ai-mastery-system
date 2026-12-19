import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class StaticAcademyExportTests(unittest.TestCase):
    def test_export_contains_all_courses_lessons_locales_and_tracks(self):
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

        courses = payload["courses"]["en"]["foundation"]
        self.assertEqual(len(courses), 5)
        self.assertEqual(sum(course["lesson_count"] for course in courses), 44)
        self.assertEqual(len(payload["courses"]["ru"]["foundation"]), 5)
        self.assertIn("A2 — Prompt Engineering", [course["title"] for course in courses])

        a2 = next(course for course in courses if course["title"] == "A2 — Prompt Engineering")
        self.assertEqual(a2["track_mode"], "dual")
        self.assertEqual(a2["recommended_sequence"], "AB")
        self.assertEqual(len(a2["lessons"]), 10)

        first_lesson_id = str(a2["lessons"][0]["id"])
        self.assertTrue(payload["lessons"]["en"]["foundation"][first_lesson_id]["content"])
        self.assertTrue(payload["lessons"]["ru"]["foundation"][first_lesson_id]["content"])
        self.assertIn(first_lesson_id, payload["lessons"]["en"]["advanced"])
        self.assertIn("Stack B", payload["lessons"]["en"]["advanced"][first_lesson_id]["title"])


if __name__ == "__main__":
    unittest.main()
