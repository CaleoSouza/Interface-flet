import flet as ft


def main(page: ft.Page):
    page.title = "Contador"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    numero = ft.Text("0", size=60, weight=ft.FontWeight.BOLD)

    def somar(e):
        numero.value = str(int(numero.value) + 1)
        page.update()

    def subtrair(e):
        numero.value = str(int(numero.value) - 1)
        page.update()

    page.add(
        numero,
        ft.Row(
            [
                ft.IconButton(ft.Icons.REMOVE, on_click=subtrair),
                ft.IconButton(ft.Icons.ADD, on_click=somar),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )


ft.run(main)
