import reflex as rx
from portafolio.styles.styles import ACCENT_PINK, Size


def heading(text: str, h1: bool = False, number: str = "") -> rx.Component:
    title_content = (
        rx.hstack(
            rx.text(
                text,
                as_="span"
            ),
            rx.text(
                ".",
                as_="span",
                color=ACCENT_PINK
            ),
            spacing="0"
        )
        if h1
        else rx.hstack(
            *(
                [
                    rx.text(
                        number,
                        as_="span",
                        color=ACCENT_PINK,
                        font_weight="600",
                        font_size="0.85em"
                    )
                ]
                if number
                else []
            ),
            rx.text(
                text,
                as_="span"
            ),
            spacing=Size.SMALL.value,
            align="baseline"
        )
    )

    return rx.heading(
        title_content,
        as_="h1" if h1 else "h2",
        size=Size.BIG.value if h1 else Size.MEDIUM.value,
        width="100%"
    )
