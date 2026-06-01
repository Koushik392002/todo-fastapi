from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from database import SessionLocal, engine, Base
from models import Todo

app = FastAPI()

templates = Jinja2Templates(directory="templates")

Base.metadata.create_all(bind=engine)


@app.get("/")
def home(request: Request):

    db = SessionLocal()

    todos = db.query(Todo).all()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "todos": todos
        }
    )


@app.post("/add")
def add(task: str = Form(...)):

    db = SessionLocal()

    todo = Todo(task=task)

    db.add(todo)
    db.commit()

    return RedirectResponse("/", status_code=303)


@app.get("/delete/{todo_id}")
def delete(todo_id: int):

    db = SessionLocal()

    todo = db.query(Todo).filter(
        Todo.id == todo_id
    ).first()

    if todo:
        db.delete(todo)
        db.commit()

    return RedirectResponse("/", status_code=303)