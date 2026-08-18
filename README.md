# BusinessFlow CRM API

Backend-проект CRM-системы для работы с клиентами, товарами и заказами.

Проект я разработал на Python с использованием Django и Django REST Framework. Основная задача проекта — реализовать API для основных процессов небольшого бизнеса: работа с клиентами, товарами, заказами и просмотр общей статистики.

## Что реализовано

1. JWT-аутентификация
2. Пользователи и роли
3. Работа с CRM-клиентами
4. Создание и редактирование товаров
5. Категории товаров
6. Учёт остатков на складе
7. Создание заказов
8. Автоматический расчёт суммы заказа
9. Изменение статусов заказов
10. Проверка наличия товара
11. Поиск, фильтрация и сортировка
12. Разграничение доступа для пользователей
13. Dashboard с основной статистикой
14. Swagger / OpenAPI документация
15. PostgreSQL в качестве базы данных

## Технологии

1. Python 3.14
2. Django 6.1
3. Django REST Framework 3.18
4. PostgreSQL
5. Simple JWT
6. django-filter
7. drf-spectacular
8. psycopg2-binary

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
├── customers/
├── products/
├── orders/
├── dashboard/
│
├── manage.py
├── requirements.txt
├── schema.yml
├── .gitignore
└── README.md
```

## API

### Авторизация

```text
POST /api/token/
POST /api/token/refresh/
```

Для авторизации в API используется JWT.

После получения access token его нужно передавать в запросах:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

### Customers

```text
GET    /api/customers/
POST   /api/customers/
GET    /api/customers/{id}/
PATCH  /api/customers/{id}/
DELETE /api/customers/{id}/
```

Для клиентов реализованы:

1. Создание и редактирование
2. Удаление
3. Поиск
4. Фильтрация по статусу
5. Фильтрация по менеджеру
6. Сортировка

### Products

```text
GET    /api/products/
POST   /api/products/
GET    /api/products/{id}/
PATCH  /api/products/{id}/
DELETE /api/products/{id}/
```

Для товаров можно работать с:

1. Категориями
2. Ценой
3. Количеством на складе
4. Минимальным остатком
5. Активностью товара

Также реализованы поиск, фильтрация и сортировка.

### Orders

```text
GET    /api/orders/
POST   /api/orders/
GET    /api/orders/{id}/
PATCH  /api/orders/{id}/
DELETE /api/orders/{id}/
```

Для изменения статуса заказа:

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

При создании заказа система:

1. Получает актуальную цену товара из базы
2. Рассчитывает общую сумму
3. Проверяет наличие товара
4. Уменьшает остаток на складе
5. Выполняет операции с использованием транзакции базы данных

## Dashboard

```text
GET /api/dashboard/
```

Dashboard показывает основную статистику по системе:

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

## Swagger / OpenAPI

После запуска проекта Swagger доступен по адресу:

```text
http://127.0.0.1:8000/swagger/
```

OpenAPI schema:

```text
http://127.0.0.1:8000/api/schema/
```

## Установка

1. Склонировать репозиторий:

```bash
git clone YOUR_REPOSITORY_URL
cd businessflow
```

2. Создать виртуальное окружение:

```bash
python -m venv .venv
```

3. Активировать его.

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

4. Установить зависимости:

```bash
pip install -r requirements.txt
```

5. Создать файл `.env` и указать необходимые настройки базы данных и Django.

6. Выполнить миграции:

```bash
python manage.py migrate
```

7. Создать администратора:

```bash
python manage.py createsuperuser
```

8. Запустить сервер:

```bash
python manage.py runserver
```

## Переменные окружения

Секретные данные не хранятся непосредственно в коде проекта.

Для них используется `.env`, например:

```text
SECRET_KEY=your_secret_key
DB_NAME=your_database
DB_USER=your_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Файл `.env` добавлен в `.gitignore`.

## Роли пользователей

### Administrator

Администратор имеет полный доступ к данным и основным функциям системы.

### Manager

Менеджер работает с клиентами и заказами в рамках предоставленных ему прав доступа.

## Проверка проекта

Для проверки Django используется:

```bash
python manage.py check
```

Для генерации OpenAPI schema:

```bash
python manage.py spectacular --file schema.yml
```

## Что я практиковал в проекте

1. Создание REST API на Django REST Framework
2. Работа с Django ORM
3. Проектирование моделей и связей между ними
4. Работа с PostgreSQL
5. JWT-аутентификация
6. Permissions и ограничение доступа
7. Фильтрация и поиск данных
8. Работа с транзакциями
9. Создание API-документации
10. Работа с Git и GitHub

## Цель проекта

Этот проект я сделал для практики backend-разработки и закрепления работы с Django, REST API и PostgreSQL.

В дальнейшем проект можно расширять новыми функциями, например добавлением уведомлений, более подробной аналитики и дополнительных ролей пользователей.

## Статус

**Completed ✅**

Проект готов для демонстрации в портфолио.
