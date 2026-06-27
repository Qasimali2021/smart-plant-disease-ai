import sqlite3
from datetime import datetime
import os

DB_PATH = os.path.join("database", "plant_disease.db")


def init_db():
    """Create database and tables if not exist"""
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # ✅ Detections table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name TEXT,
            disease_type TEXT,
            severity TEXT,
            confidence REAL,
            timestamp TEXT
        )
    """)

    # ✅ Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


# ==============================
# Detection Functions
# ==============================

def save_detection(disease_name, disease_type, severity, confidence):
    """Save detection result into database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections (disease_name, disease_type, severity, confidence, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        disease_name,
        disease_type,
        severity,
        confidence,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_all_detections():
    """Fetch all detection records"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM detections ORDER BY timestamp DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows


def delete_all_detections():
    """Delete all detection records"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM detections")

    conn.commit()
    conn.close()


# ==============================
# User Authentication Functions
# ==============================

def create_user(username, password):
    """Create new user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
    except sqlite3.IntegrityError:
        pass

    conn.close()


def authenticate_user(username, password):
    """Authenticate user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    return user