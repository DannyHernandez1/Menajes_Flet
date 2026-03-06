import flet as ft
from app.styles.estilos import Buttons, Colors, Inputs, Textos_estilos
from app.components.popup import show_popup, show_popup_auto_close, show_snackbar


async def main(page: ft.Page):

    title = ft.Text("Mensajes en Flet", style=Textos_estilos.H2)
    subtitle = ft.Text("Escribe tu nombre", style=Textos_estilos.H5)

    name = ft.TextField(label="Nombre", **Inputs.INPUT_PRIMARY)

    # FUNCION DEL BOTON
    async def on_click(e):
        titulo = "Saludo"
        mensaje = f"Hola {name.value}"

        await show_popup(page, titulo, mensaje, Colors.PRIMARY, Colors.WHITE)

        # await show_popup_auto_close(page, titulo, mensaje, Colors.PRIMARY, Colors.WHITE, 3)

        # await show_snackbar(page, titulo, mensaje, Colors.PRIMARY, Colors.WHITE)

    btn = ft.ElevatedButton(
        "Saludar",
        on_click=on_click,
        style=Buttons.BUTTON_PRIMARY
    )

    page.add(title, subtitle, name, btn)


if __name__ == "__main__":
    ft.app(target=main)