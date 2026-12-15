"""Tests for the `kolyre` demo command."""

import sys

import pytest

from kolyre import Kolyre
from kolyre.demo import main


@pytest.fixture(autouse=True)
def restore_force_color(monkeypatch: pytest.MonkeyPatch) -> None:
    """Undo the global FORCE_COLOR change made by `--force`."""
    monkeypatch.setattr(Kolyre, "FORCE_COLOR", False)


def run_demo(monkeypatch: pytest.MonkeyPatch, *args: str) -> None:
    """Run the demo command with the given arguments."""
    monkeypatch.setattr(sys, "argv", ["kolyre", *args])
    main()


def test_all_renders_every_section(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """`--all` prints every palette and style section."""
    run_demo(monkeypatch, "--all", "--force")
    output = capsys.readouterr().out
    for title in (
        "Text Styles",
        "16-Color Foreground Palette",
        "16-Color Background Palette",
        "256-Color Palette (Foreground)",
        "256-Color Palette (Background)",
        "Truecolor RGB Gradient (Foreground)",
        "Truecolor RGB Gradient (Background)",
    ):
        assert title in output


def test_rgb_options_require_rgb(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """RGB options without `--rgb` exit with an error."""
    with pytest.raises(SystemExit) as error:
        run_demo(monkeypatch, "--rgb-step", "10")
    assert error.value.code == 1
    assert "--rgb-step" in capsys.readouterr().out


def test_rgb_step_out_of_range(monkeypatch: pytest.MonkeyPatch) -> None:
    """An RGB step outside 1-255 exits with an error."""
    with pytest.raises(SystemExit) as error:
        run_demo(monkeypatch, "--rgb", "--rgb-step", "0")
    assert error.value.code == 1
