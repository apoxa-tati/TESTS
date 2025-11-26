# file: test_greeter.py
from datetime import datetime


def test_greeting_morning(monkeypatch):
    class FakeDT:
        @staticmethod
        def now():
            return datetime(2025, 1, 1, 8, 0, 0)

    import greeter

    monkeypatch.setattr(greeter, "datetime", FakeDT)  # подменяем datetime.now
    assert greeter.greeting() == "Доброе утро"
