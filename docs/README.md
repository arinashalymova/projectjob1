# JobHunter — Трекер поиска работы

Персональная CRM-система для соискателя. Веб-приложение позволяет отслеживать отклики на вакансии, управлять статусами заявок и видеть статистику по всем своим откликам в одном месте.

JobHunter помогает организовать процесс поиска работы: вы можете добавлять компании, создавать заявки с указанием должности и даты отклика, а также отслеживать их статус (отправлено, интервью, оффер, отказ). Каждый пользователь видит только свои данные, что обеспечивает приватность и безопасность.

---

## Features

- 🔐 **Регистрация и авторизация** — полноценная система аутентификации пользователей
- 📝 **CRUD-операции для заявок** — создание, просмотр, редактирование и удаление откликов
- 🏢 **Управление компаниями** — добавление компаний с указанием сайта и местоположения
- 🔒 **Изоляция данных** — каждый пользователь видит только свои заявки
- 📊 **Dashboard со статистикой** — общее количество откликов и разбивка по статусам
- 🎨 **Цветовая индикация статусов**:
  - 🔵 Applied (Отправлено) — синий
  - 🟡 Interview (Интервью) — жёлтый
  - 🟢 Offer (Оффер) — зелёный
  - 🔴 Rejected (Отказ) — красный
- 🌐 **REST API** — полноценный API для интеграции с внешними приложениями
- 📱 **Адаптивный дизайн** — Bootstrap 5 для корректного отображения на всех устройствах

---

## Tech Stack

| Категория | Технология | Версия |
|-----------|------------|--------|
| **Язык** | Python | 3.10+ |
| **Фреймворк** | Django | 4.2 |
| **REST API** | Django REST Framework | 3.14 |
| **База данных** | SQLite | 3 |
| **Frontend** | Bootstrap | 5 |
| **Шаблонизатор** | Django Templates | — |

---

## Installation

### Предварительные требования
- Python 3.10 или выше
- pip (менеджер пакетов Python)

### Пошаговая установка

```bash
# 1. Распакуйте архив и перейдите в папку проекта
cd job-application-tracker

# 2. Создание виртуального окружения
python -m venv venv

# 3. Активация виртуального окружения
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

# 4. Переход в директорию Django-проекта и установка зависимостей
cd jobhunter
pip install -r requirements.txt

# 5. Применение миграций базы данных
python manage.py migrate

# 6. Создание суперпользователя (администратора)
python manage.py createsuperuser

# 7. Запуск сервера разработки
python manage.py runserver
```

### Доступ к приложению

После запуска сервера откройте в браузере:
- **Главная страница**: http://127.0.0.1:8000/
- **Админ-панель**: http://127.0.0.1:8000/admin/
- **API**: http://127.0.0.1:8000/api/

---

## Screenshots

### Главная страница (Dashboard)
![Dashboard](images/Dashboard.png)
*Статистика откликов пользователя с разбивкой по статусам*

### Список заявок
![Application List](images/Applications.png)
*Таблица всех откликов с цветовой индикацией статусов*

### Форма создания заявки
![Application Form](images/Application%20Form.png)
*Форма добавления нового отклика на вакансию*

### Страница регистрации
![Registration](images/Register.png)
*Форма регистрации нового пользователя*

### Админ-панель
![Admin Panel](images/Admin.png)
*Django Admin для управления данными*

---

## Architecture

### Архитектурная схема

