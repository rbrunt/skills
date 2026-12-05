# Fixture for testsmells: every line marked `expect: CODE` must be flagged
# with that code, and nothing else in this file may be.
import logging
from unittest import TestCase, mock

import pytest


def test_runs_but_checks_nothing():  # expect: T001
    total = sum([1, 2])
    print(total)


def test_compares_with_itself():
    total = sum([1, 2])
    assert total == total  # expect: T002


def test_echoes_mock():
    client = mock.Mock()
    client.fetch.return_value = {"id": 1}
    assert client.fetch("x") == {"id": 1}  # expect: T002


def test_constant():
    assert True  # expect: T003


def test_two_constants():
    assert 1 == 1  # expect: T003


def test_paranoid_absence():
    result = "hello world"
    assert "boogieman" not in result  # expect: T004


def test_paranoid_inequality():
    assert sum([1, 2]) != 5  # expect: T004


def test_never_called():
    mailer = mock.Mock()
    mailer.send.assert_not_called()  # expect: T004


def test_asserts_log(caplog):
    logging.getLogger("x").warning("done")
    assert "done" in caplog.text  # expect: T005


def test_asserts_call_sequence():
    repo = mock.Mock()
    repo.save(1)
    repo.save.assert_has_calls([mock.call(1)])  # expect: T005


@mock.patch("shop.pricing.lookup")  # expect: T006
def test_patches_own_module(lookup):
    lookup.return_value = 3
    assert lookup() + 1 == 4


def test_monkeypatches_own_module(monkeypatch):
    monkeypatch.setattr("shop.cart.TAX", 0)  # expect: T006
    assert 0 == 0  # expect: T003


def test_ignored_on_purpose():
    log_line = "user logged in"
    assert "password" not in log_line  # testsmells: ignore[T004] secret must not leak


class TestUnittestStyle(TestCase):
    def test_self_equal(self):
        value = 3
        self.assertEqual(value, value)  # expect: T002

    def test_logs(self):
        with self.assertLogs("x"):  # expect: T005
            logging.getLogger("x").warning("done")

    def test_nothing(self):  # expect: T001
        pass


def test_raises_counts_as_assertion():
    with pytest.raises(ZeroDivisionError):
        1 / 0
