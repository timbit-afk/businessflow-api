# BusinessFlow CRM API

REST API для управления клиентами, товарами, заказами и бизнес-аналитикой.

Проект разработан на **Django + Django REST Framework** и предназначен для автоматизации основных процессов малого бизнеса.

## Возможности

* 🔐 JWT-аутентификация
* 👥 Пользователи и менеджеры
* 👤 CRM-клиенты
* 📦 Управление товарами
* 📂 Категории товаров
* 📊 Контроль складских остатков
* 🛒 Создание заказов
* 💰 Автоматический расчёт стоимости заказа
* 🔄 Управление статусами заказов
* 📈 Dashboard с бизнес-статистикой
* 🔎 Поиск, фильтрация и сортировка
* 👨‍💼 Разграничение доступа менеджеров
* 📚 Swagger / OpenAPI документация
* 🐘 PostgreSQL

## Технологии

* Python 3.14
* Django 6.1
* Django REST Framework 3.18
* PostgreSQL
* Simple JWT
* django-filter
* drf-spectacular
* psycopg2-binary

## Структура проекта

```text
businessflow/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── users/
│
├── customers/
│
├── products/
│
├── orders/
│
├── dashboard/
│
├── manage.py
├── requirements.txt
├── schema.yml
├── .gitignore
└── README.md
```

## Основные API

### Authentication

```text
POST /api/token/
POST /api/token/refresh/
```

JWT используется для защиты API.

### Customers

```text
GET    /api/customers/
POST   /api/customers/
GET    /api/customers/{id}/
PATCH  /api/customers/{id}/
DELETE /api/customers/{id}/
```

Поддерживаются:

* поиск;
* фильтрация по статусу;
* фильтрация по менеджеру;
* сортировка.

### Products

```text
GET    /api/products/
POST   /api/products/
GET    /api/products/{id}/
PATCH  /api/products/{id}/
DELETE /api/products/{id}/
```

Поддерживаются:

* категории;
* цены;
* остатки;
* минимальный остаток;
* активность товара;
* поиск;
* фильтрация;
* сортировка.

### Orders

```text
GET    /api/orders/
POST   /api/orders/
GET    /api/orders/{id}/
PATCH  /api/orders/{id}/
DELETE /api/orders/{id}/
```

Изменение статуса:

```text
PATCH /api/orders/{id}/status/
```

Доступные статусы:

```text
pending
processing
completed
cancelled
```

При создании заказа:

* цена берётся из базы данных;
* рассчитывается общая стоимость;
* количество товара уменьшается на складе;
* проверяется наличие товара;
* используется транзакция базы данных.

### Dashboard

```text
GET /api/dashboard/
```

Возвращает основные показатели бизнеса:

```json
{
  "total_customers": 0,
  "total_products": 0,
  "total_orders": 0,
  "total_revenue": 0,
  "low_stock_products": 0,
  "pending_orders": 0,
  "processing_orders": 0,
  "completed_orders": 0,
  "cancelled_orders": 0
}
```

## Swagger

После запуска проекта документация доступна по адресу:

```text
http://127.0.0.1:8000/swagger/
```

OpenAPI schema:

```text
http://127.0.0.1:8000/api/schema/
```

## Установка

Клонировать репозиторий:

```bash
git clone YOUR_REPOSITORY_URL
cd businessflow
```

Создать виртуальное окружение:

```bash
python -m venv .venv
```

Активировать:

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Создать `.env` и указать настройки базы данных.

Применить миграции:

```bash
python manage.py migrate
```

Создать администратора:

```bash
python manage.py createsuperuser
```

Запустить сервер:

```bash
python manage.py runserver
```

## Безопасность

Секретные данные не должны храниться в Git.

Используется `.env` для:

* SECRET_KEY;
* паролей базы данных;
* других секретных настроек.

Файл `.env` добавлен в `.gitignore`.

JWT-токены и пароли пользователей не должны публиковаться в репозитории.

## Авторизация

Для защищённых endpoint используется JWT.

Получить токен:

```text
POST /api/token/
```

Пример:

```json
{
  "username": "admin",
  "password": "your_password"
}
```

После получения `access` token его необходимо передавать в HTTP-заголовке:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## Роли

### Administrator

Администратор имеет доступ ко всем данным системы.

### Manager

Менеджер работает со своими клиентами и заказами в соответствии с настройками доступа.

## Проверка проекта

Проверить Django:

```bash
python manage.py check
```

Сгенерировать OpenAPI schema:

```bash
python manage.py spectacular --file schema.yml
```

## Цель проекта

BusinessFlow создан как демонстрационный backend-проект для практики:

* Django;
* REST API;
* PostgreSQL;
* JWT;
* CRM;
* складского учёта;
* заказов;
* бизнес-аналитики;
* API-документации.

## Статус

**Project status: Completed ✅**

BusinessFlow готов к демонстрации в портфолио.
