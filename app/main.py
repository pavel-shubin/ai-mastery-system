from contextlib import asynccontextmanager
from datetime import datetime, timezone
from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException, Query, Response, status
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Course, Lesson, LessonProgress, LessonTranslation, LessonVariant, LessonVariantProgress, Prompt
from .academy_content import (FOUNDATION_ADDITIONAL_LESSONS, STARTER_LESSON_TRANSLATIONS, COURSE_TRANSLATIONS, FOUNDATION_NEXT_LESSONS, MODERN_TOOLS_LESSONS, MODERN_TOOLS_EXPANDED_LESSONS, EFFECTIVE_INTERACTION_LESSONS)
from .prompt_engineering_content import PROMPT_ENGINEERING_LESSONS
from .schemas import PromptCreate, PromptRead, PromptUpdate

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

def build_advanced_lesson_content(title: str, base_content: str, locale: str) -> tuple[str, str]:
    """Preserve the source lesson and add an applied advanced lab with explicit evidence."""
    if locale == "ru":
        return title + " — практикум продвинутого уровня", base_content + """

## Практикум продвинутого уровня

### Задача
Примените изученную концепцию к реальной задаче из вашей работы или одного из проектов. Создайте проверяемый результат, который можно использовать повторно.

### Порядок выполнения
1. Опишите исходную задачу, целевого пользователя и ожидаемый результат.
2. Зафиксируйте исходные данные, ограничения и допущения. Отделите подтверждённые сведения от предположений.
3. Разбейте работу на этапы и укажите, где именно ИИ помогает, а где требуется человеческая проверка.
4. Выполните задачу минимум двумя способами или с двумя вариантами инструкций.
5. Сравните результаты по точности, полноте, воспроизводимости и затратам времени.
6. Проверьте существенные утверждения и зафиксируйте обнаруженные ошибки.
7. Улучшите решение и сохраните итоговый артефакт вместе с кратким описанием процесса.

### Что должно получиться
- краткое описание задачи и критериев успеха;
- два варианта решения или результата;
- таблица сравнения с аргументацией выбора;
- итоговый проверенный артефакт;
- список ограничений и случаев, когда подход применять не следует.

### Критерии оценки
Оцените результат по шкале 0–2 за каждый пункт: постановка задачи; корректность применения концепции; качество доказательств и проверки; полнота результата; воспроизводимость. Максимум — 10 баллов. Результат считается принятым при 8 баллах и выше, при этом за проверку фактов и соблюдение ограничений нельзя получать 0.

### Типичные ошибки
- считать уверенный ответ доказательством правильности;
- не фиксировать исходные данные и допущения;
- сравнивать варианты по стилю вместо измеримых критериев;
- не проверять граничные случаи;
- сохранять только ответ, но не процесс, который позволил его получить.

### Проверка знаний
1. Какой результат доказывает, что вы действительно освоили концепцию?
2. Какие допущения могут повлиять на вывод?
3. Как вы проверили корректность результата?
4. В каких условиях выбранный подход перестанет работать?

### Рефлексия
Запишите, что вы изменили бы при повторном выполнении задачи и какой элемент процесса стоит превратить в повторно используемый шаблон.
""".strip()
    return title + " — advanced practice lab", base_content + """

## Advanced practice lab

### Challenge
Apply the concept from this lesson to a real task from your work or one of your projects. Produce a verifiable result that can be reused.

### Execution steps
1. Define the task, target user, and expected outcome.
2. Record source data, constraints, and assumptions. Separate verified facts from assumptions.
3. Break the work into stages and identify where AI assists and where human review is required.
4. Complete the task using at least two approaches or instruction variants.
5. Compare the results for accuracy, completeness, reproducibility, and time cost.
6. Verify consequential claims and document any errors found.
7. Improve the solution and save the final artifact with a short record of the process.

### Required deliverables
- a concise task brief and success criteria;
- two solution or output variants;
- a comparison table with a reasoned selection;
- a final verified artifact;
- limitations and cases where the approach should not be used.

### Assessment rubric
Score each item from 0 to 2: task definition; correct application of the concept; evidence and verification quality; completeness; reproducibility. Maximum: 10 points. A passing result is 8 or more, and fact-checking and constraint compliance must not receive 0.

### Common advanced-level mistakes
- treating a confident answer as proof of correctness;
- failing to record source data and assumptions;
- comparing variants by style instead of measurable criteria;
- ignoring edge cases;
- saving only the answer, not the process that produced it.

### Knowledge check
1. What result demonstrates that you have mastered the concept?
2. Which assumptions could change your conclusion?
3. How did you verify the result?
4. Under what conditions would the chosen approach stop working?

### Reflection
Record what you would change if you repeated the task and which part of the process should become a reusable template.
""".strip()


