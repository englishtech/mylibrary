from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

class SBookBase(BaseModel):
    title: str = Field(
        ..., 
        min_length=2, 
        max_length=100,
        description="Название книги"
    )
    author: str = Field(
        ..., 
        min_length=2,
        max_length=100,
        description="Автор книги"
    )
    year: int = Field(
        gt=0,
        le=datetime.now().year,
        description="Год издания"
    )
    pages: int = Field(
        gt=10,
        le=1000,
        description="Количество страниц"
    )
    is_read: Optional[bool] = Field(
        default=False,
        description="Прочитана ли книга"
    )

class SBookAdd(SBookBase):
    pass

class SBook(SBookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)