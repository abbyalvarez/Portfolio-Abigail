import reflex as rx
from portafolio import data
from portafolio.styles.styles import BASE_STYLE, MAX_WIDTH, STYLESHEETS, EmSize, Size
from portafolio.views.about import about
from portafolio.views.extra import extra
from portafolio.views.footer import footer
from portafolio.views.header import header
from portafolio.views.info import info
from portafolio.views.tech_stack import tech_stack

DATA = data.data


def index() -> rx.Component:
    return rx.center(
        rx.vstack(
            header(DATA),
            rx.box(about(DATA.about), id="sobre-mi", width="100%"),
            rx.divider(),
            rx.box(tech_stack(DATA.technologies), id="tecnologias", width="100%"),
            rx.box(info("Experiencia", DATA.experience), id="experiencia", width="100%"),
            rx.box(info("Proyectos", DATA.projects), id="proyectos", width="100%"),
            rx.box(info("Formación", DATA.training), id="formacion", width="100%"),
            rx.box(extra(DATA.extras), id="extras", width="100%"),
            rx.divider(),
            rx.box(footer(DATA.media), id="contacto", width="100%"),
            spacing=Size.MEDIUM.value,
            padding_x=EmSize.MEDIUM.value,
            padding_y=EmSize.BIG.value,
            max_width=MAX_WIDTH,
            width="100%"
        )
    )


app = rx.App(
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=rx.theme(
        appearance="dark",
        accent_color="pink",
        gray_color="slate",
        radius="medium",
    )
)

title = DATA.title
description = DATA.description
image = DATA.image

app.add_page(
    index,
    title=title,
    description=description,
    image=image,
    meta=[
        {"name": "og:title", "content": title},
        {"name": "og:description", "content": description},
        {"name": "og:image", "content": image}
    ]
)
