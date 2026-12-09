import pytest

from utils import FormatoInvalido, fuel_needed, laps_needed, parse_duration, parse_lap_time


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1:42.350", 102.35),
        ("1:42,35", 102.35),
        ("2:25.2", 145.2),
        ("2:25:2", 145.2),
        ("2:25:200", 145.2),
        ("102.35", 102.35),
        ("95", 95),
    ],
)
def test_parse_lap_time(value, expected):
    assert parse_lap_time(value) == pytest.approx(expected)


@pytest.mark.parametrize("value", ["", "abc", "1:75.0", "0", "1:2:3:4"])
def test_parse_lap_time_invalid(value):
    with pytest.raises(FormatoInvalido):
        parse_lap_time(value)


@pytest.mark.parametrize(
    "value, expected",
    [("45", 2700), ("90m", 5400), ("1:30", 5400), ("1h30", 5400), ("2h", 7200), ("1H05M", 3900)],
)
def test_parse_duration(value, expected):
    assert parse_duration(value) == expected


@pytest.mark.parametrize("value", ["", "0", "1:5", "abc", "-10"])
def test_parse_duration_invalid(value):
    with pytest.raises(FormatoInvalido):
        parse_duration(value)


def test_laps_needed_rounds_up_and_adds_margin():
    # 45 min a 1:42.350 = 26,38 vueltas -> 27 + 1
    assert laps_needed(2700, 102.35) == 28
    assert laps_needed(2700, 102.35, extra_laps=0) == 27


def test_laps_needed_exact_division():
    assert laps_needed(600, 60) == 11


def test_fuel_needed_rounds_up():
    assert fuel_needed(28, 2.8) == 78.4
    assert fuel_needed(10, 3.42) == 34.2
    assert fuel_needed(3, 1.111) == 3.4
