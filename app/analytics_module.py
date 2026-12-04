def get_event_analytics(db, event_id: int) -> dict:
    cur = db.conn.cursor()
    cur.execute("SELECT title, capacity FROM events WHERE id = ?", (event_id,))
    row = cur.fetchone()
    if not row:
        raise ValueError("Event not found")

    title, capacity = row
    cur.execute(
        "SELECT COUNT(*) FROM registrations WHERE event_id = ? AND status = 'CONFIRMED'",
        (event_id,),
    )
    registered = cur.fetchone()[0]
    remaining = max(0, capacity - registered)
    utilization = round((registered / capacity) * 100, 2) if capacity > 0 else 0.0

    return {
        "event_id": event_id,
        "title": title,
        "capacity": capacity,
        "registered": registered,
        "remaining_seats": remaining,
        "utilization_percent": utilization,
    }


def get_all_analytics(db) -> list:
    cur = db.conn.cursor()
    cur.execute("SELECT id FROM events")
    event_ids = [r[0] for r in cur.fetchall()]
    return [get_event_analytics(db, eid) for eid in event_ids]