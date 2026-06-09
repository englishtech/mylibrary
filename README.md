# MyLibrary — REST API для домашней библиотеки

Бэкенд-приложение для управления коллекцией книг, написанное на FastAPI с использованием асинхронного SQLAlchemy и SQLite. Реализована чистая архитектура с разделением ответственности: роутеры, схемы, модели и репозиторий находятся в отдельных модулях.

### Возможности
- Добавление книг с валидацией данных (Pydantic)
- Получение списка всех книг
- Поиск книги по ID
- Полное обновление данных книги (PUT)
- Удаление книги
- Обработка ошибок (404 Not Found, 422 Validation Error)
- Автоматическая документация Swagger UI (/docs) и ReDoc (/redoc)

### Структура
```text
my_library/
├── main.py          # Точка входа и сборка приложения
├── database.py      # Настройка AsyncEngine и сессий
├── repository.py    # Логика БД (BookRepository, без SQL в роутерах)
├── models/books.py  # SQLAlchemy модели
├── schemas/books.py # Pydantic схемы (SBookAdd, SBook)
└── routers/books.py # HTTP эндпоинты
```

### 🛠 Технологии
FastAPI, SQLAlchemy 2.0 (async), SQLite, Pydantic v2, Uvicorn, Python 3.10+.

### 📡 Эндпоинты
| Метод | Путь | Описание | Статус |
|---|---|---|---|
| `POST`   | `/books`       | Добавить книгу               | 201 Created |
| `GET`    | `/books`       | Список всех книг             | 200 OK |
| `GET`    | `/books/{id}`  | Получить книгу по ID         | 200 OK / 404 |
| `PUT`    | `/books/{id}`  | Полное обновление данных     | 200 OK / 404 |
| `DELETE` | `/books/{id}`  | Удалить книгу                | 204 No Content / 404 |

### 💻 Примеры запросов (curl)

**Создать книгу:**
```bash
curl -X POST http://127.0.0.1:8000/books -H "Content-Type: application/json" \
-d '{"title": "1984", "author": "Дж. Оруэлл", "year": 1949, "pages": 328, "is_read": false}'
```

**Получить все книги:**
```bash
curl -X GET http://127.0.0.1:8000/books
```

**Удалить книгу:**
```bash
curl -X DELETE http://127.0.0.1:8000/books/1
```

### Архитектурные решения
- Repository Pattern — вся работа с БД вынесена в BookRepository, роутеры не содержат SQL-запросов.
- Dependency Injection — сессия БД передаётся через Depends(get_db).
- Разделение схем — SBookAdd для входных данных, SBook (с from_attributes=True) для ответа.
- Асинхронность — все эндпоинты и методы репозитория используют async/await.
- HTTP-статусы — используются именованные константы status.HTTP_*.

> Документация Swagger доступна по адресу: `http://127.0.0.1:8000/docs`