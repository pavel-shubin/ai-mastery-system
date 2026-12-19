from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Course, Lesson, LessonProgress, LessonTranslation, LessonVariantProgress, Prompt
from .academy_content import (FOUNDATION_ADDITIONAL_LESSONS, STARTER_LESSON_TRANSLATIONS, COURSE_TRANSLATIONS, FOUNDATION_NEXT_LESSONS, MODERN_TOOLS_LESSONS, MODERN_TOOLS_EXPANDED_LESSONS, EFFECTIVE_INTERACTION_LESSONS)
from .prompt_engineering_content import PROMPT_ENGINEERING_LESSONS
from .schemas import PromptCreate, PromptRead, PromptUpdate


def merge_prompt_engineering_content(base_content: str, enrichment_content: str) -> str:
    """Integrate unique A2 depth into the practical lesson without repeated boilerplate."""
    excluded_headings = {"common mistakes", "типичные ошибки", "knowledge check", "проверка знаний"}
    kept = []
    skip_section = False
    for line in enrichment_content.strip().splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            normalized = heading.casefold()
            skip_section = normalized in excluded_headings
            if skip_section:
                continue
            if normalized.startswith("deep track b") or normalized.startswith("углублённый трек b"):
                is_ru = any("\u0400" <= c <= "\u04ff" for c in heading)
                kept.append("## Дополнительная концептуальная глубина" if is_ru else "## Additional conceptual depth")
                continue
            if normalized == "completion criteria":
                kept.append("## Advanced mastery criteria")
                continue
            if normalized == "критерии завершения":
                kept.append("## Дополнительные критерии освоения")
                continue
        if skip_section:
            continue
        if line.startswith("![") and line in base_content:
            continue
        kept.append(line)
    enrichment = "\n".join(kept).strip()
    return base_content.strip() if not enrichment else base_content.rstrip() + "\n\n" + enrichment + "\n"


def unified_lesson_content(lesson: Lesson, locale: str, db: Session) -> tuple[str, str]:
    """Return one canonical lesson with unique A2 depth integrated into its practical base."""
    translation = db.query(LessonTranslation).filter_by(lesson_id=lesson.id, locale=locale).first()
    title = translation.title if translation else lesson.title
    content = translation.content if translation else lesson.content
    course = db.get(Course, lesson.course_id)
    if course and course.title == "A2 — Prompt Engineering":
        source = next((item for item in PROMPT_ENGINEERING_LESSONS if item["title"] == lesson.title), None)
        if source:
            enrichment = source["enrichment_content_ru" if locale == "ru" else "enrichment_content"]
            content = merge_prompt_engineering_content(content, enrichment)
    return title, content


BASE_DIR = Path(__file__).resolve().parent

STARTER_COURSES = [
    {
        "title": "AI Foundations",
        "description": "Understand modern artificial intelligence, language models and the concepts behind AI-assisted work.",
        "level": "Beginner",
        "lessons": [
            ("What is artificial intelligence?", "Artificial intelligence (AI) is a broad field focused on building systems that perform tasks associated with human intelligence. Modern AI includes machine learning, deep learning and generative models.\n\nKey idea: AI systems learn patterns from data and use those patterns to make predictions or generate outputs. They do not automatically understand the world in the same way people do."),
            ("How large language models work", "Large language models (LLMs) are neural networks trained on large collections of text and other data. They process text as tokens and generate a response by predicting likely next tokens in context.\n\nRemember: an LLM can produce useful reasoning-like outputs, but it can also make mistakes, invent details or reflect gaps in its training data. Verify important claims."),
            ("Capabilities and limitations of AI", "AI can help draft, summarize, classify, translate, brainstorm, analyze and write code. Its output quality depends on the task, context, instructions and available tools.\n\nUse AI as a capable assistant rather than an unquestionable authority. Check facts, protect sensitive information and keep human oversight for consequential decisions.")
        ]
    },
    {
        "title": "Working Effectively with AI",
        "description": "Learn to give clear instructions, provide context and evaluate AI-generated results.",
        "level": "Beginner",
        "lessons": [
            ("Anatomy of a good prompt", "A useful prompt usually defines five things: the task, relevant context, the expected output, constraints and success criteria.\n\nA practical pattern: Role + Task + Context + Requirements + Output format. Not every prompt needs every element, but explicit requirements reduce ambiguity."),
            ("Context and examples", "Give the model the information it needs: audience, background, source material, definitions and examples. Show a sample when format or style matters.\n\nSeparate trusted source material from instructions, and tell the model what to do when information is missing."),
            ("Reviewing AI output", "Evaluate whether the response is correct, complete, relevant and usable. Check factual claims against reliable sources, test code, and compare the result with the original requirements.\n\nFor important work, ask for assumptions, uncertainties and evidence instead of accepting a confident tone as proof.")
        ]
    },
    {
        "title": "Building Your Personal AI Workflow",
        "description": "Turn individual AI interactions into repeatable workflows and reusable assets.",
        "level": "Beginner",
        "lessons": [
            ("From one-off chats to workflows", "A workflow is a repeatable sequence with a clear input, steps, output and review point. Start by identifying a recurring task and documenting how you currently complete it.\n\nThen decide which steps AI can assist with and which require human approval."),
            ("Reusable prompts and knowledge", "Store prompts that work, give them clear names and categories, and record when they should be used. Keep durable reference knowledge separate from temporary conversation context.\n\nAMS Prompt Lab is the home for reusable prompts. Knowledge Hub will provide a dedicated place for notes and reference materials."),
            ("Measure and improve", "Define what a successful result looks like: time saved, fewer errors, better consistency or improved quality. Test the workflow on representative examples, note failure cases and revise it.\n\nChange one important variable at a time so you can understand what improved the result.")
        ]
    }
]

