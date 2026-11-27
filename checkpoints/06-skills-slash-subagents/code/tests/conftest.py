"""Shared test setup.

POST /score saves every scored answer to data/results.json. Without this fixture, every
test run would change that tracked file, and the change would show up in `git status`
(and, in Module 5, in what /ship offers to commit). So each test gets the file back
exactly as it was.
"""
from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest

RESULTS = Path(__file__).resolve().parents[1] / "data" / "results.json"


@pytest.fixture(autouse=True)
def keep_results_file_unchanged() -> Iterator[None]:
    original = RESULTS.read_bytes() if RESULTS.exists() else None
    yield
    if original is not None:
        RESULTS.write_bytes(original)
