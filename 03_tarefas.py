import flet as ft


def main(page: ft.Page):
    page.title = "Tarefas"
    page.theme_mode = ft.ThemeMode.LIGHT

    campo = ft.TextField(hint_text="Nova tarefa...", expand=True)
    lista = ft.Column()

    def adicionar(e):
        if not campo.value:
            return
        lista.controls.append(
            ft.Container(
                content=ft.Checkbox(label=campo.value),
                bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.BLUE),
                padding=10,
                border_radius=8,
            )
        )
        campo.value = ""
        page.update()

    def trocar_tema(e):
        page.theme_mode = (
            ft.ThemeMode.DARK if e.control.value else ft.ThemeMode.LIGHT
        )
        page.update()

    page.add(
        ft.Row(
            [
                ft.Text("Minhas tarefas", size=24, weight=ft.FontWeight.BOLD),
                ft.Switch(label="Escuro", on_change=trocar_tema),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        ft.Row([campo, ft.FilledButton("Adicionar", on_click=adicionar)]),
        lista,
    )


ft.run(main)
