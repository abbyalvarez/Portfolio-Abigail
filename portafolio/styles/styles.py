from enum import Enum
import reflex as rx

MAX_WIDTH = "960px"
IMAGE_HEIGHT = "200px"

ACCENT_PINK = "#ec4899"
ACCENT_PINK_HOVER = "#db2777"
BG_DARK = "#0b0b10"
SURFACE_DARK = "#12121a"
BORDER_DARK = "#232330"


class EmSize(Enum):
    DEFAULT = "1em"  # 16px
    MEDIUM = "2em"
    BIG = "4em"


class Size(Enum):
    ZERO = "0"
    SMALL = "2"  # 8px
    DEFAULT = "4"  # 16px/1em
    MEDIUM = "6"  # 32px
    BIG = "8"  # 48px


STYLESHEETS = [
    "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/devicon.min.css"
]

BASE_STYLE = {
    "background_color": BG_DARK,
    "color": "#f4f4f6",
    rx.button: {
        "--cursor-button": "pointer"
    },
    rx.divider: {
        "border_color": BORDER_DARK
    }
}