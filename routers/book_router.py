from typing import List

from fastapi import APIRouter, Depends
from sqlmodel import Session
from db.db import get_db
from models.book import Book
from service import book_service

book_router = APIRouter(
    prefix="/v1",
    tags=["bookManagement"]
)

@book_router.post("/books", status_code=201, response_model=Book, summary="Create a book", tags=["Books"])
async def add_book(book: Book, db: Session = Depends(get_db)):
    return book_service.create_book(book, db)



@book_router.get("/books/{book_id}", status_code=200, response_model=Book, summary="Read a book by ID")
async def read_books_by_id(book_id: int,db: Session = Depends(get_db)):
    return book_service.get_book_by_id(book_id, db)

@book_router.get("/books", status_code=200, response_model=List[Book], summary="List all books")
async def read_books(db: Session = Depends(get_db)):
    return book_service.get_all_books(db)

@book_router.put("/books/{book_id}",  status_code=200, response_model=Book, summary="Update a book")
async def update_item(book_id: int, updated_book: Book, db: Session = Depends(get_db)):
    return book_service.update_book(book_id, updated_book, db)

@book_router.delete("/books/{book_id}", status_code=204, summary="delete a book")
async def delete_books(book_id: int, db: Session = Depends(get_db)):
   return book_service.delete_book_by_id(book_id, db)

