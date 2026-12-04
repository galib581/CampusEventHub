import pytest
from app.database import DatabaseManager
from app.auth_module import register_user, login_user


@pytest.fixture
def mem_db():
    DatabaseManager.reset_instance()
    db = DatabaseManager(":memory:")
    yield db
    DatabaseManager.reset_instance()


def test_register_student_success(mem_db):
    user = register_user(mem_db, "Galib", "galib@ruet.ac.bd", "secret123", "Student")
    assert user["role"] == "Student"
    assert user["email"] == "galib@ruet.ac.bd"


def test_register_organizer_success(mem_db):
    user = register_user(mem_db, "Admin", "admin@ruet.ac.bd", "admin123", "Organizer")
    assert user["role"] == "Organizer"


def test_register_invalid_role_raises_error(mem_db):
    with pytest.raises(ValueError, match="Role must be"):
        register_user(mem_db, "Test", "t@ruet.ac.bd", "1234", "Guest")


def test_register_duplicate_email_raises_error(mem_db):
    register_user(mem_db, "Galib", "galib@ruet.ac.bd", "1234", "Student")
    with pytest.raises(ValueError, match="Email already registered"):
        register_user(mem_db, "Galib 2", "galib@ruet.ac.bd", "5678", "Student")


def test_login_success(mem_db):
    register_user(mem_db, "Galib", "galib@ruet.ac.bd", "pass123", "Student")
    logged_in = login_user(mem_db, "galib@ruet.ac.bd", "pass123")
    assert logged_in["name"] == "Galib"


def test_login_wrong_password_raises_error(mem_db):
    register_user(mem_db, "Galib", "galib@ruet.ac.bd", "pass123", "Student")
    with pytest.raises(ValueError, match="Invalid email or password"):
        login_user(mem_db, "galib@ruet.ac.bd", "wrongpass")