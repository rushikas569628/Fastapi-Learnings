from fastapi import FastAPI,Depends, HTTPException, Path,status
from typing import Annotated
import models
from models import Todo
from database import engine,SessionLocal
from sqlalchemy.orm import Session
from pydantic import BaseModel,Field

app=FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

class TodoRequest(BaseModel):
    priority:int=Field(gt=0,lt=6)
    complete:bool
    title:str=Field(min_length=3)
    description:str=Field(min_length=3)

@app.get("/",status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):
    return db.query(Todo).all()

#get todo by id if not raise exception based on status code
@app.get("/todo/{todo_id}",status_code=status.HTTP_200_OK)
async def read_todo(db:db_dependency,todo_id:int=Path(gt=0)):
   todo_model=db.query(Todo).filter(Todo.id==todo_id).first()
   if todo_model is not None:
       return todo_model
   raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Todo not found.')

@app.post("/todo",status_code=201)
async def create_todo(db:db_dependency,todo_request:TodoRequest):
    todo_model=Todo(**todo_request.model_dump())
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model

@app.put("/todos/{todo_id}",status_code=204)
async def update_todo(db:db_dependency,todo_request:TodoRequest,todo_id:int=Path(gt=0)):
    todo_model=db.query(Todo).filter(Todo.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="Todo not found.")
    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete
    db.add(todo_model)
    db.commit()

@app.delete("/todos/{todo_id}",status_code=204)
async def delete_todo(db:db_dependency,todo_id:int=Path(gt=0)):
    todo_model=db.query(Todo).filter(Todo.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="Todo not found.")
    db.delete(todo_model)
    db.commit()
