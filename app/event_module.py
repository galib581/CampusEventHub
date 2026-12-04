def create_event(db, title: str, venue: str, event_date: str, capacity: int) -> dict:
    if capacity <= 0:
        raise ValueError("Capacity must be greater than zero")

    cur = db.conn.cursor()
    cur.execute(
        "INSERT INTO events (title, venue, event_date, capacity) VALUES (?, ?, ?, ?)",
        (title, venue, event_date, capacity),
    )
    db.conn.commit()
    return {
        "id": cur.lastrowid,
        "title": title,
        "venue": venue,
        "event_date": event_date,
        "capacity": capacity,
    }


def list_events(db) -> list:
    cur = db.conn.cursor()
    cur.execute("SELECT id, title, venue, event_date, capacity FROM events")
    rows = cur.fetchall()
    return [
        {"id": r[0], "title": r[1], "venue": r[2], "event_date": r[3], "capacity": r[4]}
        for r in rows
    ]


def update_event(db, event_id: int, title: str, venue: str, event_date: str, capacity: int) -> dict:
    if capacity <= 0:
        raise ValueError("Capacity must be greater than zero")

    cur = db.conn.cursor()
    cur.execute("SELECT id FROM events WHERE id = ?", (event_id,))
    if not cur.fetchone():
        raise ValueError("Event not found")

    cur.execute(
        "UPDATE events SET title = ?, venue = ?, event_date = ?, capacity = ? WHERE id = ?",
        (title, venue, event_date, capacity, event_id),
    )
    db.conn.commit()
    return {
        "id": event_id,
        "title": title,
        "venue": venue,
        "event_date": event_date,
        "capacity": capacity,
    }


def delete_event(db, event_id: int) -> bool:
    cur = db.conn.cursor()
    cur.execute("DELETE FROM events WHERE id = ?", (event_id,))
    db.conn.commit()
    if cur.rowcount == 0:
        raise ValueError("Event not found")
    return True