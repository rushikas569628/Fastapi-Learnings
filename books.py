from fastapi import Body,FastAPI

app=FastAPI()

#GET endpoint
@app.get("/api-endpoint")
async def first_api():
    return{"message":"Hello there!"}

books=[ {"title": "Book 1", "author": "Author 1",'category': "Fiction"},
     {"title": "Book 2", "author": "Author 2",'category': "Science"},
    {"title": "Book 3", "author": "Author 3",'category': "Math"}
]

@app.get("/books")
async def return_books():
    return books

@app.get("/books/mybook")
async def read_all_books():
    return books

@app.get("/books/{book_title}")
async def read_book(book_title:str):
    for book in books:
        if book.get('title').casefold()==book_title.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/{book_title}/author/{author_name}")
async def read_book_by_author(book_title:str, author_name:str):
    for book in books:
        if book.get('title').casefold()==book_title.casefold() and book.get('author').casefold()==author_name.casefold():
            return book
    return {"error": "Book not found"}      


# Query parameter
@app.get("/books/")
async def read_category_by_query(category:str):
    books_to_return=[]
    for book in books:
        if book.get("category").casefold()==category.casefold():
            books_to_return.append(book)
    return books_to_return

# query parameter with path parameter
@app.get("/books/{author_name}/")
async def read_by_author_and_category(author_name:str,category:str):
    books_to_return=[]
    for book in books:
        if book.get("author").casefold()==author_name.casefold() and book.get("category").casefold()==category.casefold():
            books_to_return.append(book)
    return books_to_return

#path parameter
@app.get("/books/{dynamic_param}")
async def read_all_books(dynamic_param):
    return {'dynamic_param':dynamic_param}

#POST endpoint
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    books.append(new_book)
    return new_book

#PUT endpoint
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(books)):
        if books[i].get('title').casefold()==updated_book.get('title').casefold():
            books[i]=updated_book
            return {"message": "Book updated"}
    return {"error": "Book not found"}


#DELETE endpoint
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title:str):
    for i in range(len(books)):
        if books[i].get("title").casefold()==book_title.casefold():
            books.pop(i)
            return {"message": "Book deleted"}
    return {"error": "Book not found"}
