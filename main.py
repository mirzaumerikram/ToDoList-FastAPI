from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Database setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# Model
class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    task = Column(String, nullable=False)

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI(title="Simple To-Do API")

@app.get("/todos")
def get_todos():
    """Get all todos"""
    db = SessionLocal()
    todos = db.query(Todo).all()
    db.close()
    return todos

@app.post("/todos")
def create_todo(task: str):
    """Create a new todo"""
    db = SessionLocal()
    todo = Todo(task=task)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    db.close()
    return {"message": "Todo added!", "todo": {"id": todo.id, "task": todo.task}}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    """Delete a todo by ID"""
    db = SessionLocal()
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        db.close()
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    db.close()
    return {"message": f"Todo with ID {todo_id} deleted!"}
