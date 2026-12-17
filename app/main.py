from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from .models import Prompt
from .schemas import PromptCreate, PromptRead, PromptUpdate

BASE_DIR = Path(__file__).resolve().parent

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="AI Mastery System", version="0.1.0", description="Local-first personal AI learning, knowledge and engineering workspace.", lifespan=lifespan)

@app.get("/api/v1/health")
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected", "version": app.version}

@app.get("/api/v1/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {"status": "operational", "prompt_count": db.query(Prompt).count(), "modules": [
        {"name": "AI Academy", "status": "planned", "description": "Learn and track AI skills"},
        {"name": "Prompt Lab", "status": "available", "description": "Create and manage reusable prompts"},
        {"name": "Knowledge Hub", "status": "planned", "description": "Build a searchable personal knowledge base"},
        {"name": "Model Intelligence", "status": "planned", "description": "Connect and compare AI models"},
        {"name": "Development Studio", "status": "planned", "description": "AI-assisted development workspace"},
        {"name": "Agent Lab", "status": "planned", "description": "Design controlled AI agents"},
        {"name": "Automation Center", "status": "planned", "description": "Build repeatable workflows"},
        {"name": "Research Lab", "status": "planned", "description": "Research and analysis workspace"},
        {"name": "Engineering Framework", "status": "planned", "description": "Engineering standards and tools"},
        {"name": "AI Radar", "status": "planned", "description": "Track AI ecosystem developments"}]}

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
