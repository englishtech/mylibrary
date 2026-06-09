from fastapi import FastAPI
from routers.books import router as tasks_router
from models.books import BooksModel
from contextlib import asynccontextmanager
from database import engine, Model


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    
    print("База данных готова к работе")
    
    yield  # Разделяет старт и выключение
    
    # --- КОД ПРИ ВЫКЛЮЧЕНИИ ---
    print("Выключение сервера")

app = FastAPI(
    lifespan=lifespan,
    title="Book Manager API",
    description="API для домашней библиотеки",
    version="1.0.0"
)

app.include_router(tasks_router)