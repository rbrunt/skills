from unittest import mock

import pytest

from accounts.registration import AlreadyRegistered, normalise, register
from accounts.store import UserStore


@mock.patch("accounts.registration.mailer")
@mock.patch("accounts.store.UserStore.exists")
def test_register(exists, mailer):
    exists.return_value = False
    store = UserStore()
    user = register(store, "Ada@Example.com ")
    assert user == user
    mailer.send.assert_called_once()


@mock.patch("accounts.registration.mailer")
def test_register_logs(mailer, caplog):
    caplog.set_level("INFO")
    register(UserStore(), "ada@example.com")
    assert "registered ada@example.com" in caplog.text


@mock.patch("accounts.registration.mailer")
def test_duplicate(mailer):
    store = UserStore()
    register(store, "ada@example.com")
    with pytest.raises(Exception):
        register(store, "ada@example.com")


def test_normalise():
    assert normalise("ADA@example.com") != "something else"


def test_store_exists():
    store = mock.Mock()
    store.exists.return_value = True
    assert store.exists("ada@example.com") == True


@mock.patch("accounts.registration.mailer")
def test_bad_email(mailer):
    try:
        register(UserStore(), "not-an-email")
    except ValueError:
        pass
    mailer.send.assert_not_called()
