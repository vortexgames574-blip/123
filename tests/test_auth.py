import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from services.auth_service import AuthService
from repository.user_repository import UserRepository

@pytest.fixture
def auth_service():
    repo = UserRepository()
    repo.delete_by_username("testuser")
    return AuthService(repo)

def test_register_success(auth_service):
    result = auth_service.register("testuser", "testpass")
    assert result is True

def test_login_success(auth_service):
    auth_service.register("testuser", "testpass")
    user = auth_service.login("testuser", "testpass")
    assert user is not None
    assert user.username == "testuser"

def test_login_wrong_password(auth_service):
    auth_service.register("testuser", "testpass")
    user = auth_service.login("testuser", "wrong")
    assert user is None