def seed_advanced_lesson_variants(db: Session):
    """Create an additive advanced edition; never modify the original lesson or translation."""
    lessons = db.query(Lesson).order_by(Lesson.course_id, Lesson.sort_order, Lesson.id).all()
    for lesson in lessons:
        for locale in ("en", "ru"):
            exists = db.query(LessonVariant).filter_by(
                lesson_id=lesson.id, version="advanced", locale=locale
            ).first()
            if exists is not None:
                continue
            translation = db.query(LessonTranslation).filter_by(
                lesson_id=lesson.id, locale=locale
            ).first()
            base_title = translation.title if translation else lesson.title
            base_content = translation.content if translation else lesson.content
            variant_title, variant_content = build_advanced_lesson_content(
                base_title, base_content, locale
            )
            db.add(LessonVariant(
                lesson_id=lesson.id, version="advanced", locale=locale,
                title=variant_title, content=variant_content
            ))
    db.commit()


def seed_academy(db: Session):
    if db.query(Course).count():
        seed_additional_lessons(db)
        seed_advanced_lesson_variants(db)
        return
    for course_order, item in enumerate(STARTER_COURSES, start=1):
        course = Course(title=item["title"], description=item["description"], level=item["level"], sort_order=course_order)
        db.add(course)
        db.flush()
        for lesson_order, (title, content) in enumerate(item["lessons"], start=1):
            db.add(Lesson(course_id=course.id, title=title, content=content, sort_order=lesson_order))
    db.commit()
    seed_additional_lessons(db)
    seed_advanced_lesson_variants(db)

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
    """Refresh the canonical A2 lesson text and Stack B variants without touching progress."""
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

        # Stack B is authored specifically for A2. Replace stale generic or
        # previous A2 variants with the canonical bilingual deep-track content.
        for locale, title_key, content_key, suffix in (
            ("en", "title", "advanced_content", " — Deep Track B"),
            ("ru", "title_ru", "advanced_content_ru", " — углублённый трек B"),
        ):
            variant = db.query(LessonVariant).filter_by(
                lesson_id=lesson.id, version="advanced", locale=locale
            ).first()
            variant_title = item[title_key] + suffix
            if variant is None:
                variant = LessonVariant(
                    lesson_id=lesson.id, version="advanced", locale=locale,
                    title=variant_title, content=item[content_key]
                )
                db.add(variant)
            else:
                variant.title = variant_title
                variant.content = item[content_key]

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
            description='Ten bilingual lessons covering practical and deep tracks for designing, testing, evaluating, and maintaining effective AI prompts. Recommended sequence: Stack A followed by Stack B.',
            level='Beginner',
            sort_order=3
        )
        db.add(prompt_course)
        db.flush()
    else:
        prompt_course.description = 'Ten bilingual lessons covering practical and deep tracks for designing, testing, evaluating, and maintaining effective AI prompts. Recommended sequence: Stack A followed by Stack B.'
        prompt_course.sort_order = 3

    seed_lesson_group(db, prompt_course, PROMPT_ENGINEERING_LESSONS, 1)
    sync_prompt_engineering_content(db, prompt_course)

    # Seed the separately authored Stack B lessons before the generic advanced
    # variants are generated for the rest of the Academy curriculum.
    for item in PROMPT_ENGINEERING_LESSONS:
        lesson = db.query(Lesson).filter_by(course_id=prompt_course.id, title=item["title"]).first()
        if lesson is None:
            continue
        for locale, suffix, content_key in (
            ("en", " — Deep Track B", "advanced_content"),
            ("ru", " — углублённый трек B", "advanced_content_ru")
        ):
            variant = db.query(LessonVariant).filter_by(
                lesson_id=lesson.id, version="advanced", locale=locale
            ).first()
            if variant is None:
                base_title = item["title"] if locale == "en" else item["title_ru"]
                db.add(LessonVariant(
                    lesson_id=lesson.id,
                    version="advanced",
                    locale=locale,
                    title=base_title + suffix,
                    content=item[content_key]
                ))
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
                         version: str = Query(default="foundation", pattern="^(foundation|advanced)$"),
                         db: Session = Depends(get_db)):
    courses = db.query(Course).order_by(Course.sort_order, Course.id).all()
    result = []
    for course in courses:
        lessons = db.query(Lesson).filter(Lesson.course_id == course.id).order_by(Lesson.sort_order, Lesson.id).all()
        localized_lessons = []
        completed = 0
        for lesson in lessons:
            translation = db.query(LessonTranslation).filter_by(lesson_id=lesson.id, locale=locale).first()
            variant = db.query(LessonVariant).filter_by(lesson_id=lesson.id, version=version, locale=locale).first() if version == "advanced" else None
            available = version == "foundation" or db.query(LessonVariant).filter_by(lesson_id=lesson.id, version="advanced").first() is not None
            progress = (db.query(LessonVariantProgress).filter_by(lesson_id=lesson.id, version=version).first()
                        if version == "advanced" else db.query(LessonProgress).filter_by(lesson_id=lesson.id).first())
            is_completed = bool(progress and progress.completed)
            completed += int(is_completed)
            localized_lessons.append({"id": lesson.id,
                "title": variant.title if variant else (translation.title if translation else lesson.title),
                "completed": is_completed, "version_available": available})
        localized_course = COURSE_TRANSLATIONS.get(course.title) if locale == "ru" else None
        result.append({"id": course.id, "title": localized_course[0] if localized_course else course.title,
            "description": localized_course[1] if localized_course else course.description,
            "level": course.level, "lesson_count": len(lessons), "completed_lessons": completed,
            "progress_percent": round(completed / len(lessons) * 100) if lessons else 0,
            "version": version, "advanced_available": any(x["version_available"] for x in localized_lessons),
            "track_mode": "dual" if course.title == "A2 — Prompt Engineering" else "standard",
            "recommended_sequence": "AB" if course.title == "A2 — Prompt Engineering" else None,
            "lessons": localized_lessons})
    return result


