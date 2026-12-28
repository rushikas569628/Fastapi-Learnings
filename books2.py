from typing import Optional

from fastapi import FastAPI, HTTPException,Path
from pydantic import BaseModel, Field
from starlette import status

app=FastAPI()
class Book:
    def __init__(self,id:int,title:str,author:str,description:str,rating:int,published_date:int):
        self.id=id
        self.title=title
        self.author=author
        self.description=description
        self.rating=rating
        self.published_date=published_date

#Body() to pydantic BaseModel
class BookRequest(BaseModel):
    id: Optional[int]=Field(description='ID is not needed on create',default=None)
    title:str=Field(min_length=3)
    author:str=Field(min_length=1)
    description:str=Field(min_length=1,max_length=100)
    rating:int=Field(gt=0,lt=5)
    published_date:int=Field(gt=0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "title": "A new book",
                    "author": "Coding",
                    "description": "A new description",
                    "rating": 4,
                    "published_date": 2024
                }
            ]
        }
    }
    
Books=[
    Book(1,"Book 1","Author 1","Description 1",5,2014),
    Book(2,"Book 2","Author 2","Description 2",4,2004),
    Book(3,"Book 3","Author 3","Description 3",3,1924),
    Book(4,"Book 4","Author 4","Description 4",5,1824),
    Book(5,"Book 5","Author 5","Description 5",4,2002),
    Book(6,"Book 6","Author 6","Description 6",3,2000)
]

@app.get("/books",status_code=status.HTTP_200_OK)
async def read_all_books():
    return Books
"""
@app.post("/create-book")
async def create_book(book_request=Body()):
    Books.append(book_request)
"""
"""
@app.post("/create_book")
async def create_book(book_request:BookRequest):
    print(type(book_request))
    new_book=Book(**book_request.dict()) #key/value->book() constructor
    Books.append(new_book)
    return new_book
"""
@app.get("/books/publish/{published_date}",status_code=status.HTTP_200_OK)
async def read_book_by_published_date(published_date:int=Path(gt=0)):
    books_by_published_date=[]
    for book in Books:
        if book.published_date==published_date:
            books_by_published_date.append(book)
    return books_by_published_date
 

@app.get("/books/{book_id}")
async def read_book(book_id:int=Path(gt=0)):
    for book in Books:
        if book.id==book_id:
            return book
    raise HTTPException(status_code=404,detail="Item not found")
    
@app.get("/books/",status_code=status.HTTP_200_OK)
async def read_book_by_rating(book_rating:int):
    books_by_rating=[]
    for book in Books:
        if book.rating==book_rating:
            books_by_rating.append(book)
    return books_by_rating
    
@app.post("/createe_book",status_code=status.HTTP_201_CREATED)
async def createe_book(book_request:BookRequest):
    new_book=Book(**book_request.model_dump())
    Books.append(find_book_by_id(new_book))
    return new_book

def find_book_by_id(book:Book):
    if len(Books)>0:
        book.id=Books[-1].id+1
    else:
        book.id=1
    return book

@app.put("/books/update_book",status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book:BookRequest):
    book_changed=False
    for i in range(len(Books)):
        if Books[i].id==book.id:
            Books[i]=book
            book_changed=True
    if not book_changed:
        raise HTTPException(status_code=404,detail="Item not found")
    
@app.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id:int):
    book_changed=False
    for i in range(len(Books)):
        if Books[i].id==book_id:
            Books.pop(i)
            book_changed=True
            break
    if not book_changed:
        raise HTTPException(status_code=404,detail="Item not found")


