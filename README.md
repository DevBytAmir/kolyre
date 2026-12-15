<div align="center">

# kolyre

**A small Python library for styling and coloring terminal text with ANSI codes.**

[![Release](https://img.shields.io/github/v/release/DevBytAmir/kolyre?style=flat-square)](https://github.com/DevBytAmir/kolyre/releases/latest)
[![CI](https://img.shields.io/github/actions/workflow/status/DevBytAmir/kolyre/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/DevBytAmir/kolyre/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue?style=flat-square)](pyproject.toml)
[![License](https://img.shields.io/github/license/DevBytAmir/kolyre?style=flat-square)](LICENSE)

<img src="assets/demo.gif" alt="A short script prints bold, italic and background-colored text and a blue to orange gradient, then the kolyre command shows every text style and the 256-color palette" width="820">

</div>

`kolyre` is a small library for bold, italic, underlined and colored text in the
terminal. You pass it some text and the styles you want, and print what it returns.

- **Text styles:** bold, dim, italic, underline, double underline, reversed, hidden,
  strikethrough and overline.
- **Colors:** the 16 standard and bright colors, the 256-color palette, and 24-bit RGB,
  for both text and background.
- **RGB input:** `"#FF8800"`, `"F80"`, `(255, 136, 0)` or three separate numbers.
- **Clean output in files and pipes:** `colorize()` returns plain text when standard
  output is not a terminal.
- **Typed:** the code passes `mypy --strict`.

## Install

Needs Python 3.10 or newer, on Linux, macOS or Windows.

```sh
pip install git+https://github.com/DevBytAmir/kolyre.git
```

## Quick start

```python
from kolyre import Kolyre

fg, style = Kolyre.Foreground, Kolyre.Style
orange = Kolyre.foreground_rgb("#FF8800")
red_background = Kolyre.background_256(160)

print(Kolyre.colorize("Build passed", style.BOLD, fg.GREEN))
print(Kolyre.colorize("2 files skipped", style.ITALIC, orange))
print(Kolyre.colorize(" 1 test failed ", style.BOLD, red_background))

for red in range(0, 256, 4):
    print(Kolyre.colorize(" ", Kolyre.background_rgb(red, 90, 255 - red)), end="")
print()
```

<img src="assets/result.png" alt="Output of the script: green bold text, orange italic text, white text on red, and a blue to orange gradient" width="620">

## API

Everything is on the `Kolyre` class. You never create an instance of it.

| Name | What it does |
|---|---|
| `colorize(text, *codes, force=None)` | Applies one or more codes to `text` and resets the style at the end |
| `foreground_256(n)`, `background_256(n)` | Code for a color from the 256-color palette, 0 to 255 |
| `foreground_rgb(color)`, `background_rgb(color)` | Code for a 24-bit color |
| `Style`, `Foreground`, `Background` | Constants such as `Style.BOLD` and `Foreground.BRIGHT_CYAN` |
| `FORCE_COLOR` | Set to `True` to keep colors when output is not a terminal |
| `enable_ansi_support()` | Turns on ANSI codes in older Windows consoles |

### Using the codes directly

Codes are plain strings, so they also work in an f-string. `Style.RESET` clears
everything, and codes such as `Style.RESET_BOLD_DIM` or `Style.RESET_FOREGROUND` turn off
one thing and keep the rest:

```python
fg, style = Kolyre.Foreground, Kolyre.Style
print(f"{style.BOLD}{fg.CYAN}bold cyan {style.RESET_BOLD_DIM}just cyan{style.RESET}")
```

Codes used this way stay in the text when the output goes to a file or a pipe.

### Forcing color

`colorize()` leaves the text plain when standard output is not a terminal. To keep the
colors, for example in a CI log, force them for one call or for the whole program:

```python
Kolyre.colorize("done", Kolyre.Foreground.GREEN, force=True)
Kolyre.FORCE_COLOR = True
```

The `NO_COLOR` environment variable is not supported.

### Older Windows consoles

If you see codes such as `←[31m` instead of colors, call this once when your program starts.
It returns `False` if the console cannot show them:

```python
Kolyre.enable_ansi_support()
```

## Demo command

Installing the package adds a `kolyre` command that shows what your terminal supports:

```sh
kolyre --all           # everything below
kolyre --styles        # text styles
kolyre --palette16     # 16 standard and bright colors
kolyre --palette256    # 256-color palette
kolyre --rgb           # 24-bit RGB colors
```

<img src="assets/palette.png" alt="Output of kolyre --palette256: all 256 colors as text and as background" width="820">

`kolyre --help` lists the remaining options. RGB colors need a terminal with truecolor support.

## Development

```sh
git clone https://github.com/DevBytAmir/kolyre.git
cd kolyre
pip install -e ".[dev]"
pytest
```

Changes are listed in the [changelog](CHANGELOG.md).

## License

MIT, see [LICENSE](LICENSE).