def seed_academy(db: Session):
    if db.query(Course).count():
        seed_additional_lessons(db)
        return
    for course_order, item in enumerate(STARTER_COURSES, start=1):
        course = Course(title=item["title"], description=item["description"], level=item["level"], sort_order=course_order)
        db.add(course)
        db.flush()
        for lesson_order, (title, content) in enumerate(item["lessons"], start=1):
            db.add(Lesson(course_id=course.id, title=title, content=content, sort_order=lesson_order))
    db.commit()
    seed_additional_lessons(db)

def seed_lesson_translation(db: Session, lesson: Lesson, locale: str, title: str, content: str):
    translation = db.query(LessonTranslation).filter_by(lesson_id=lesson.id, locale=locale).first()
    if translation is None:
        db.add(LessonTranslation(lesson_id=lesson.id, locale=locale, title=title, content=content))


def seed_lesson_group(db: Session, course: Course, items: list[dict], start_order: int):
    for offset, item in enumerate(items):
        lesson = db.query(Lesson).filter_by(course_id=course.id, title=item["title"]).first()
        if lesson is None:
            lesson = Lesson(course_id=course.id, title=item["title"], content=item["content"], sort_order=start_order + offset)
            db.add(lesson)
            db.flush()
        seed_lesson_translation(db, lesson, "en", item["title"], item["content"])
        seed_lesson_translation(db, lesson, "ru", item["title_ru"], item["content_ru"])


def sync_prompt_engineering_content(db: Session, course: Course):
    """Refresh canonical A2 lesson text with non-redundant material from both drafts."""
    for item in PROMPT_ENGINEERING_LESSONS:
        lesson = db.query(Lesson).filter_by(
            course_id=course.id, title=item["title"]
        ).first()
        if lesson is None:
            continue

        # Keep the canonical English lesson in sync as well as both localized
        # translations. Updating these content fields does not alter lesson IDs
        # or either progress table.
        lesson.content = item["content"]
        for locale, title_key, content_key in (
            ("en", "title", "content"),
            ("ru", "title_ru", "content_ru"),
        ):
            translation = db.query(LessonTranslation).filter_by(
                lesson_id=lesson.id, locale=locale
            ).first()
            if translation is None:
                translation = LessonTranslation(
                    lesson_id=lesson.id, locale=locale,
                    title=item[title_key], content=item[content_key]
                )
                db.add(translation)
            else:
                translation.title = item[title_key]
                translation.content = item[content_key]

    db.commit()


