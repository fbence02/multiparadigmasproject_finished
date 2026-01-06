from datetime import date, time
from backend.services import is_slot_valid

def test_slot_validity():
    assert is_slot_valid(time(8, 0)) is True
    assert is_slot_valid(time(9, 20)) is True
    assert is_slot_valid(time(9, 10)) is False