from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {"id": 1, "title": "Title1", "author": "auth1", "category": "cat1"},
    {"id": 2, "title": "Title2", "author": "auth2", "category": "cat2"},
    {"id": 3, "title": "Title3", "author": "auth3", "category": "cat3"},
    {"id": 5, "title": "Title3", "author": "auth7", "category": "cat3"},
    {"id": 4, "title": "Title3", "author": "auth3", "category": "cat3"},
]   

@app.get("/api")
def first_mes():
    return {"message" : "Hello, This is a FASTAPI application for managing books."}

@app.get("/get-books") # get endpoint READ
def get_books():
    return BOOKS

@app.get("/get-book/{book_id}") #path parameter
def get_book_by_id(book_id: int):
    for book in BOOKS:
        if book_id == book['id']:
            return book
    return {"message": "Book not found"}

@app.get("/books/") #query parameter
def get_books_by_category(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)

    return books_to_return

@app.get("/get-book/{author}/") #path parameter and query parameter 
def get_book_by_id(author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if author == book['author'] or book.get('category').casefold() == category.casefold():
           books_to_return.append(book)
    return books_to_return


############################################################################

@app.post("/book/create_book") # POST endpoint CREATE
def create_book(new_book = Body()):
    BOOKS.append(new_book)

############################################################################

@app.put("/books/update_book/") # PUT endpoint UPDATE
def update_book( updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title') == updated_book.get('title'):
            BOOKS[i] = updated_book
            return BOOKS[i]
        

############################################################################

@app.delete("/books/del_book/{book_id}") # DELETE endpoint DELETE
def del_book( book_id: int):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('id') == book_id:
            BOOKS.pop(i)
           

############################################################################

#fetching all books from a specific author
@app.get("/get_auth_book/{author_name}")
def get_auth_book(author_name: str):
    author_books = []
    for book in BOOKS:
        if book.get('author').casefold() == author_name.casefold():
            author_books.append(book)

    return author_books