def seed_additional_lessons(db: Session):
    """Idempotently seed translations and the next bilingual curriculum slices."""
    # Translate the original nine starter lessons without changing their source text.
    for course_data in STARTER_COURSES:
        course = db.query(Course).filter_by(title=course_data["title"]).first()
        if course is None:
            continue
        course.sort_order = {"AI Foundations": 1, "Working Effectively with AI": 4,
            "Building Your Personal AI Workflow": 5}.get(course.title, course.sort_order)
        for lesson_title, _ in course_data["lessons"]:
            lesson = db.query(Lesson).filter_by(course_id=course.id, title=lesson_title).first()
            translation_data = STARTER_LESSON_TRANSLATIONS.get(lesson_title)
            if lesson is not None and translation_data:
                seed_lesson_translation(db, lesson, "ru", translation_data[0], translation_data[1])

    foundation = db.query(Course).filter_by(title="AI Foundations").first()
    if foundation is not None:
        seed_lesson_group(db, foundation, FOUNDATION_ADDITIONAL_LESSONS, 4)
        seed_lesson_group(db, foundation, FOUNDATION_NEXT_LESSONS, 7)

    modern = db.query(Course).filter_by(title="Modern AI Tools and Models").first()
    if modern is None:
        modern = Course(title="Modern AI Tools and Models",
            description="Understand the modern AI tool ecosystem and select models for real tasks.",
            level="Beginner", sort_order=2)
        db.add(modern)
        db.flush()
    seed_lesson_group(db, modern, MODERN_TOOLS_LESSONS, 1)
    seed_lesson_group(db, modern, MODERN_TOOLS_EXPANDED_LESSONS, 4)
    working = db.query(Course).filter_by(title='Working Effectively with AI').first()
    if working is not None:
        working.sort_order = 4
        seed_lesson_group(db, working, EFFECTIVE_INTERACTION_LESSONS, 4)

    workflow = db.query(Course).filter_by(title='Building Your Personal AI Workflow').first()
    if workflow is not None:
        workflow.sort_order = 5

    prompt_course = db.query(Course).filter_by(title='A2 — Prompt Engineering').first()
    if prompt_course is None:
        prompt_course = Course(
            title='A2 — Prompt Engineering',
            description='Ten bilingual lessons combining practical prompt design, conceptual foundations, applied labs, evaluation, and reusable workflows.',
            level='Beginner',
            sort_order=3
        )
        db.add(prompt_course)
        db.flush()
    else:
        prompt_course.description = 'Ten bilingual lessons combining practical prompt design, conceptual foundations, applied labs, evaluation, and reusable workflows.'
        prompt_course.sort_order = 3

    seed_lesson_group(db, prompt_course, PROMPT_ENGINEERING_LESSONS, 1)
    sync_prompt_engineering_content(db, prompt_course)

    db.commit()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with Session(engine) as db:
        seed_academy(db)
    yield

app = FastAPI(title="AI Mastery System", version="0.2.0", description="Local-first personal AI learning, knowledge and engineering workspace.", lifespan=lifespan)

@app.get("/api/v1/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected", "version": app.version}

@app.get("/api/v1/dashboard")
def dashboard(db: Session = Depends(get_db)):
    completed = db.query(LessonProgress).filter(LessonProgress.completed.is_(True)).count()
    total_lessons = db.query(Lesson).count()
    return {"status": "operational", "prompt_count": db.query(Prompt).count(),
        "academy_course_count": db.query(Course).count(), "academy_completed_lessons": completed,
        "academy_total_lessons": total_lessons, "modules": [
        {"name": "AI Academy", "status": "available", "description": "Learn and track AI skills"},
        {"name": "Prompt Lab", "status": "available", "description": "Create and manage reusable prompts"},
        {"name": "Knowledge Hub", "status": "planned", "description": "Build a searchable personal knowledge base"},
        {"name": "Model Intelligence", "status": "planned", "description": "Connect and compare AI models"},
        {"name": "Development Studio", "status": "planned", "description": "AI-assisted development workspace"},
        {"name": "Agent Lab", "status": "planned", "description": "Design controlled AI agents"},
        {"name": "Automation Center", "status": "planned", "description": "Build repeatable workflows"},
        {"name": "Research Lab", "status": "planned", "description": "Research and analysis workspace"},
        {"name": "Engineering Framework", "status": "planned", "description": "Engineering standards and tools"},
        {"name": "AI Radar", "status": "planned", "description": "Track AI ecosystem developments"}]}

