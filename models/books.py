from sqlalchemy.orm import Mapped, mapped_column
from database import Model
from typing import Optional

class BooksModel(Model):
    __tablename__ = "bookd"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    title: Mapped[str]
    author: Mapped[str]
    year: Mapped[Optional[int]]
    pages: Mapped[Optional[int]]
    is_read: Mapped[bool] = mapped_column(default=False)
