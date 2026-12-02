import reflex as rx
from portafolio.components.heading import heading
from portafolio.components.media import media
from portafolio.data import Data
from portafolio.styles.styles import ACCENT_PINK, BORDER_DARK, SURFACE_DARK, Size


def navbar() -> rx.Component:
    return rx.hstack(
        rx.hstack(
            rx.text("aa", font_weight="800", font_size="1.25em"),
            rx.text(".", color=ACCENT_PINK, font_weight="800", font_size="1.25em"),
            rx.text("</>", color=ACCENT_PINK, font_size="0.9em", margin_left="4px"),
            spacing="0",
            align="baseline"
        ),
        rx.hstack(
            rx.link("Sobre mí", href="#sobre-mi", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            rx.link("Tecnologías", href="#tecnologias", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            rx.link("Experiencia", href="#experiencia", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            rx.link("Proyectos", href="#proyectos", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            rx.link("Formación", href="#formacion", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            rx.link("Contacto", href="#contacto", color="#d4d4d8", _hover={"color": ACCENT_PINK}),
            spacing=Size.DEFAULT.value,
            display=["none", "none", "flex"]
        ),
        justify="between",
        align="center",
        width="100%",
        padding_y="1em",
        border_bottom=f"1px solid {BORDER_DARK}"
    )


def header(data: Data) -> rx.Component:
    return rx.vstack(
        navbar(),
        rx.vstack(
            rx.text(
                "— PORTAFOLIO PERSONAL",
                color=ACCENT_PINK,
                font_size="0.75em",
                letter_spacing="0.12em",
                font_weight="600"
            ),
            rx.flex(
                rx.vstack(
                    heading(data.name, h1=True),
                    rx.text(data.skill, font_size="1.25em", font_weight="600"),
                    rx.text(
                        rx.icon("map-pin", size=16, color=ACCENT_PINK),
                        data.location,
                        display="flex",
                        align_items="center",
                        gap="6px",
                        color="#a1a1aa"
                    ),
                    media(data.media),
                    spacing=Size.SMALL.value,
                    align_items="start",
                    width="100%"
                ),
                rx.box(
                    rx.avatar(
                        src=data.avatar,
                        size=Size.BIG.value,
                        radius="full"
                    ),
                    padding="6px",
                    border_radius="9999px",
                    background_color=SURFACE_DARK,
                    border=f"1px solid {BORDER_DARK}"
                ),
                flex_direction=["column-reverse", "row"],
                justify="between",
                align="center",
                gap=Size.MEDIUM.value,
                width="100%"
            ),
            spacing=Size.SMALL.value,
            padding_top=Size.MEDIUM.value,
            width="100%"
        ),
        spacing=Size.DEFAULT.value,
        width="100%"
    )