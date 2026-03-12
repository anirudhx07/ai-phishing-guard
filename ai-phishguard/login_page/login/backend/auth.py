import bcrypt
from backend.db import get_db


def create_user(email, password):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    db = get_db()
    db.execute(
        "INSERT INTO users (email, password) VALUES (?, ?)",
        (email, hashed)
    )
    db.commit()

def get_user(email):
    db = get_db()
    return db.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    ).fetchone()

def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed)
