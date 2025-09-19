# QA Service (Questions & Answers API)

Простой API-сервис для вопросов и ответов на Django + DRF + PostgreSQL.

---

## 🔹 Технологии

- Python 3.11
- Django 5.2
- Django REST Framework
- PostgreSQL
- Docker + docker-compose
- pytest (тесты)

---

## 🔹 Запуск проекта локально (без Docker)

1. Клонируем репозиторий:

```bash
git clone <REPO_URL>
cd project2

#Создаём виртуальное окружение:
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

#Устанавливаем зависимости:
pip install -r requirements.txt

#Создаём .env с настройками БД и секретов:

DB_NAME=qa_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DEBUG=True
SECRET_KEY=your_secret_key_here
ALLOWED_HOSTS=*

#Применяем миграции:
python manage.py migrate

#Создаём суперпользователя (для админки):
python manage.py createsuperuser

#Запускаем сервер:
python manage.py runserver

#Запуск через Docker

Клонируем репозиторий:
git clone <REPO_URL>
cd project2
#Создаём .env файл (как выше).

#Запускаем Docker:
docker-compose up --build
#Django API доступен на http://localhost:8000/api/questions/

#PostgreSQL на localhost:5432
# Примеры API запросов
# Создание вопроса
curl -X POST http://localhost:8000/api/questions/ \
-H "Content-Type: application/json" \
-d '{"text": "Это тестовый вопрос"}'

# Получение списка вопросов
curl http://localhost:8000/api/questions/

# Получение вопроса с ответами
curl http://localhost:8000/api/questions/1/

# Удаление вопроса
curl -X DELETE http://localhost:8000/api/questions/1/

# Создание ответа
curl -X POST http://localhost:8000/api/questions/1/answers/ \
-H "Content-Type: application/json" \
-d '{"user_id": "user123", "text": "Это ответ"}'

# Получение ответа
curl http://localhost:8000/api/answers/1/

# Удаление ответа
curl -X DELETE http://localhost:8000/api/answers/1/

🔹 Документация OpenAPI / Swagger

Установлен drf-spectacular.

Схема OpenAPI:

http://localhost:8000/api/schema/


Swagger UI:

http://localhost:8000/api/docs/


Можно тестировать все эндпоинты прямо в браузере.

Тестирование
pytest


Все тесты покрывают:

CRUD вопросов

CRUD ответов

Проверку каскадного удаления

Валидацию ответов на существование вопроса
