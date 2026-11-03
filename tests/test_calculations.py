import pytest
from app.services.calculations import (
    hpa_to_pa,
    celsius_to_kelvin,
    calculate_density,
    speed_of_sound,
    mach_number,
    dynamic_pressure,
    rate_of_climb
)

def test_hpa_to_pa():
    assert hpa_to_pa(1013.25) == pytest.approx(101325)

def test_celsius_to_kelvin():
    assert celsius_to_kelvin(15) == pytest.approx(288.15)

def test_calculate_density():
    density = calculate_density(101325, 288.15)
    assert density == pytest.approx(1.225, rel=0.01)

def test_speed_of_sound():
    sound_speed = speed_of_sound(288.15)
    assert sound_speed == pytest.approx(340.3, rel=0.01)

def test_mach_number():
    mach = mach_number(170.15, 340.3)
    assert mach == pytest.approx(0.5, rel=0.01)

def test_dynamic_pressure():
    q = dynamic_pressure(1.225, 100)
    assert q == pytest.approx(6125)

def test_rate_of_climb():
    roc = rate_of_climb(500, 1000, 10, 20)
    assert roc == pytest.approx(50)