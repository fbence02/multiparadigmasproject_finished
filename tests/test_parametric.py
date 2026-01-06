import pytest
from datetime import time
from backend.services import is_slot_valid

@pytest.mark.parametrize("test_time, expected", [
    (time(8, 0), True),
    (time(12, 0), True),
    (time(8, 1), False),
    (time(23, 0), False)
])
def test_is_slot_valid_parametrized(test_time, expected):
    assert is_slot_valid(test_time) == expected