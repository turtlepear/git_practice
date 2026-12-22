import pytest

from utils.timing import timer


@timer
def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


def test_return_value() -> None:
    assert add(2, 3) == 5


def test_preserves_metadata() -> None:
    assert add.__name__ == "add"
    assert add.__doc__ == "Return the sum of a and b."


def test_prints_elapsed_time(capsys: pytest.CaptureFixture[str]) -> None:
    add(1, 1)
    assert "add took" in capsys.readouterr().out
