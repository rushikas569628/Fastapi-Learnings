from fastapi import FastAPI

app=FastAPI()

books=[{"author":"John", "title":"Book1"},
       {"author":"Jane", "title":"Book2"},
       {"author":"Bob Abraham", "title":"Book3"},
       {"author":"Alice", "title":"Book4"},
       {"author":"Charlie", "title":"Book5"}]

@app.get("/books/author")
def read_books():
    return books

@app.get("/books/{author_name}")
def read_book_by_author(author_name:str):
    for book in books:
        if book.get("author").casefold()==author_name.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/{dynamic_param}")
def read_books(dynamic_param):
    return {'dynamic_param': dynamic_param}