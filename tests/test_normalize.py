import pytest

from synthward.normalize import normalize_gender


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("f", "female"),
        ("F", "female"),
        ("  f  ", "female"),
        ("Female", "female"),
        ("FEMALE", "female"),
        ("m", "male"),
        ("M", "male"),
        ("MALE", "male"),
        ("Male", "male"),
    ],
)
def test_normalize_gender(raw: str, expected: str):
    assert normalize_gender(raw) == expected


@pytest.mark.parametrize("raw", ["Cow", "23019", "", "x"])
def test_normalize_gender_invalid_input(raw: str):
    with pytest.raises(ValueError):
        normalize_gender(raw)
