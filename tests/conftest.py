import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture(autouse=True)
def reset_activities():
    """Restore the in-memory activities after each test so tests stay independent."""
    original = copy.deepcopy(activities)
    yield
    # Mutate in place so the app keeps referencing the same dict
    activities.clear()
    activities.update(original)


@pytest.fixture
def client():
    return TestClient(app)
