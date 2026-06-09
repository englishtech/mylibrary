from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession

from models.books import BooksModel
from schemas.books import SBookAdd

class BookRepository:
    @classmethod
    async def add_book(cls, book: SBookAdd, session: AsyncSession) -> BooksModel:
        book_dict = book.model_dump()
        book = BooksModel(**book_dict)
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book

    @classmethod
    async def get_all(cls, session: AsyncSession):
        query = select(BooksModel)
        result = await session.execute(query)
        return result.scalars().all()

    @classmethod
    async def get_book(cls, id: int, session: AsyncSession):
        query = select(BooksModel).where(BooksModel.id == id)
        result = await session.execute(query)
        book = result.scalar_one_or_none()
        if not book:
            return None
        return book

    @classmethod
    async def update_book(cls, id: int, book: SBookAdd, session: AsyncSession):
        book_dict = book.model_dump()
        query = select(BooksModel).where(BooksModel.id == id)
        result = await session.execute(query)
        existing_book = result.scalar_one_or_none()
        if not existing_book:
            return None
        query = (
            update(BooksModel)
            .where(BooksModel.id == id)
            .values(**book_dict)
            .returning(BooksModel)
        )
        result = await session.execute(query)
        await session.commit()
        return result.scalar_one_or_none()

    @classmethod
    async def delete_book(cls, id, session: AsyncSession):
        stmt = delete(BooksModel).where(BooksModel.id == id)
        result = await session.execute(stmt)
        await session.commit()
        return result.rowcount > 0
