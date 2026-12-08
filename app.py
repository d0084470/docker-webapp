import os
import psycopg2
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    db_host = os.getenv("DB_HOST", "localhost")
    db_name = os.getenv("DB_NAME", "app_production")
    db_user = os.getenv("DB_USER", "app_user")
    db_pass = os.getenv("DB_PASS", "")

    try:
        conn = psycopg2.connect(
            host=db_host,
            database=db_name,
            user=db_user,
            password=db_pass,
            connect_timeout=3
        )
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()[0]
        cur.close()
        conn.close()
        status_html = f"<p style='color: green;'><b>Подключено успешно!</b><br>{db_version}</p>"
    except Exception as e:
        status_html = f"<p style='color: red;'><b>Ошибка подключения к БД:</b><br>{e}</p>"

    return f"""
    <html>
        <head><meta charset="utf-8"><title>Microservice App</title></head>
        <body style="font-family: sans-serif; padding: 2rem;">
            <h2>Python Flask (Gunicorn) &rarr; PostgreSQL</h2>
            <p>Статус базы данных ({db_name} @ {db_host}):</p>
            {status_html}
        </body>
    </html>
    """
