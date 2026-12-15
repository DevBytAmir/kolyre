# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.0.1] - 2026-12-15

### Added

- Tests for the `kolyre` demo command.
- GitHub Actions workflow that tests Python 3.10 to 3.14.
- Demo recording and screenshots in the README.

### Changed

- The repository now tracks its `.gitignore`.
- Rewrote the README, with sections on using codes directly, forcing color and older Windows consoles.

### Fixed

- The `kolyre` command failed with a syntax error on Python 3.10 and 3.11.
- The README example failed with a syntax error on Python 3.10 and 3.11.

## [2.0.0] - 2025-10-26

### Added

- `DOUBLE_UNDERLINE`, `HIDDEN`, and reset codes for each style, the foreground and the background.
- The rgb functions accept hex colors such as `#FF8800` or `F80`.
- `Kolyre.FORCE_COLOR` colors the output even when it is not a terminal.
- A `kolyre` command that shows the styles, the colors and the 256-color palette.
- RGB gradients and options to choose what the `kolyre` command shows.

### Changed

- Kolyre is a package, and its codes are grouped in `Kolyre.Style`, `Kolyre.Foreground` and `Kolyre.Background`.
- Tests are split into one file per area.
- `Kolyre` cannot be subclassed or instantiated.
- README rewritten for the package.

### Removed

- The codes directly on `Kolyre`, such as `Kolyre.RED`. Use `Kolyre.Foreground.RED`.
- `Kolyre.demo()` and the demo in the module.

## [1.0.0] - 2025-10-15

### Added

- Text style and color codes, and `colorize()` to apply several of them at once.
- 256-color codes for the foreground and background.
- Truecolor (24-bit RGB) codes for the foreground and background.
- `enable_ansi_support()` turns on ANSI codes in Windows terminals.
- A demo of the styles, colors and gradients, run with `python kolyre.py`.
- README with installation and usage.

[Unreleased]: https://github.com/DevBytAmir/kolyre/compare/v2.0.1...HEAD
[2.0.1]: https://github.com/DevBytAmir/kolyre/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/DevBytAmir/kolyre/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/DevBytAmir/kolyre/releases/tag/v1.0.0
