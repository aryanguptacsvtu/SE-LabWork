import pytest
from user_manager import UserManager

@pytest.fixture
def manager():
    """Provides a fresh instance of UserManager for each test."""
    return UserManager()

def test_register_user_success(manager):
    user = manager.register_user("johndoe", "john@example.com", "securepass123")
    assert user["username"] == "johndoe"
    assert user["status"] == "active"
    assert "johndoe" in manager.users

def test_register_duplicate_username(manager):
    manager.register_user("johndoe", "john@example.com", "securepass123")
    with pytest.raises(ValueError, match="Username already exists."):
        manager.register_user("johndoe", "other@example.com", "securepass123")

@pytest.mark.parametrize("invalid_email", [
                        "plainaddress",
                        "@missinguser.com",
                        "user@.com",
                        "user@domain",
                    ])
def test_invalid_email_formats(manager, invalid_email):
    with pytest.raises(ValueError, match="Invalid email format."):
        manager.register_user("alice", invalid_email, "securepass123")

def test_short_password(manager):
    with pytest.raises(ValueError, match="Password must be at least 8 characters long."):
        manager.register_user("bob", "bob@example.com", "short")