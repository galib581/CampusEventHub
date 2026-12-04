from app.database import DatabaseManager

def test_singleton():
    DatabaseManager.reset_instance()
    assert DatabaseManager(":memory:") is DatabaseManager(":memory:")
    DatabaseManager.reset_instance()
