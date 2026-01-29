# Database helpers
import sqlite3
import os
import time
from flask import g

DB_PATH = r"C:\temp\travis.db"


def ensure_db_path():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)


def get_db():
    if 'db' not in g:
        ensure_db_path()
        g.db = sqlite3.connect(
            DB_PATH,
            timeout=60.0,
            isolation_level=None,
            check_same_thread=False
        )
        g.db.execute('PRAGMA journal_mode=WAL')
        g.db.execute('PRAGMA synchronous=NORMAL')
        g.db.execute('PRAGMA busy_timeout=10000')
    return g.db


def close_db(error=None):
    db = g.pop('db', None)
    if db is not None:
        try:
            db.close()
        except Exception:
            pass


def init_db():
    ensure_db_path()
    conn = sqlite3.connect(DB_PATH, timeout=60.0, isolation_level=None, check_same_thread=False)
    conn.execute('PRAGMA journal_mode=WAL')
    conn.execute('PRAGMA synchronous=NORMAL')
    conn.execute('PRAGMA busy_timeout=10000')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS survey_responses (
            ID TEXT PRIMARY KEY,
            Base_MBTI TEXT,
            Actual_Label TEXT,
            TraVTI_Label TEXT,
            TraVTI_Vector TEXT,
            Score_EI REAL,
            Score_SN REAL,
            Score_TF REAL,
            Score_JP REAL,
            Stamina REAL,
            Alcohol REAL,
            Q1 TEXT, Q2 TEXT, Q3 TEXT, Q4 TEXT, Q5 TEXT,
            Q6 TEXT, Q7 TEXT, Q8 TEXT, Q9 TEXT, Q10 TEXT,
            Q11 TEXT, Q12 TEXT, Q13 TEXT, Q14 TEXT, Q15 TEXT,
            Q16 TEXT, Q17 TEXT, Q18 TEXT, Q19 TEXT, Q20 TEXT,
            Q1_Val REAL, Q2_Val REAL, Q3_Val REAL, Q4_Val REAL, Q5_Val REAL,
            Q6_Val REAL, Q7_Val REAL, Q8_Val REAL, Q9_Val REAL, Q10_Val REAL,
            Q11_Val REAL, Q12_Val REAL, Q13_Val REAL, Q14_Val REAL, Q15_Val REAL,
            Q16_Val REAL, Q17_Val REAL, Q18_Val REAL, Q19_Val REAL, Q20_Val TEXT
        )
    ''')
    conn.close()


def generate_next_id():
    db = get_db()
    cursor = db.cursor()
    cursor.execute('SELECT MAX(ID) FROM survey_responses')
    row = cursor.fetchone()
    result = row[0] if row else None
    if result is None:
        next_num = 1000
    else:
        try:
            current_num = int(result.split('-')[-1])
            next_num = current_num + 1
        except Exception:
            next_num = 1000
    return f"TRV-NEW-{next_num}"

def init_app(app):
    app.teardown_appcontext(close_db)
