"""Disposable Docker-backed API smoke tests for the AMS MVP."""
import json
import urllib.error
import urllib.parse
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

    status, courses_en = request("/api/v1/academy/courses?locale=en&version=foundation")
    require(status == 200 and len(courses_en) == 5, "Expected five English Academy courses")
    require(sum(course["lesson_count"] for course in courses_en) == 44,
            "Expected 44 Academy lessons in total")

    status, courses_ru = request("/api/v1/academy/courses?locale=ru&version=foundation")
    require(status == 200 and len(courses_ru) == 5, "Expected five Russian Academy courses")
    require(all(course["title"] for course in courses_ru), "Russian course titles must be present")

    a2 = next((course for course in courses_en if course["title"] == "A2 — Prompt Engineering"), None)
    require(a2 is not None, "A2 course is missing")
    require(a2["lesson_count"] == 10, "A2 must contain ten lessons")
    require(a2["track_mode"] == "dual" and a2["recommended_sequence"] == "AB",
            "A2 dual-track metadata or recommended sequence is incorrect")
    lesson_id = a2["lessons"][0]["id"]

    status, lesson_en = request(f"/api/v1/academy/lessons/{lesson_id}?locale=en&version=foundation")
    require(status == 200 and lesson_en["locale"] == "en", "English lesson retrieval failed")
    status, lesson_ru = request(f"/api/v1/academy/lessons/{lesson_id}?locale=ru&version=foundation")
    require(status == 200 and lesson_ru["locale"] == "ru", "Russian lesson retrieval failed")
    require(lesson_en["title"] != lesson_ru["title"], "Lesson localization did not change the title")

    status, lesson_b = request(f"/api/v1/academy/lessons/{lesson_id}?locale=en&version=advanced")
    require(status == 200 and lesson_b["version"] == "advanced", "A2 Stack B retrieval failed")

    # Verify base and advanced progress are independent.
    status, base_progress = request(
        f"/api/v1/academy/lessons/{lesson_id}/progress?completed=true&version=foundation",
        method="PATCH",
    )
    require(status == 200 and base_progress["completed"] is True, "Base progress update failed")
    status, advanced_progress = request(
        f"/api/v1/academy/lessons/{lesson_id}/progress?completed=false&version=advanced",
        method="PATCH",
    )
    require(status == 200 and advanced_progress["completed"] is False,
            "Advanced progress should remain independent from base progress")
    status, courses_after = request("/api/v1/academy/courses?locale=en&version=foundation")
    a2_after = next(course for course in courses_after if course["title"] == "A2 — Prompt Engineering")
    require(a2_after["completed_lessons"] == 1, "Base lesson completion was not persisted")
    status, courses_advanced = request("/api/v1/academy/courses?locale=en&version=advanced")
    a2_advanced = next(course for course in courses_advanced if course["title"] == "A2 — Prompt Engineering")
    require(a2_advanced["completed_lessons"] == 0,
            "Advanced progress was incorrectly coupled to base progress")

    # Exercise Prompt Lab CRUD without leaving test data behind.
    status, created = request("/api/v1/prompts", method="POST",
                              payload={"title": "CI smoke prompt", "content": "temporary", "category": "CI"})
    require(status == 201 and created.get("id"), f"Prompt creation failed: {created}")
    prompt_id = created["id"]
    status, updated = request(f"/api/v1/prompts/{prompt_id}", method="PATCH",
                              payload={"title": "CI smoke prompt updated"})
    require(status == 200 and updated["title"] == "CI smoke prompt updated",
            "Prompt update failed")
    status, prompts = request("/api/v1/prompts")
    require(status == 200 and any(item["id"] == prompt_id for item in prompts),
            "Prompt listing did not return the created prompt")
    status, _ = request(f"/api/v1/prompts/{prompt_id}", method="DELETE")
    require(status == 204, "Prompt deletion failed")

    status, missing = request("/api/v1/academy/lessons/999999?locale=en")
    require(status == 404, f"Unknown lesson should return 404, got {status}: {missing}")

    print("API smoke tests passed: health, 5 courses / 44 lessons, RU/EN, A2 Stack A/B, independent progress, Prompt Lab CRUD, 404 handling.")


if __name__ == "__main__":
    main()
