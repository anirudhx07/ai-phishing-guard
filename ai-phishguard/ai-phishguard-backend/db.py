import sqlite3
from datetime import datetime

DB_NAME = "ai_phishguard.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS scans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT,
        verdict TEXT,
        risk_score INTEGER,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_scan(text, verdict, risk_score):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO scans (text, verdict, risk_score, created_at)
    VALUES (?, ?, ?, ?)
    """, (text, verdict, risk_score, datetime.now().isoformat()))

    conn.commit()
    conn.close()

def get_stats():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM scans")
    total = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM scans WHERE verdict='PHISHING'")
    phishing = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM scans WHERE verdict='SAFE'")
    safe = cur.fetchone()[0]

    conn.close()

    return {
        "total_scans": total,
        "phishing_detected": phishing,
        "safe_messages": safe
    }
