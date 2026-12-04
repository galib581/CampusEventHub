import pytest
from unittest.mock import MagicMock
from app.registration_facade import EventRegistrationFacade


def test_register_student_success_with_mocks():
    mock_db = MagicMock()
    cursor = mock_db.conn.cursor.return_value
    cursor.fetchone.side_effect = [(50, "Robotics Fest"), (10,), None]
    cursor.lastrowid = 101

    mock_notifier = MagicMock()
    facade = EventRegistrationFacade(mock_db, mock_notifier)

    res = facade.register_student(user_id=1, event_id=2, recipient="galib@ruet.ac.bd")
    assert res["status"] == "CONFIRMED"
    assert res["ticket_code"] == "TKT-2-1"
    mock_notifier.send.assert_called_once()


def test_register_event_not_found_raises_error():
    mock_db = MagicMock()
    mock_db.conn.cursor.return_value.fetchone.return_value = None
    facade = EventRegistrationFacade(mock_db, MagicMock())

    with pytest.raises(ValueError, match="Event not found"):
        facade.register_student(1, 99, "galib@ruet.ac.bd")


def test_register_when_event_full_raises_error():
    mock_db = MagicMock()
    mock_db.conn.cursor.return_value.fetchone.side_effect = [(20, "Tech Talk"), (20,)]
    facade = EventRegistrationFacade(mock_db, MagicMock())

    with pytest.raises(ValueError, match="Event capacity is full"):
        facade.register_student(1, 2, "galib@ruet.ac.bd")


def test_register_duplicate_student_raises_error():
    mock_db = MagicMock()
    mock_db.conn.cursor.return_value.fetchone.side_effect = [(50, "Tech Talk"), (5,), (12,)]
    facade = EventRegistrationFacade(mock_db, MagicMock())

    with pytest.raises(ValueError, match="already registered"):
        facade.register_student(1, 2, "galib@ruet.ac.bd")


def test_cancel_registration_success_with_mock():
    mock_db = MagicMock()
    mock_db.conn.cursor.return_value.fetchone.return_value = (101,)
    mock_notifier = MagicMock()
    facade = EventRegistrationFacade(mock_db, mock_notifier)

    res = facade.cancel_registration(101, "galib@ruet.ac.bd")
    assert res["status"] == "CANCELLED"
    mock_notifier.send.assert_called_once()


def test_cancel_missing_registration_raises_error():
    mock_db = MagicMock()
    mock_db.conn.cursor.return_value.fetchone.return_value = None
    facade = EventRegistrationFacade(mock_db, MagicMock())

    with pytest.raises(ValueError, match="Registration not found"):
        facade.cancel_registration(999, "galib@ruet.ac.bd")


def test_set_notifier_switches_strategy():
    mock_db = MagicMock()
    first_notifier = MagicMock()
    second_notifier = MagicMock()
    facade = EventRegistrationFacade(mock_db, first_notifier)
    facade.set_notifier(second_notifier)
    assert facade.notifier is second_notifier