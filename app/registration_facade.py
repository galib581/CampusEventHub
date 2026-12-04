from app.notification_strategy import NotificationStrategy


class EventRegistrationFacade:
    """Structural Facade simplifying capacity checks, DB persistence, and alerts."""

    def __init__(self, db, notifier: NotificationStrategy):
        self.db = db
        self.notifier = notifier

    def set_notifier(self, strategy: NotificationStrategy):
        self.notifier = strategy

    def register_student(self, user_id: int, event_id: int, recipient: str) -> dict:
        cur = self.db.conn.cursor()

        # 1. Verify event exists and check capacity
        cur.execute("SELECT capacity, title FROM events WHERE id = ?", (event_id,))
        event_row = cur.fetchone()
        if not event_row:
            raise ValueError("Event not found")

        capacity, title = event_row
        cur.execute(
            "SELECT COUNT(*) FROM registrations WHERE event_id = ? AND status = 'CONFIRMED'",
            (event_id,),
        )
        booked_count = cur.fetchone()[0]
        if booked_count >= capacity:
            raise ValueError("Event capacity is full")

        # 2. Prevent duplicate booking
        cur.execute(
            "SELECT id FROM registrations WHERE user_id = ? AND event_id = ? AND status = 'CONFIRMED'",
            (user_id, event_id),
        )
        if cur.fetchone():
            raise ValueError("Student already registered for this event")

        # 3. Persist registration & issue ticket
        ticket_code = f"TKT-{event_id}-{user_id}"
        cur.execute(
            "INSERT INTO registrations (user_id, event_id, ticket_code, status) VALUES (?, ?, ?, 'CONFIRMED')",
            (user_id, event_id, ticket_code),
        )
        self.db.conn.commit()

        # 4. Dispatch confirmation notification
        self.notifier.send(recipient, f"Registration confirmed for '{title}'. Ticket: {ticket_code}")
        return {
            "registration_id": cur.lastrowid,
            "ticket_code": ticket_code,
            "status": "CONFIRMED",
        }

    def cancel_registration(self, registration_id: int, recipient: str) -> dict:
        cur = self.db.conn.cursor()
        cur.execute("SELECT id FROM registrations WHERE id = ?", (registration_id,))
        if not cur.fetchone():
            raise ValueError("Registration not found")

        cur.execute("UPDATE registrations SET status = 'CANCELLED' WHERE id = ?", (registration_id,))
        self.db.conn.commit()
        self.notifier.send(recipient, f"Registration #{registration_id} has been cancelled.")
        return {"registration_id": registration_id, "status": "CANCELLED"}
# Verified duplicate booking and capacity guards after PR review
<<<<<<< HEAD
# Notification strategy hook attached
=======
# Main branch registration audit note
>>>>>>> main
