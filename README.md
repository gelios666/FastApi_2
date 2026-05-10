# FastAPI Advertisement Service

REST API сервис объявлений купли/продажи на FastAPI.

## Возможности

### Объявления

- Создание объявления
- Получение объявления по id
- Обновление объявления
- Удаление объявления
- Поиск объявлений
- Фильтрация по цене
- Пагинация

### Пользователи

- Регистрация пользователя
- Получение пользователя
- Обновление пользователя
- Удаление пользователя

### Авторизация

- JWT авторизация
- Срок действия токена: 48 часов
- Роли:
  - user
  - admin

---

# Стек технологий

- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Docker
- JWT
- Passlib

---

# Структура проекта

```text
app/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── auth.py
├── dependencies.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
```

---

# Запуск проекта

## 1. Клонировать репозиторий

```bash
git clone <repo_url>
cd FastApi_1
```

---

## 2. Запуск через Docker

```bash
docker compose up --build
```

---

## 3. Swagger документация

После запуска:

```text
http://localhost:8000/docs
```

---

# Авторизация

## Логин

### POST /login

Пример запроса:

```json
{
  "username": "admin",
  "password": "123456"
}
```

Пример ответа:

```json
{
  "token": "jwt_token"
}
```

---

# Использование токена

В Swagger:

1. Нажать Authorize
2. Ввести:

```text
Bearer YOUR_TOKEN
```

---

# Роли пользователей

## user

Может:

- создавать объявления
- изменять свои объявления
- удалять свои объявления
- изменять свой профиль
- удалять свой профиль

---

## admin

Может:

- выполнять любые действия
- управлять любыми пользователями
- управлять любыми объявлениями

---

# API Endpoints

## Users

| Метод | Endpoint | Описание |
|---|---|---|
| POST | /user | Создать пользователя |
| GET | /user/{id} | Получить пользователя |
| PATCH | /user/{id} | Обновить пользователя |
| DELETE | /user/{id} | Удалить пользователя |

---

## Advertisements

| Метод | Endpoint |
|---|---|
| POST | /advertisement |
| GET | /advertisement/{id} |
| PATCH | /advertisement/{id} |
| DELETE | /advertisement/{id} |
| GET | /advertisement |

---

# Поиск объявлений

Пример:

```text
/advertisement?title=iphone&min_price=100&max_price=1000&limit=10&offset=0
```

---

# Переменные поиска

| Параметр | Описание |
|---|---|
| title | Поиск по названию |
| min_price | Минимальная цена |
| max_price | Максимальная цена |
| limit | Количество записей |
| offset | Смещение |

---

# HTTP статусы

| Код | Описание |
|---|---|
| 200 | Успешно |
| 201 | Создано |
| 204 | Удалено |
| 401 | Не авторизован |
| 403 | Недостаточно прав |
| 404 | Не найдено |
| 422 | Ошибка валидации |

---

# Пример запуска без Docker

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск PostgreSQL

Нужно создать базу:

```text
fastapi_db
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```