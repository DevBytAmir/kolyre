"""
Kolyre - Lightweight ANSI terminal text styling and coloring for Python.

Provides the `Kolyre` class for applying ANSI escape codes for text styles,
foreground and background colors.
"""

import sys
from typing import Final

class Kolyre:
    """
    ANSI terminal text styling and coloring utility.

    Includes constants for common text styles, as well as foreground and background colors.
    Provides methods for generating 256-color ANSI codes.

    The `colorize` method allows applying multiple styles at once.
    """
    RESET: Final[str] = "\033[0m"
    BOLD: Final[str] = "\033[1m"
    DIM: Final[str] = "\033[2m"
    ITALIC: Final[str] = "\033[3m"
    UNDERLINE: Final[str] = "\033[4m"
    REVERSED: Final[str] = "\033[7m"
    STRIKETHROUGH: Final[str] = "\033[9m"
    OVERLINE: Final[str] = "\033[53m"

    BLACK: Final[str] = "\033[30m"
    RED: Final[str] = "\033[31m"
    GREEN: Final[str] = "\033[32m"
    YELLOW: Final[str] = "\033[33m"
    BLUE: Final[str] = "\033[34m"
    MAGENTA: Final[str] = "\033[35m"
    CYAN: Final[str] = "\033[36m"
    WHITE: Final[str] = "\033[37m"
    BRIGHT_BLACK: Final[str] = "\033[90m"
    BRIGHT_RED: Final[str] = "\033[91m"
    BRIGHT_GREEN: Final[str] = "\033[92m"
    BRIGHT_YELLOW: Final[str] = "\033[93m"
    BRIGHT_BLUE: Final[str] = "\033[94m"
    BRIGHT_MAGENTA: Final[str] = "\033[95m"
    BRIGHT_CYAN: Final[str] = "\033[96m"
    BRIGHT_WHITE: Final[str] = "\033[97m"

    BG_BLACK: Final[str] = "\033[40m"
    BG_RED: Final[str] = "\033[41m"
    BG_GREEN: Final[str] = "\033[42m"
    BG_YELLOW: Final[str] = "\033[43m"
    BG_BLUE: Final[str] = "\033[44m"
    BG_MAGENTA: Final[str] = "\033[45m"
    BG_CYAN: Final[str] = "\033[46m"
    BG_WHITE: Final[str] = "\033[47m"
    BG_BRIGHT_BLACK: Final[str] = "\033[100m"
    BG_BRIGHT_RED: Final[str] = "\033[101m"
    BG_BRIGHT_GREEN: Final[str] = "\033[102m"
    BG_BRIGHT_YELLOW: Final[str] = "\033[103m"
    BG_BRIGHT_BLUE: Final[str] = "\033[104m"
    BG_BRIGHT_MAGENTA: Final[str] = "\033[105m"
    BG_BRIGHT_CYAN: Final[str] = "\033[106m"
    BG_BRIGHT_WHITE: Final[str] = "\033[107m"

    @staticmethod
    def colorize(text: str, *ansi_codes: str | tuple | list, force: bool = False) -> str:
        """
        Apply one or more ANSI codes to the given text.

        Args:
            text (str): The text to style.
            *ansi_codes (str | tuple | list): One or more ANSI codes, individually
                or nested in lists/tuples.
            force (bool, optional): Apply styling even if stdout is not a TTY.

        Returns:
            str: The styled text, reset with `Kolyre.RESET`.

        Raises:
            TypeError: If `text` is not a `str`, or if any provided ANSI code is not a `str`.
        """
        if not isinstance(text, str):
            raise TypeError(f"text must be a string, got {type(text).__name__}")
        if not ansi_codes:
            return text

        codes: list[str] = []

        def _flatten(item: str | tuple | list) -> None:
            """Recursively flatten ANSI codes into the `codes` list."""
            if isinstance(item, str):
                codes.append(item)
            elif isinstance(item, (list, tuple)):
                for c in item:
                    _flatten(c)
            else:
                raise TypeError(f"ANSI code must be a string, list, or tuple of strings, got {type(item).__name__}")

        for code in ansi_codes:
            _flatten(code)

        if not force and not sys.stdout.isatty():
            return text

        return f"{''.join(codes)}{text}{Kolyre.RESET}"

    @staticmethod
    def foreground_256(color_index: int) -> str:
        """
        Return a 256-color ANSI code for the foreground.

        Args:
            color_index (int): Value between 0 and 255 from the ANSI 256-color palette.

        Returns:
            str: ANSI escape sequence for the specified foreground color.

        Raises:
            TypeError: If `color_index` is not an integer.
            ValueError: If `color_index` is outside the range 0-255.
        """
        if not isinstance(color_index, int):
            raise TypeError(f"color_index must be an integer, got {type(color_index).__name__}")
        if not 0 <= color_index <= 255:
            raise ValueError(f"color_index must be between 0 and 255, got {color_index}")

        return f"\033[38;5;{color_index}m"

    @staticmethod
    def background_256(color_index: int) -> str:
        """
        Return a 256-color ANSI code for the background.

        Args:
            color_index (int): Value between 0 and 255 from the ANSI 256-color palette.

        Returns:
            str: ANSI escape sequence for the specified background color.

        Raises:
            TypeError: If `color_index` is not an integer.
            ValueError: If `color_index` is outside the range 0-255.
        """
        if not isinstance(color_index, int):
            raise TypeError(f"color_index must be an integer, got {type(color_index).__name__}")
        if not 0 <= color_index <= 255:
            raise ValueError(f"color_index must be between 0 and 255, got {color_index}")

        return f"\033[48;5;{color_index}m"
