"""Structural checks for the bilingual A2 Prompt Engineering curriculum."""
import re
import unittest

from app.prompt_engineering_content import PROMPT_ENGINEERING_LESSONS


class PromptEngineeringCurriculumTests(unittest.TestCase):
    def test_module_contains_ten_ordered_lessons(self):
        self.assertEqual(len(PROMPT_ENGINEERING_LESSONS), 10)
        self.assertEqual(
            [item["title"].split(" — ", 1)[0] for item in PROMPT_ENGINEERING_LESSONS],
            [f"A2.{index}" for index in range(1, 11)],
        )

    def test_every_lesson_has_both_tracks_and_languages(self):
        required = (
            "title", "title_ru", "content", "content_ru",
            "advanced_content", "advanced_content_ru",
        )
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                for field in required:
                    self.assertTrue(lesson.get(field), f"Missing {field}")
                self.assertRegex(lesson["content"], r"[A-Za-z]{3}")
                self.assertNotRegex(lesson["content"], r"[А-Яа-яЁё]")
                self.assertRegex(lesson["content_ru"], r"[А-Яа-яЁё]{3}")
                self.assertRegex(lesson["advanced_content"], r"[A-Za-z]{3}")
                self.assertNotRegex(lesson["advanced_content"], r"[А-Яа-яЁё]")
                self.assertRegex(lesson["advanced_content_ru"], r"[А-Яа-яЁё]{3}")

    def test_practical_lessons_include_learning_and_acceptance_sections(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                self.assertIn("##", lesson["content"])
                self.assertRegex(lesson["content"], r"## (Practice|Assignment|Capstone project)")
                self.assertRegex(lesson["content"], r"## (Knowledge check|Completion criteria)")
                self.assertIn("##", lesson["content_ru"])
                self.assertRegex(lesson["content_ru"], r"## (Практика|Самостоятельное задание|Итоговый проект)")
                self.assertRegex(lesson["content_ru"], r"## (Проверка знаний|Критерии завершения)")

    def test_deep_track_has_lab_knowledge_check_and_acceptance(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                self.assertRegex(lesson["advanced_content"], r"## (Lab|Capstone)")
                self.assertIn("## Knowledge check", lesson["advanced_content"])
                self.assertIn("## Completion criteria", lesson["advanced_content"])
                self.assertRegex(lesson["advanced_content_ru"], r"## (Лабораторная работа|Итоговый проект)")
                self.assertIn("## Проверка знаний", lesson["advanced_content_ru"])
                self.assertIn("## Критерии завершения", lesson["advanced_content_ru"])

    def test_all_track_variants_reference_locale_specific_lesson_diagrams(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            english = f"/a2-visuals/en/a2-{index:02d}.svg"
            russian = f"/a2-visuals/ru/a2-{index:02d}.svg"
            with self.subTest(lesson=index):
                for field in ("content", "advanced_content"):
                    self.assertIn(english, lesson[field], f"{field} missing {english}")
                for field in ("content_ru", "advanced_content_ru"):
                    self.assertIn(russian, lesson[field], f"{field} missing {russian}")

    def test_titles_are_unique(self):
        titles = [lesson["title"] for lesson in PROMPT_ENGINEERING_LESSONS]
        self.assertEqual(len(titles), len(set(titles)))


if __name__ == "__main__":
    unittest.main()
