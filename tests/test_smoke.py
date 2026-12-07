"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import auditfile


def test_version_is_set() -> None:
    assert auditfile.__version__
