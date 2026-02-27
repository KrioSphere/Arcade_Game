import sqlite3
import os

DB_FILE = "highscores.db"

def init_db():
    """Инициализация базы данных и создание таблицы, если её нет."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def save_score(score):
    """Сохранение нового результата в базу."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO scores (score) VALUES (?)', (score,))
    conn.commit()
    conn.close()

def get_high_score():
    """Получение максимального рекорда из базы."""
    if not os.path.exists(DB_FILE):
        return 0
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT MAX(score) FROM scores')
    result = cursor.fetchone()
    conn.close()
    return result[0] if result[0] is not None else 0