import sys

import pytest

from src.main import main


@pytest.mark.parametrize("window_minutes", ["0", "-5"])
def test_cli_rejects_nonpositive_window(monkeypatch, window_minutes):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "unused.log",
            "--window-minutes",
            window_minutes,
        ],
    )

    with pytest.raises(SystemExit) as exc_info:
        main()

    assert exc_info.value.code == 2