@app.get("/api/v1/academy/courses")
def list_academy_courses(locale: str = Query(default="en", pattern="^(en|ru)$"),
                         version: str = Query(default="unified"),
                         db: Session = Depends(get_db)):
    courses = db.query(Course).order_by(Course.sort_order, Course.id).all()
    result = []
    for course in courses:
        lessons = db.query(Lesson).filter(Lesson.course_id == course.id).order_by(Lesson.sort_order, Lesson.id).all()
        localized_lessons = []
        completed = 0
        for lesson in lessons:
            title, _ = unified_lesson_content(lesson, locale, db)
            base_progress = db.query(LessonProgress).filter_by(lesson_id=lesson.id).first()
            legacy_progress = db.query(LessonVariantProgress).filter_by(lesson_id=lesson.id, version="advanced").first()
            is_completed = bool((base_progress and base_progress.completed) or (legacy_progress and legacy_progress.completed))
            completed += int(is_completed)
            localized_lessons.append({"id": lesson.id, "title": title, "completed": is_completed})
        localized_course = COURSE_TRANSLATIONS.get(course.title) if locale == "ru" else None
        result.append({"id": course.id, "title": localized_course[0] if localized_course else course.title,
            "description": localized_course[1] if localized_course else course.description,
            "level": course.level, "lesson_count": len(lessons), "completed_lessons": completed,
            "progress_percent": round(completed / len(lessons) * 100) if lessons else 0,
            "version": "unified", "lessons": localized_lessons})
    return result


@app.get("/api/v1/academy/lessons/{lesson_id}")
def get_academy_lesson(lesson_id: int, locale: str = Query(default="en", pattern="^(en|ru)$"),
                       version: str = Query(default="unified"),
                       db: Session = Depends(get_db)):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    title, content = unified_lesson_content(lesson, locale, db)
    base_progress = db.query(LessonProgress).filter_by(lesson_id=lesson.id).first()
    legacy_progress = db.query(LessonVariantProgress).filter_by(lesson_id=lesson.id, version="advanced").first()
    return {"id": lesson.id, "course_id": lesson.course_id, "title": title, "content": content,
            "locale": locale, "version": "unified",
            "completed": bool((base_progress and base_progress.completed) or (legacy_progress and legacy_progress.completed))}


@app.patch("/api/v1/academy/lessons/{lesson_id}/progress")
def update_academy_progress(lesson_id: int, completed: bool,
                            version: str = Query(default="unified"),
                            db: Session = Depends(get_db)):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    progress = db.query(LessonProgress).filter_by(lesson_id=lesson_id).first()
    if progress is None:
        progress = LessonProgress(lesson_id=lesson_id)
        db.add(progress)
    progress.completed = completed
    progress.completed_at = datetime.now(timezone.utc) if completed else None
    legacy_progress = db.query(LessonVariantProgress).filter_by(lesson_id=lesson_id, version="advanced").first()
    if legacy_progress is not None:
        legacy_progress.completed = completed
        legacy_progress.completed_at = datetime.now(timezone.utc) if completed else None
    db.commit()
    return {"lesson_id": lesson_id, "version": "unified", "completed": progress.completed}


@app.get("/api/v1/prompts", response_model=list[PromptRead])
def list_prompts(db: Session = Depends(get_db)):
    return db.query(Prompt).order_by(Prompt.updated_at.desc()).all()

@app.post("/api/v1/prompts", response_model=PromptRead, status_code=status.HTTP_201_CREATED)
def create_prompt(payload: PromptCreate, db: Session = Depends(get_db)):
    prompt = Prompt(**payload.model_dump())
    db.add(prompt); db.commit(); db.refresh(prompt)
    return prompt

@app.patch("/api/v1/prompts/{prompt_id}", response_model=PromptRead)
def update_prompt(prompt_id: int, payload: PromptUpdate, db: Session = Depends(get_db)):
    prompt = db.get(Prompt, prompt_id)
    if prompt is None: raise HTTPException(status_code=404, detail="Prompt not found")
    for key, value in payload.model_dump(exclude_unset=True).items(): setattr(prompt, key, value)
    db.commit(); db.refresh(prompt)
    return prompt

@app.delete("/api/v1/prompts/{prompt_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_prompt(prompt_id: int, db: Session = Depends(get_db)):
    prompt = db.get(Prompt, prompt_id)
    if prompt is None: raise HTTPException(status_code=404, detail="Prompt not found")
    db.delete(prompt); db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

app.mount("/", StaticFiles(directory=BASE_DIR / "static", html=True), name="static")
