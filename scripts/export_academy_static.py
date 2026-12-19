"""Export the seeded AI Academy curriculum for a static GitHub Pages build.

The export is generated from the same SQLAlchemy seed functions and route serializers
used by the local FastAPI application, so the static site does not maintain a second
copy of lesson content.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sqlalchemy.orm import Session

from app.database import Base, engine
from app.main import get_academy_lesson, list_academy_courses, seed_academy
from app.models import Lesson


def build_payload() -> dict:
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        seed_academy(db)
        payload = {"schema_version": 1, "courses": {}, "lessons": {}}
        all_lessons = db.query(Lesson).order_by(Lesson.course_id, Lesson.sort_order, Lesson.id).all()

        for locale in ("en", "ru"):
            payload["courses"][locale] = {}
            payload["lessons"][locale] = {}
            for version in ("foundation", "advanced"):
                payload["courses"][locale][version] = list_academy_courses(
                    locale=locale, version=version, db=db
                )
                payload["lessons"][locale][version] = {}
                for lesson in all_lessons:
                    try:
                        item = get_academy_lesson(
                            lesson_id=lesson.id, locale=locale, version=version, db=db
                        )
                    except Exception as exc:
                        # The API intentionally returns 404 when a version is absent.
                        if getattr(exc, "status_code", None) == 404:
                            continue
                        raise
                    payload["lessons"][locale][version][str(lesson.id)] = item

        course_count = len(payload["courses"]["en"]["foundation"])
        lesson_count = sum(
            course["lesson_count"] for course in payload["courses"]["en"]["foundation"]
        )
        if course_count != 5 or lesson_count != 44:
            raise RuntimeError(
                f"Expected the approved Academy baseline of 5 courses / 44 lessons; "
                f"export found {course_count} courses / {lesson_count} lessons."
            )
        return payload


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, help="Path to write academy-data.json")
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    output.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print(
        "Exported AI Academy: "
        f"{len(payload['courses']['en']['foundation'])} courses, "
        f"{sum(c['lesson_count'] for c in payload['courses']['en']['foundation'])} lessons, "
        "EN/RU, foundation/advanced."
    )


if __name__ == "__main__":
    main()
