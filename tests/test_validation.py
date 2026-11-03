from app.services.validation import (
    validate_temperature,
    validate_pressure,
    validate_time,
    validate_velocity
)

def test_valid_temperature():
    assert validate_temperature(15) is True

def test_invalid_temperature():
    assert validate_temperature(-273.15) is False

def test_valid_pressure():
    assert validate_pressure(1013.25) is True

def test_invalid_pressure():
    assert validate_pressure(0) is False

def test_valid_time():
    assert validate_time(10, 20) is True

def test_equal_time():
    assert validate_time(10, 10) is False

def test_decreasing_time():
    assert validate_time(20, 10) is False

def test_negative_time():
    assert validate_time(-1, 10) is False

def test_valid_velocity():
    assert validate_velocity(100) is True

def test_zero_velocity():
    assert validate_velocity(0) is True

def test_negative_velocity():
    assert validate_velocity(-10) is False