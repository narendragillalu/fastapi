from typing import Optional


from sqlmodel import SQLModel, Field


class Book(SQLModel, table=True):

    id: int = Field(default=None, primary_key=True)
    title: str = Field()
    author: str = Field()
    year: Optional[int]
    isbn: Optional[int]
    available: bool = Field(default=True)