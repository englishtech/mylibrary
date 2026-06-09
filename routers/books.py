from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db

from fastapi import APIRouter, status, HTTPException, Depends
from schemas.books import SBookAdd, SBook
from repository import BookRepository

router = APIRouter(
    prefix="/books",
    tags=["Книги"]
)

books = []

@router.post("", response_model=SBook, status_code=status.HTTP_201_CREATED)
async def create_book(
    book: SBookAdd,
    session: AsyncSession = Depends(get_db),
):
    book_model = await BookRepository.add_book(book, session)
    return book_model
    # Если без БД:
    # book_dict = book.model_dump()
    # book_dict["id"] = len(books) + 1
    # books.append(book_dict)
    # return book_dict


@router.get("", response_model=List[SBook], status_code=status.HTTP_200_OK)
async def get_books(
    session: AsyncSession = Depends(get_db),
):
    books_models = await BookRepository.get_all(session)
    if books_models:
        return books_models
    # Если без БД:
    # if books:
    #     return books
    raise HTTPException(status_code=404, detail="Книг не найдено")


@router.get("/{id}", response_model=SBook, status_code=status.HTTP_200_OK)
async def get_book_by_id(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    book = await BookRepository.get_book(id, session)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book

"""
    for book in books:
        if book["id"] == id:
            return book 
    raise HTTPException(status_code=404, detail="Книга не найдена")
    """

@router.put("/{id}", response_model=SBook, status_code=status.HTTP_200_OK)
async def update_book_complete(
    id: int,
    book: SBookAdd,
    session: AsyncSession = Depends(get_db),
):
    updated_book = await BookRepository.update_book(id, book, session)
    if not updated_book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return updated_book
    """
    for i, book in enumerate(books):
        if book["id"] == id:
            new_book = book.model_dump()
            new_book["id"] = id
            books[i] = new_book
            return new_book
    """

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(
    id: int,
    session: AsyncSession = Depends(get_db),
):
    result = await BookRepository.delete_book(id, session)
    if not result:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    """
    for i, book in enumerate(books):
        if book["id"] == id:
            del books[i]
            return
    """        
