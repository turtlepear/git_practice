import pytest

from utils.timing import timed, timer


@timer
def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


def test_return_value() -> None:
    assert add(2, 3) == 5


def test_preserves_metadata() -> None:
    assert add.__name__ == "add"
    assert add.__doc__ == "Return the sum of a and b."


def test_timed_prints_elapsed_time(capsys: pytest.CaptureFixture[str]) -> None:
    with timed("block"):
        sum(range(1000))
    assert "block took" in capsys.readouterr().out


def test_timed_reraises_and_still_prints(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError, match="boom"), timed("failing"):
        raise ValueError("boom")
    assert "failing took" in capsys.readouterr().out
