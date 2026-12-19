"""Structural checks for the bilingual, unified A2 Prompt Engineering curriculum."""
import unittest

from app.main import merge_prompt_engineering_content
from app.prompt_engineering_content import PROMPT_ENGINEERING_LESSONS


class PromptEngineeringCurriculumTests(unittest.TestCase):
    def test_module_contains_ten_ordered_lessons(self):
        self.assertEqual(len(PROMPT_ENGINEERING_LESSONS), 10)
        self.assertEqual(
            [item["title"].split(" — ", 1)[0] for item in PROMPT_ENGINEERING_LESSONS],
            [f"A2.{index}" for index in range(1, 11)],
        )

    def test_every_lesson_has_bilingual_base_and_enrichment_sources(self):
        required = ("title", "title_ru", "content", "content_ru", "enrichment_content", "enrichment_content_ru")
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                for field in required:
                    self.assertTrue(lesson.get(field), f"Missing {field}")
                self.assertRegex(lesson["content"], r"[A-Za-z]{3}")
                self.assertNotRegex(lesson["content"], r"[А-Яа-яЁё]")
                self.assertRegex(lesson["content_ru"], r"[А-Яа-яЁё]{3}")
                self.assertRegex(lesson["enrichment_content"], r"[A-Za-z]{3}")
                self.assertNotRegex(lesson["enrichment_content"], r"[А-Яа-яЁё]")
                self.assertRegex(lesson["enrichment_content_ru"], r"[А-Яа-яЁё]{3}")

    def test_practical_lessons_include_learning_and_acceptance_sections(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                self.assertRegex(lesson["content"], r"## (Practice|Assignment|Capstone project)")
                self.assertRegex(lesson["content"], r"## (Knowledge check|Completion criteria)")
                self.assertRegex(lesson["content_ru"], r"## (Практика|Самостоятельное задание|Итоговый проект)")
                self.assertRegex(lesson["content_ru"], r"## (Проверка знаний|Критерии завершения)")

    def test_merged_lessons_keep_unique_depth_without_repeated_boilerplate(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            with self.subTest(lesson=index):
                merged_en = merge_prompt_engineering_content(lesson["content"], lesson["enrichment_content"])
                merged_ru = merge_prompt_engineering_content(lesson["content_ru"], lesson["enrichment_content_ru"])
                self.assertIn("Additional conceptual depth", merged_en)
                self.assertIn("Дополнительная концептуальная глубина", merged_ru)
                self.assertNotIn("Deep Track B", merged_en)
                self.assertNotIn("углублённый трек B", merged_ru.lower())
                self.assertEqual(merged_en.count("## Common mistakes"), 1)
                self.assertEqual(merged_en.count("## Knowledge check"), 1)
                self.assertEqual(merged_ru.count("## Типичные ошибки"), 1)
                self.assertEqual(merged_ru.count("## Проверка знаний"), 1)

    def test_merged_lessons_reference_one_locale_specific_diagram(self):
        for index, lesson in enumerate(PROMPT_ENGINEERING_LESSONS, start=1):
            english = f"/a2-visuals/en/a2-{index:02d}.svg"
            russian = f"/a2-visuals/ru/a2-{index:02d}.svg"
            with self.subTest(lesson=index):
                merged_en = merge_prompt_engineering_content(lesson["content"], lesson["enrichment_content"])
                merged_ru = merge_prompt_engineering_content(lesson["content_ru"], lesson["enrichment_content_ru"])
                self.assertEqual(merged_en.count(english), 1)
                self.assertEqual(merged_ru.count(russian), 1)

    def test_titles_are_unique(self):
        titles = [lesson["title"] for lesson in PROMPT_ENGINEERING_LESSONS]
        self.assertEqual(len(titles), len(set(titles)))


if __name__ == "__main__":
    unittest.main()
