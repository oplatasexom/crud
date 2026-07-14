# CRUD Project

Веб-приложение для управления записями с авторизацией через **Яндекс ID (OAuth 2.0)**.

- **Backend** — FastAPI (async) + SQLAlchemy 2.0 + PostgreSQL, сессия на JWT в httpOnly-cookie.
- **Frontend** — Vue 3 (Composition API) + Vue Router + Vite (SPA).

Пользователь входит через Яндекс, после чего получает панель управления с таблицей записей и полным набором CRUD-операций (создать / просмотреть / изменить / удалить).

---

## Технологический стек

| Слой      | Технологии                                                        |
|-----------|-------------------------------------------------------------------|
| Frontend  | Vue 3, Vue Router 4, Vite 6                                        |
| Backend   | FastAPI, Uvicorn, SQLAlchemy 2 (async), asyncpg, python-jose, httpx |
| БД        | PostgreSQL 16                                                     |
| Инфра     | Docker, docker-compose                                            |

---

## Структура проекта

```
crud/
├── backend/                  # Backend (FastAPI)
│   ├── main.py               # Точка входа: роутеры, CORS, отдача SPA
│   ├── config.py             # Настройки из окружения (pydantic-settings)
│   ├── api/save_crud/        # HTTP-эндпоинты CRUD (create/read/update/delete)
│   ├── db/
│   │   ├── main_file_db.py    # Async-движок, сессии, создание таблиц
│   │   ├── model/            # ORM-модели
│   │   └── repozitories/     # Слой доступа к данным
│   ├── schema/               # Pydantic-схемы запросов/ответов
│   └── oauth/                # Яндекс OAuth + JWT
├── frontend/                 # Frontend (Vue + Vite)
│   ├── src/
│   │   ├── views/            # Страницы (Landing, Login, Dashboard)
│   │   ├── components/       # Модалки, тосты
│   │   ├── composables/      # useAuth, useToast
│   │   ├── api/client.js     # Обёртка над fetch
│   │   └── router/           # Vue Router + гвард авторизации
│   └── vite.config.js        # Dev-прокси на backend, сборка в dist/
├── migration/                # Alembic-миграции
├── Dockerfile                # Multi-stage: сборка фронта + backend
├── docker-compose.yml        # web + PostgreSQL
├── requirements.txt          # Python-зависимости
└── .env.example              # Пример конфигурации
```

---

## Предварительные требования

- **Docker** и **docker-compose** — для запуска в один шаг, либо
- **Python 3.12+** и **Node.js 20+** — для локальной разработки.
- **Приложение в Яндекс OAuth** — см. ниже.

### Регистрация приложения в Яндекс

1. Откройте <https://oauth.yandex.ru/client/new>.
2. Платформа: **Веб-сервисы**.
3. **Redirect URI** укажите так же, как `REDIRECT_URI` в `.env`:
   - для локальной разработки через Vite: `http://localhost:5173/auth/callback`
   - для запуска только backend / Docker: `http://localhost:8000/auth/callback`
4. Права доступа: «Доступ к адресу электронной почты» и «Доступ к логину, имени и фамилии».
5. Скопируйте **ClientID** и **Client secret** в `.env`.

---

## Конфигурация

Скопируйте пример и заполните значения:

```bash
cp .env.example .env
```

Ключевые переменные (полный список и комментарии — в [.env.example](.env.example)):

| Переменная             | Назначение                                              |
|------------------------|---------------------------------------------------------|
| `DATA_BASE`            | Строка подключения к PostgreSQL (драйвер `asyncpg`)     |
| `SECRET_KEY`           | Секрет для подписи JWT (`openssl rand -hex 32`)         |
| `YANDEX_CLIENT_ID`     | ClientID приложения Яндекс                              |
| `YANDEX_CLIENT_SECRET` | Client secret приложения Яндекс                         |
| `REDIRECT_URI`         | Redirect URI, совпадающий с настройками приложения      |

---

## Запуск через Docker (рекомендуется)

```bash
cp .env.example .env      # заполните YANDEX_* и SECRET_KEY
docker-compose up --build
```

- Приложение: <http://localhost:8000>
- Swagger UI: <http://localhost:8000/docs>

`DATA_BASE` внутри Docker автоматически указывает на контейнер `db`, поднимать
PostgreSQL вручную не нужно. Фронтенд собирается на этапе сборки образа и
отдаётся самим FastAPI. Для этого варианта используйте `REDIRECT_URI` с портом
`8000`.

---

## Локальная разработка

Backend и фронтенд запускаются отдельно; Vite проксирует `/api` и `/auth` на backend.

### 1. Backend

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# нужен доступный PostgreSQL; можно поднять только БД из compose:
docker-compose up -d db

uvicorn backend.main:app --reload  # http://localhost:8000
```

Таблицы создаются автоматически при старте (`create_tables` в lifespan).

### 2. Frontend

```bash
cd frontend
npm install
npm run dev                       # http://localhost:5173
```

Откройте <http://localhost:5173>. Для этого режима `REDIRECT_URI` должен быть
`http://localhost:5173/auth/callback` (запросы `/auth/*` проксируются на backend,
поэтому cookie сессии остаётся на одном origin).

### Production-сборка фронтенда

```bash
cd frontend
npm run build                     # результат в frontend/dist
```

Если каталог `frontend/dist` существует, FastAPI сам отдаёт собранный SPA
(с history-fallback на `index.html`) — отдельный веб-сервер не нужен.

---

## API

Все эндпоинты `/api/records` защищены: требуется валидная cookie `jwt_token`
(выдаётся после входа через Яндекс). Без неё возвращается `401`.

| Метод  | Путь                  | Описание                          |
|--------|-----------------------|-----------------------------------|
| GET    | `/api/records`        | Список записей                    |
| POST   | `/api/records`        | Создать запись                    |
| PUT    | `/api/records/{id}`   | Обновить запись                   |
| DELETE | `/api/records/{id}`   | Удалить запись                    |

Авторизация:

| Метод | Путь              | Описание                                    |
|-------|-------------------|---------------------------------------------|
| GET   | `/auth/login`     | Редирект на страницу входа Яндекса          |
| GET   | `/auth/callback`  | Callback: обмен кода на токен, выдача cookie |
| GET   | `/auth/session`   | Текущая сессия (для SPA)                     |
| POST  | `/auth/logout`    | Выход, удаление cookie                       |

Тело запроса для создания/обновления записи:

```json
{
  "title": "Название",
  "description": "Описание",
  "active": true
}
```

Интерактивная документация: <http://localhost:8000/docs>.

---

## Миграции (Alembic)

Схема создаётся автоматически при старте приложения, поэтому для локального
запуска миграции не обязательны. Если нужно управлять схемой через Alembic:

```bash
alembic revision --autogenerate -m "message"
alembic upgrade head
```

Строка подключения берётся из `DATA_BASE` (см. `migration/env.py`).
