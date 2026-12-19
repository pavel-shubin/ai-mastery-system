"""Disposable Docker-backed API smoke tests for the AMS MVP."""
import json
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"


def request(path, method="GET", payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"} if data is not None else {}
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as error:
        raw = error.read()
        try:
            body = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            body = raw.decode("utf-8", errors="replace")
        return error.code, body


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    status, health = request("/api/v1/health")
    require(status == 200 and health.get("status") == "ok", f"Health failed: {health}")

    status, courses_en = request("/api/v1/academy/courses?locale=en")
    require(status == 200 and len(courses_en) == 5, "Expected five English Academy courses")
    require(sum(course["lesson_count"] for course in courses_en) == 44,
            "Expected 44 Academy lessons in total")

    status, courses_ru = request("/api/v1/academy/courses?locale=ru")
    require(status == 200 and len(courses_ru) == 5, "Expected five Russian Academy courses")
    require(all(course["title"] for course in courses_ru), "Russian course titles must be present")

    a2 = next((course for course in courses_en if course["title"] == "A2 — Prompt Engineering"), None)
    require(a2 is not None and a2["lesson_count"] == 10, "A2 must contain ten lessons")
    require("track_mode" not in a2 and "recommended_sequence" not in a2,
            "A2 must not expose separate track metadata")
    lesson_id = a2["lessons"][0]["id"]

    status, lesson_en = request(f"/api/v1/academy/lessons/{lesson_id}?locale=en")
    require(status == 200 and lesson_en["locale"] == "en", "English lesson retrieval failed")
    status, lesson_ru = request(f"/api/v1/academy/lessons/{lesson_id}?locale=ru")
    require(status == 200 and lesson_ru["locale"] == "ru", "Russian lesson retrieval failed")
    require(lesson_en["title"] != lesson_ru["title"], "Lesson localization did not change the title")
    require(lesson_en["version"] == "unified", "Academy must return one unified lesson version")
    require("Additional conceptual depth" in lesson_en["content"],
            "A2 lesson is missing its merged conceptual material")
    require("Deep Track B" not in lesson_en["content"],
            "Internal track labels must not appear in the learner-facing lesson")
    require(lesson_en["content"].count("## Knowledge check") == 1,
            "Repeated knowledge-check sections must be removed")

    status, progress = request(
        f"/api/v1/academy/lessons/{lesson_id}/progress?completed=true", method="PATCH"
    )
    require(status == 200 and progress["completed"] is True, "Unified lesson progress update failed")
    status, courses_after = request("/api/v1/academy/courses?locale=en")
    a2_after = next(course for course in courses_after if course["title"] == "A2 — Prompt Engineering")
    require(a2_after["completed_lessons"] == 1, "Unified lesson completion was not persisted")

    status, created = request("/api/v1/prompts", method="POST",
                              payload={"title": "CI smoke prompt", "content": "temporary", "category": "CI"})
    require(status == 201 and created.get("id"), f"Prompt creation failed: {created}")
    prompt_id = created["id"]
    status, updated = request(f"/api/v1/prompts/{prompt_id}", method="PATCH",
                              payload={"title": "CI smoke prompt updated"})
    require(status == 200 and updated["title"] == "CI smoke prompt updated", "Prompt update failed")
    status, prompts = request("/api/v1/prompts")
    require(status == 200 and any(item["id"] == prompt_id for item in prompts),
            "Prompt listing did not return the created prompt")
    status, _ = request(f"/api/v1/prompts/{prompt_id}", method="DELETE")
    require(status == 204, "Prompt deletion failed")

    status, missing = request("/api/v1/academy/lessons/999999?locale=en")
    require(status == 404, f"Unknown lesson should return 404, got {status}: {missing}")

    print("API smoke tests passed: health, 5 courses / 44 lessons, RU/EN, merged A2 content, unified progress, Prompt Lab CRUD and 404 handling.")


if __name__ == "__main__":
    main()
