from sqlmodel import delete, select

from models.book import Book



def create_book(payload: Book, db):
    db.add(payload)
    db.commit()
    db.refresh(payload)
    return payload

def get_all_books(db):
    statement = select(Book)
    books= db.exec(statement).all()
    return books


def get_book_by_id(book_id: int, db):
    statement = select((Book).where(Book.id == book_id))
    book = db.exec(statement).first()
    return book

def delete_book_by_id(book_id:int , db):
    statement=select(Book).where(Book.id == book_id)
    book = db.exec(statement).first()
    if book:
        db.delete(book)
        db.commit()
        return {"message": "Book deleted"}
    return {"message": "Book not found"}


def update_book(book_id: int, payload : Book, db):
    statement = select(Book).where(Book.id == book_id)
    book = db.exec(statement).first()
    if book:
        book.title = payload.title
        book.author = payload.author
        book.year = payload.year
        book.isbn = payload.isbn
        book.available = payload.available
        db.add(book)
        db.refresh(book)
        return book
    return None