@app.get("/api/v1/academy/lessons/{lesson_id}")
def get_academy_lesson(lesson_id: int, locale: str = Query(default="en", pattern="^(en|ru)$"),
                       version: str = Query(default="foundation", pattern="^(foundation|advanced)$"),
                       db: Session = Depends(get_db)):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    if version == "advanced":
        variant = db.query(LessonVariant).filter_by(lesson_id=lesson.id, version=version, locale=locale).first()
        if variant is None:
            raise HTTPException(status_code=404, detail="The advanced version of this lesson is not available yet")
        progress = db.query(LessonVariantProgress).filter_by(lesson_id=lesson.id, version=version).first()
        return {"id": lesson.id, "course_id": lesson.course_id, "title": variant.title, "content": variant.content,
                "locale": locale, "version": version, "completed": bool(progress and progress.completed)}
    progress = db.query(LessonProgress).filter_by(lesson_id=lesson.id).first()
    translation = db.query(LessonTranslation).filter_by(lesson_id=lesson.id, locale=locale).first()
    return {"id": lesson.id, "course_id": lesson.course_id, "title": translation.title if translation else lesson.title,
        "content": translation.content if translation else lesson.content, "locale": locale, "version": version,
        "completed": bool(progress and progress.completed)}


@app.patch("/api/v1/academy/lessons/{lesson_id}/progress")
def update_academy_progress(lesson_id: int, completed: bool,
                            version: str = Query(default="foundation", pattern="^(foundation|advanced)$"),
                            db: Session = Depends(get_db)):
    lesson = db.get(Lesson, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    if version == "advanced":
        if db.query(LessonVariant).filter_by(lesson_id=lesson_id, version=version).first() is None:
            raise HTTPException(status_code=404, detail="The advanced version of this lesson is not available yet")
        progress = db.query(LessonVariantProgress).filter_by(lesson_id=lesson_id, version=version).first()
        if progress is None:
            progress = LessonVariantProgress(lesson_id=lesson_id, version=version)
            db.add(progress)
    else:
        progress = db.query(LessonProgress).filter_by(lesson_id=lesson_id).first()
        if progress is None:
            progress = LessonProgress(lesson_id=lesson_id)
            db.add(progress)
    progress.completed = completed
    progress.completed_at = datetime.now(timezone.utc) if completed else None
    db.commit()
    return {"lesson_id": lesson_id, "version": version, "completed": progress.completed}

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
