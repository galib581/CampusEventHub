import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def register_user(db, name: str, email: str, password: str, role: str = "Student") -> dict:
    if role not in ("Student", "Organizer"):
        raise ValueError("Role must be either Student or Organizer")

    cur = db.conn.cursor()
    cur.execute("SELECT id FROM users WHERE email = ?", (email,))
    if cur.fetchone():
        raise ValueError("Email already registered")

    pw_hash = hash_password(password)
    cur.execute(
        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (name, email, pw_hash, role),
    )
    db.conn.commit()
    return {"id": cur.lastrowid, "name": name, "email": email, "role": role}


def login_user(db, email: str, password: str) -> dict:
    cur = db.conn.cursor()
    cur.execute("SELECT id, name, email, password_hash, role FROM users WHERE email = ?", (email,))
    row = cur.fetchone()
    if not row or row[3] != hash_password(password):
        raise ValueError("Invalid email or password")
    return {"id": row[0], "name": row[1], "email": row[2], "role": row[4]}