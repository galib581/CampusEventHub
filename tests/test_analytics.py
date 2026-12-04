import pytest
from app.database import DatabaseManager
from app.event_module import create_event
from app.notification_strategy import EmailNotification
from app.registration_facade import EventRegistrationFacade
from app.analytics_module import get_event_analytics, get_all_analytics


@pytest.fixture
def mem_db():
    DatabaseManager.reset_instance()
    db = DatabaseManager(":memory:")
    yield db
    DatabaseManager.reset_instance()


def test_analytics_zero_registrations(mem_db):
    ev = create_event(mem_db, "Seminar", "Auditorium", "2026-12-20", 100)
    stats = get_event_analytics(mem_db, ev["id"])
    assert stats["registered"] == 0
    assert stats["remaining_seats"] == 100
    assert stats["utilization_percent"] == 0.0


def test_analytics_partial_occupancy(mem_db):
    ev = create_event(mem_db, "Workshop", "Lab 2", "2026-12-21", 40)
    facade = EventRegistrationFacade(mem_db, EmailNotification())
    facade.register_student(1, ev["id"], "a@ruet.ac.bd")
    facade.register_student(2, ev["id"], "b@ruet.ac.bd")

    stats = get_event_analytics(mem_db, ev["id"])
    assert stats["registered"] == 2
    assert stats["remaining_seats"] == 38
    assert stats["utilization_percent"] == 5.0


def test_analytics_missing_event_raises_error(mem_db):
    with pytest.raises(ValueError, match="Event not found"):
        get_event_analytics(mem_db, 404)


def test_get_all_analytics_returns_summary_list(mem_db):
    create_event(mem_db, "Event 1", "Hall 1", "2026-12-22", 50)
    create_event(mem_db, "Event 2", "Hall 2", "2026-12-23", 60)
    summary = get_all_analytics(mem_db)
    assert len(summary) == 2