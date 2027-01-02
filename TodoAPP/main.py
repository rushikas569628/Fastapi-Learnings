from fastapi import FastAPI,Depends, HTTPException
from typing import Annotated
import models
from models import Todo
from database import engine,SessionLocal
from sqlalchemy.orm import Session

app=FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@app.get("/")
async def read_all(db: db_dependency):
    return db.query(Todo).all()

#get todo by id if not raise exception based on status code
@app.get("/todo/{todo_id}")
async def read_todo(db:db_dependency,todo_id:int):
   todo_model=db.query(Todo).filter(Todo.id==todo_id).first()
   if todo_model is not None:
       return todo_model
   raise HTTPException(status_code=404,detail='Todo not found.')