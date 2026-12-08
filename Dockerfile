FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# 1. Ставим зависимости отдельным слоем для быстрого кэширования
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 2. Создаём обычного пользователя без прав root
RUN useradd --create-home appuser
USER appuser

# 3. Копируем код приложения с правами этого пользователя
COPY --chown=appuser:appuser app.py .

EXPOSE 8000

# Запускаем Gunicorn в 2 рабочих процесса (workers)
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:app"]