```
┌─────────────────────────────────────────────────────────────────┐
│                         КЛИЕНТ                                  │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐         │
│  │   Браузер   │    │   Postman   │    │  Внешнее    │         │
│  │  (HTML/CSS) │    │   (API)     │    │ приложение  │         │
│  └──────┬──────┘    └──────┬──────┘    └──────┬──────┘         │
└─────────┼──────────────────┼──────────────────┼─────────────────┘
          │                  │                  │
          │ HTTP/HTTPS       │ REST API         │ REST API
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                     DJANGO BACKEND                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    URL Router                            │   │
│  │         (jobhunter/urls.py, tracker/urls.py)            │   │
│  └─────────────────────┬───────────────────────────────────┘   │
│                        │                                        │
│           ┌────────────┴────────────┐                          │
│           ▼                         ▼                          │
│  ┌─────────────────┐      ┌─────────────────┐                  │
│  │   Views (CBV)   │      │   ViewSets      │                  │
│  │   (views.py)    │      │ (serializers.py)│                  │
│  │                 │      │                 │                  │
│  │  - HomeView     │      │  - Application  │                  │
│  │  - ListView     │      │    ViewSet      │                  │
│  │  - CreateView   │      │  - Company      │                  │
│  │  - UpdateView   │      │    ViewSet      │                  │
│  │  - DeleteView   │      │                 │                  │
│  └────────┬────────┘      └────────┬────────┘                  │
│           │                        │                            │
│           └────────────┬───────────┘                           │
│                        ▼                                        │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    Models (ORM)                          │   │
│  │                    (models.py)                           │   │
│  │         Company ◄────────── Application ──────► User     │   │
│  └─────────────────────────────┬───────────────────────────┘   │
└────────────────────────────────┼────────────────────────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │      SQLite Database    │
                    │       (db.sqlite3)      │
                    │                         │
                    │  - auth_user            │
                    │  - tracker_company      │
                    │  - tracker_application  │
                    └─────────────────────────┘
```

### Компоненты системы

| Компонент | Описание | Файлы |
|-----------|----------|-------|
| **URL Router** | Маршрутизация запросов | `urls.py` |
| **Views** | Class-Based Views для веб-интерфейса | `views.py` |
| **ViewSets** | DRF ViewSets для REST API | `serializers.py` |
| **Models** | ORM-модели данных | `models.py` |
| **Forms** | Django ModelForms | `forms.py` |
| **Templates** | HTML-шаблоны с Bootstrap | `templates/` |
| **Database** | SQLite база данных | `db.sqlite3` |

---

## ER-Diagram

### Диаграмма сущность-связь

![ER Diagram](images/dbdiagram.png)

### Описание таблиц

#### auth_user (Django встроенная модель)

| Поле | Тип | Описание |
|------|-----|----------|
| id | INTEGER | Первичный ключ |
| username | VARCHAR(150) | Имя пользователя |
| email | VARCHAR(254) | Email |
| password | VARCHAR(128) | Хеш пароля |

#### tracker_application

| Поле | Тип | Описание |
|------|-----|----------|
| id | BIGINT | Первичный ключ |
| user_id | INTEGER | FK → auth_user.id |
| company_id | BIGINT | FK → tracker_company.id |
| position | VARCHAR(255) | Должность |
| status | VARCHAR(20) | Статус заявки |
| date_applied | DATETIME | Дата отклика |
| notes | TEXT | Заметки |
| created_at | DATETIME | Дата создания (auto) |
| updated_at | DATETIME | Дата обновления (auto) |

#### tracker_company

| Поле | Тип | Описание |
|------|-----|----------|
| id | BIGINT | Первичный ключ |
| name | VARCHAR(255) | Название компании |
| website | VARCHAR(200) | Сайт компании |
| location | VARCHAR(255) | Местоположение |

### Связи между таблицами

| Связь | Тип | Описание |
|-------|-----|----------|
| `auth_user` → `tracker_application` | 1:N | Один пользователь может иметь много заявок |
| `tracker_company` → `tracker_application` | 1:N | Одна компания может быть в нескольких заявках |

---

## API Documentation

REST API доступен по адресу `/api/` и требует аутентификации.

### Аутентификация

API использует сессионную аутентификацию Django. Для доступа необходимо:
1. Войти в систему через веб-интерфейс (`/accounts/login/`)
2. Или использовать Basic Auth в заголовке запроса

### Эндпоинты Applications

| Метод | URL | Описание | Тело запроса |
|-------|-----|----------|--------------|
| `GET` | `/api/applications/` | Список всех заявок текущего пользователя | — |
| `POST` | `/api/applications/` | Создание новой заявки | JSON |
| `GET` | `/api/applications/{id}/` | Получение заявки по ID | — |
| `PUT` | `/api/applications/{id}/` | Полное обновление заявки | JSON |
| `PATCH` | `/api/applications/{id}/` | Частичное обновление заявки | JSON |
| `DELETE` | `/api/applications/{id}/` | Удаление заявки | — |

#### Пример запроса: Создание заявки

