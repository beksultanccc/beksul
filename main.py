from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
class Book(BaseModel):
    id: int | None = None
    title: str
    author: str
    year: int
books_db = []
next_id = 1
@app.get("/books")
def get_books():
    return books_db
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Кітап табылмады")

@app.post("/books")
def add_book(book: Book):
    global next_id
    book.id = next_id
    next_id += 1
    books_db.append(book.model_dump())
    return {"message": "Кітап қосылды", "book": book}

@app.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for b in books_db:
        if b["id"] == book_id:
            b["title"] = updated_book.title
            b["author"] = updated_book.author
            b["year"] = updated_book.year
            return {"message": "Кітап жаңартылды", "book": b}
    raise HTTPException(status_code=404, detail="Кітап табылмады")

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for b in books_db:
        if b["id"] == book_id:
            books_db.remove(b)
            return {"message": "Кітап жойылды"}
    raise HTTPException(status_code=404, detail="Кітап табылмады")
