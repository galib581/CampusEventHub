import pytest
from app.database import DatabaseManager
from app.event_module import create_event, list_events, update_event, delete_event


@pytest.fixture
def mem_db():
    DatabaseManager.reset_instance()
    db = DatabaseManager(":memory:")
    yield db
    DatabaseManager.reset_instance()


def test_create_event_success(mem_db):
    ev = create_event(mem_db, "AI Workshop", "CSE Auditorium", "2026-12-10", 100)
    assert ev["title"] == "AI Workshop"
    assert ev["capacity"] == 100


def test_create_event_invalid_capacity_raises_error(mem_db):
    with pytest.raises(ValueError, match="Capacity must be greater than zero"):
        create_event(mem_db, "Bad Event", "Room 101", "2026-12-10", 0)


def test_list_events_returns_created_events(mem_db):
    create_event(mem_db, "Hackathon", "Central Hall", "2026-12-15", 200)
    events = list_events(mem_db)
    assert len(events) == 1


def test_update_event_success(mem_db):
    ev = create_event(mem_db, "Old Title", "Hall A", "2026-12-15", 50)
    updated = update_event(mem_db, ev["id"], "New Title", "Hall B", "2026-12-16", 80)
    assert updated["title"] == "New Title"
    assert updated["capacity"] == 80


def test_delete_event_success(mem_db):
    ev = create_event(mem_db, "Temp Event", "Hall A", "2026-12-15", 50)
    assert delete_event(mem_db, ev["id"]) is True
    assert list_events(mem_db) == []


def test_delete_missing_event_raises_error(mem_db):
    with pytest.raises(ValueError, match="Event not found"):
        delete_event(mem_db, 999)