```http
POST /api/applications/
Content-Type: application/json

{
    "company": 1,
    "position": "Backend Developer",
    "status": "Applied",
    "date_applied": "2025-12-10T10:30:00Z",
    "notes": "Отправил резюме через сайт компании"
}
```

#### Пример ответа: Список заявок

```json
[
    {
        "id": 1,
        "company": 1,
        "company_name": "Google",
        "position": "Software Engineer",
        "status": "Interview",
        "date_applied": "2025-12-05T09:00:00Z",
        "notes": "Первое интервью назначено на 20 декабря",
        "created_at": "2025-12-05T09:00:00Z",
        "updated_at": "2025-12-08T14:30:00Z"
    }
]
```

### Эндпоинты Companies

| Метод | URL | Описание | Тело запроса |
|-------|-----|----------|--------------|
| `GET` | `/api/companies/` | Список всех компаний | — |
| `POST` | `/api/companies/` | Создание новой компании | JSON |
| `GET` | `/api/companies/{id}/` | Получение компании по ID | — |
| `PUT` | `/api/companies/{id}/` | Полное обновление компании | JSON |
| `PATCH` | `/api/companies/{id}/` | Частичное обновление компании | JSON |
| `DELETE` | `/api/companies/{id}/` | Удаление компании | — |

#### Пример запроса: Создание компании

```http
POST /api/companies/
Content-Type: application/json

{
    "name": "Яндекс",
    "website": "https://yandex.ru",
    "location": "Москва, Россия"
}
```

### Модели данных API

#### Application

| Поле | Тип | Обязательное | Описание |
|------|-----|--------------|----------|
| `id` | integer | read-only | ID заявки |
| `company` | integer | да | ID компании |
| `company_name` | string | read-only | Название компании |
| `position` | string | да | Должность |
| `status` | string | нет | Статус: `Applied`, `Interview`, `Offer`, `Rejected` |
| `date_applied` | datetime | да | Дата отклика (ISO 8601) |
| `notes` | string | нет | Заметки |
| `created_at` | datetime | read-only | Дата создания |
| `updated_at` | datetime | read-only | Дата обновления |

#### Company

| Поле | Тип | Обязательное | Описание |
|------|-----|--------------|----------|
| `id` | integer | read-only | ID компании |
| `name` | string | да | Название компании |
| `website` | string | нет | URL сайта компании |
| `location` | string | нет | Местоположение |

### HTTP статусы ответов

| Код | Описание |
|-----|----------|
| `200 OK` | Успешный запрос |
| `201 Created` | Ресурс успешно создан |
| `204 No Content` | Ресурс успешно удален |
| `400 Bad Request` | Ошибка валидации данных |
| `401 Unauthorized` | Требуется аутентификация |
| `403 Forbidden` | Доступ запрещен |
| `404 Not Found` | Ресурс не найден |

---

## Project Structure

```
job-application-tracker/
├── docs/                     # Документация
│   ├── README.md            # Документация проекта
│   ├── images/              # Скриншоты и диаграммы
│   └── *.pdf                # Лабораторные работы
│
└── jobhunter/               # Django-проект
    ├── manage.py            # Утилита управления Django
    ├── requirements.txt     # Зависимости Python
    ├── db.sqlite3           # База данных SQLite
    │
    ├── jobhunter/           # Настройки проекта
    │   ├── __init__.py
    │   ├── settings.py      # Конфигурация Django
    │   ├── urls.py          # Корневые URL-маршруты
    │   └── wsgi.py          # WSGI-конфигурация
    │
    └── tracker/             # Основное приложение
        ├── __init__.py
        ├── admin.py         # Настройка Django Admin
        ├── forms.py         # Django ModelForms
        ├── models.py        # ORM-модели (Company, Application)
        ├── serializers.py   # DRF Serializers и ViewSets
        ├── urls.py          # URL-маршруты приложения
        ├── views.py         # Class-Based Views
        │
        ├── migrations/      # Миграции базы данных
        │   ├── __init__.py
        │   └── 0001_initial.py
        │
        └── templates/       # HTML-шаблоны
            ├── registration/
            │   ├── login.html
            │   └── register.html
            └── tracker/
                ├── base.html
                ├── home.html
                ├── application_list.html
                ├── application_form.html
                ├── application_confirm_delete.html
                └── company_form.html
```

---

## License

MIT License — свободное использование, модификация и распространение.