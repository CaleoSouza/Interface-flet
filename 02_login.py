import flet as ft


def main(page: ft.Page):
    page.title = "Login"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    usuario = ft.TextField(label="Usuário", width=300, border_radius=10)
    senha = ft.TextField(
        label="Senha",
        password=True,
        can_reveal_password=True,
        width=300,
        border_radius=10,
    )
    msg = ft.Text("")

    def entrar(e):
        if usuario.value and senha.value:
            msg.value = f"Bem-vindo, {usuario.value}!"
            msg.color = ft.Colors.GREEN
        else:
            msg.value = "Preencha todos os campos."
            msg.color = ft.Colors.RED
        page.update()

    page.add(
        ft.Card(
            content=ft.Container(
                padding=30,
                content=ft.Column(
                    [
                        ft.Text("Entrar", size=28, weight=ft.FontWeight.BOLD),
                        usuario,
                        senha,
                        ft.FilledButton("Acessar", width=300, on_click=entrar),
                        msg,
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=15,
                ),
            )
        )
    )


ft.run(main)
