# Docker Microservice WebApp

Микросервисная связка из трёх изолированных контейнеров под управлением Docker Compose:
* **Nginx** (`nginx:alpine`) — Reverse Proxy на порту `8080`
* **Backend** (`python:3.12-slim` + Gunicorn + Flask) — веб-приложение
* **Database** (PostgreSQL) — база данных с healthcheck-проверкой готовности

## Быстрый запуск
1. Скопируйте `.env.example` в `.env` и задайте пароль БД.
2. Запустите контейнеры: `docker compose up -d --build`
