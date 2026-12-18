
import pytest
from unittest.mock import Mock

from src.service import UserService, User, UserRepository


def test_register_success():
    """Успешная регистрация нового пользователя."""
    repo = Mock(spec=UserRepository)
    repo.find_by_email.return_value = None

    service = UserService(repo)

    result = service.register("test@mail.com", "Ivan")

    expected_user = User(
        email="test@mail.com",
        name="Ivan"
    )

    assert result == expected_user
    repo.find_by_email.assert_called_once_with("test@mail.com")
    repo.save.assert_called_once_with(expected_user)


def test_register_duplicate_email():
    """Ошибка при регистрации пользователя с занятым email."""
    repo = Mock(spec=UserRepository)

    existing_user = User(
        email="test@mail.com",
        name="Ivan"
    )
    repo.find_by_email.return_value = existing_user

    service = UserService(repo)

    with pytest.raises(ValueError, match="Email already registered"):
        service.register("test@mail.com", "Petr")

    repo.find_by_email.assert_called_once_with("test@mail.com")
    repo.save.assert_not_called()


def test_get_existing_user():
    """Успешное получение существующего пользователя."""
    repo = Mock(spec=UserRepository)

    existing_user = User(
        email="test@mail.com",
        name="Ivan"
    )
    repo.find_by_email.return_value = existing_user

    service = UserService(repo)

    result = service.get_user("test@mail.com")

    assert result == existing_user
    repo.find_by_email.assert_called_once_with("test@mail.com")


def test_get_nonexistent_user():
    """Ошибка при попытке получить несуществующего пользователя."""
    repo = Mock(spec=UserRepository)
    repo.find_by_email.return_value = None

    service = UserService(repo)

    with pytest.raises(LookupError, match="User not found"):
        service.get_user("unknown@mail.com")

    repo.find_by_email.assert_called_once_with("unknown@mail.com")
    repo.save.assert_not_called()
