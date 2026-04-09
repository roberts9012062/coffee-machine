# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Coffee Machine e-commerce platform — a full-stack online store for coffee machines. Chinese-language UI (all user-facing text is in Chinese).

## Tech Stack

- **Backend**: Flask + Flask-RESTful + SQLAlchemy + Flask-JWT-Extended + PostgreSQL
- **Frontend**: Vue 3 (Composition API) + Vite + Tailwind CSS + Axios
- **Rich text editor**: wangEditor (`@wangeditor/editor`)
- **Deployment**: Docker Compose (multi-stage build: frontend built into `static/`, served by Flask)
- **Testing**: Backend — pytest + SQLite in-memory; Frontend — Vitest + @vue/test-utils

## Development Commands

### Backend

```bash
cd backend
pip install -r requirements.txt
# First-time: copy config/db_config_example.py → config/db_config.py and fill in DB credentials
python config/init_db.py    # initialize schema
python run.py               # start on port 5000 (configurable via PORT env var)
```

**Run backend tests:**
```bash
cd backend
pytest tests/                    # all tests
pytest tests/test_user_controller.py  # single test file
```

### Frontend

```bash
cd frontend
npm install
npm run dev          # dev server on port 3003
npm run build        # production build → dist/
npm run test         # vitest
```

### Docker

```bash
docker-compose up -d   # starts PostgreSQL (port 5432) + app (port 3003)
```

## Architecture

### Backend (`backend/`)

Flask application factory pattern in `app/__init__.py` — creates app, initializes SQLAlchemy/JWT/Migrate/CORS, registers all blueprints.

**Blueprints and API prefix mapping:**

| Blueprint | Prefix | Controller File |
|-----------|--------|----------------|
| user | `/api/users` | `controllers/user_controller.py` |
| product | `/api/products` | `controllers/product_controller.py` |
| order | `/api/orders` | `controllers/order_controller.py` |
| category | `/api/categories` | `controllers/category_controller.py` |
| review | `/api/reviews` | `controllers/review_controller.py` |
| cart | `/api/cart` | `controllers/cart_controller.py` |
| favorite | `/api/favorites` | `controllers/favorite_controller.py` |
| menu | `/api/menus` | `controllers/menu_controller.py` |
| ad | `/api/ads` | `controllers/ad_controller.py` |
| featured | `/api/featured` | `controllers/featured_controller.py` |
| section | `/api/sections` | `controllers/section_controller.py` |
| system | `/api/system` | `controllers/system_controller.py` |
| quick_link | `/api/quick-links` | `controllers/quick_link_controller.py` |
| page | `/api/pages` | `controllers/page_controller.py` |
| theme | `/api/themes` | `controllers/theme_controller.py` |
| upload | `/uploads` | `controllers/upload_controller.py` |

Models are in `backend/models/` — one file per domain entity. Auth uses JWT tokens (`flask_jwt_extended`), stored in `localStorage` on the frontend.

### Frontend (`frontend/`)

Single-page app with Vue Router. Entry: `src/main.js` → `App.vue`.

- **Router** (`src/router/index.js`): route guards check `requiresAuth` and `requiresAdmin` meta fields against localStorage token/user.
- **API layer** (`src/services/api.js`): single Axios instance with baseURL `/api`, JWT Bearer token injection via request interceptor. All API methods exported from `apiService` object.
- **Vite proxy**: dev server proxies `/api` and `/uploads` to `http://localhost:5000`.
- **Admin**: single `AdminDashboard.vue` with module sub-components in `views/admin/modules/`.
- **Composables**: `useTheme.js`, `useConfirm.js`, `useMessage.js` in `src/composables/`.
- **State**: lightweight stores in `src/store/` (no Vuex/Pinia — plain reactive objects).

### Production Deployment

Docker builds frontend (`npm run build`) → copies `dist/` to Flask's `static/` directory. Flask serves the SPA with catch-all route fallback to `index.html`. Single container serves both API and frontend on port 3003.

## Key Configuration

- **DB connection**: `backend/config/db_config.py` (gitignored) or `DATABASE_URL` env var
- **Flask secrets**: `SECRET_KEY`, `JWT_SECRET_KEY` env vars (defaults in code for dev)
- **CORS origins**: hardcoded in `app/__init__.py` to `localhost:3000`, `3001`, `3003`
- **Tests use SQLite in-memory** via conftest fixture that overrides `SQLALCHEMY_DATABASE_URI`

## Conventions

- Backend controllers use Flask `Blueprint` with route decorators and `@jwt_required()` for protected endpoints.
- Models use SQLAlchemy declarative base, imported from `app` package (`from app import db`).
- Frontend API calls go through the centralized `apiService` in `services/api.js` — do not create separate Axios instances.
- Auth tokens stored in `localStorage` as `access_token`; user info as JSON string under `user` key.
- All user-facing strings are in Chinese.
