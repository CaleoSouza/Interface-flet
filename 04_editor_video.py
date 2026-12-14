import flet as ft

FUNDO = "#0b0d10"
LATERAL = "#14181c"
CARD = "#1b2025"
CARD_HOVER = "#262d34"
BORDA = "#2a3036"
TEXTO_SECUNDARIO = "#9aa4ad"
DESTAQUE = "#2de2c0"

ANIM = ft.Animation(150, ft.AnimationCurve.EASE_OUT)


def mouse_dentro(e):
    return str(e.data).lower() == "true"


def avisar(page, texto):
    page.show_dialog(ft.SnackBar(ft.Text(texto), duration=1500))


def item_menu(icone, texto, ao_clicar, notificacao=False):
    """Item do menu lateral. O estado 'ativo' fica em data e é trocado por selecionar_menu."""
    icone_ctl = ft.Icon(icone, size=18, color=TEXTO_SECUNDARIO)

    def hover(e):
        if not item.data["ativo"]:
            item.bgcolor = CARD if mouse_dentro(e) else None
            item.update()

    item = ft.Container(
        content=ft.Row(
            [
                icone_ctl,
                ft.Text(texto, size=13, expand=True),
                ft.Container(width=6, height=6, bgcolor="#ff4d5e", border_radius=3)
                if notificacao
                else ft.Container(),
            ],
            spacing=12,
        ),
        border_radius=8,
        padding=ft.Padding.symmetric(horizontal=14, vertical=11),
        ink=True,
        animate=ANIM,
        on_click=lambda e: ao_clicar(item, texto),
        on_hover=hover,
        data={"ativo": False, "icone": icone_ctl},
    )
    return item


def selecionar_menu(itens, escolhido):
    for it in itens:
        ativo = it is escolhido
        it.data["ativo"] = ativo
        it.bgcolor = "#2a3036" if ativo else None
        it.data["icone"].color = DESTAQUE if ativo else TEXTO_SECUNDARIO
    escolhido.page.update()


def barra_lateral(page):
    def ao_clicar(item, texto):
        selecionar_menu(itens, item)
        avisar(page, f"Abrindo: {texto}")

    itens = [
        item_menu(ft.Icons.ADD_BOX_OUTLINED, "Criar um Projeto", ao_clicar),
        item_menu(ft.Icons.CLOUD_OUTLINED, "Nuvem", ao_clicar, notificacao=True),
        item_menu(ft.Icons.LIGHTBULB_OUTLINE, "Hub de criação", ao_clicar, notificacao=True),
        item_menu(ft.Icons.WORK_OUTLINE, "Caixa de ferramentas", ao_clicar),
    ]
    # estado inicial (ainda sem página, então não usa update)
    itens[0].data["ativo"] = True
    itens[0].bgcolor = "#2a3036"
    itens[0].data["icone"].color = DESTAQUE

    def hover_login(e):
        login.bgcolor = CARD_HOVER if mouse_dentro(e) else CARD
        login.update()

    login = ft.Container(
        bgcolor=CARD,
        border_radius=10,
        padding=ft.Padding.all(10),
        ink=True,
        animate=ANIM,
        on_click=lambda e: avisar(page, "Tela de login"),
        on_hover=hover_login,
        content=ft.Row(
            [
                ft.CircleAvatar(
                    content=ft.Icon(ft.Icons.PERSON, color="#555c63"),
                    bgcolor="#0b0d10",
                    radius=16,
                ),
                ft.Column(
                    [
                        ft.Text("Clique para fazer login", size=10),
                        ft.Text("Créditos de IA: -", size=10, color=TEXTO_SECUNDARIO),
                    ],
                    spacing=2,
                ),
            ],
            spacing=8,
        ),
    )

    return ft.Container(
        width=190,
        bgcolor=LATERAL,
        padding=ft.Padding.all(14),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            ft.Icon(ft.Icons.MOVIE_CREATION, color=DESTAQUE),
                            width=40,
                            height=40,
                            bgcolor="#163a3a",
                            border_radius=10,
                            alignment=ft.Alignment.CENTER,
                        ),
                        ft.Text("Souza\nVídeo Studio", size=13, weight=ft.FontWeight.BOLD),
                    ],
                    spacing=10,
                ),
                ft.Container(height=14),
                *itens,
                ft.Container(expand=True),
                login,
            ],
        ),
    )


def chip(texto, icone, ao_clicar, selecionado=False):
    def hover(e):
        if not chip_ctl.data["ativo"]:
            chip_ctl.bgcolor = CARD_HOVER if mouse_dentro(e) else CARD
            chip_ctl.update()

    chip_ctl = ft.Container(
        content=ft.Row(
            [ft.Icon(icone, size=14), ft.Text(texto, size=11)],
            spacing=6,
            tight=True,
        ),
        bgcolor=CARD,
        border=ft.Border.all(1, DESTAQUE if selecionado else CARD),
        border_radius=6,
        padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        ink=True,
        animate=ANIM,
        on_click=lambda e: ao_clicar(chip_ctl, texto),
        on_hover=hover,
        data={"ativo": selecionado},
    )
    return chip_ctl


def ferramenta(icone, texto, ao_clicar):
    """Botão de ferramenta: cresce e ganha sombra com o mouse em cima."""

    def hover(e):
        dentro = mouse_dentro(e)
        tile.scale = 1.08 if dentro else 1.0
        tile.bgcolor = CARD_HOVER if dentro else CARD
        tile.shadow = (
            ft.BoxShadow(blur_radius=14, color="#002de2c0", offset=ft.Offset(0, 4))
            if dentro
            else None
        )
        tile.update()

    tile = ft.Container(
        width=82,
        height=66,
        bgcolor=CARD,
        border_radius=8,
        ink=True,
        padding=ft.Padding.all(6),
        scale=1.0,
        animate=ANIM,
        animate_scale=ANIM,
        on_click=lambda e: ao_clicar(texto or "Mais ferramentas"),
        on_hover=hover,
        content=ft.Column(
            [
                ft.Icon(icone, size=20),
                ft.Text(texto, size=10, max_lines=1, overflow=ft.TextOverflow.ELLIPSIS),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
        ),
    )
    return tile


def projeto(titulo, data, tamanho, cores, ao_clicar):
    def hover(e):
        dentro = mouse_dentro(e)
        miniatura.scale = 1.05 if dentro else 1.0
        miniatura.shadow = (
            ft.BoxShadow(blur_radius=16, color="#99000000", offset=ft.Offset(0, 6))
            if dentro
            else None
        )
        miniatura.update()

    miniatura = ft.Container(
        width=142,
        height=80,
        border_radius=4,
        scale=1.0,
        animate_scale=ANIM,
        animate=ANIM,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
            colors=cores,
        ),
        alignment=ft.Alignment.TOP_RIGHT,
        padding=ft.Padding.all(4),
        content=ft.Icon(ft.Icons.CLOUD_UPLOAD_OUTLINED, size=14),
        ink=True,
        on_click=lambda e: ao_clicar(titulo),
        on_hover=hover,
    )
    return ft.Column(
        [
            miniatura,
            ft.Text(titulo, size=11),
            ft.Row(
                [
                    ft.Text(data, size=9, color=TEXTO_SECUNDARIO),
                    ft.Text(tamanho, size=9, color=TEXTO_SECUNDARIO),
                ],
                width=142,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
        ],
        spacing=4,
    )


def icone_botao(icone, dica, ao_clicar):
    return ft.IconButton(
        icone,
        icon_size=16,
        tooltip=dica,
        on_click=lambda e: ao_clicar(dica),
    )


def conteudo_principal(page):
    def abrir(texto):
        avisar(page, f"Abrindo: {texto}")

    def escolher_proporcao(escolhido, texto):
        for c in proporcoes:
            ativo = c is escolhido
            c.data["ativo"] = ativo
            c.border = ft.Border.all(1, DESTAQUE if ativo else CARD)
            c.bgcolor = CARD
        page.update()
        avisar(page, f"Proporção: {texto}")

    proporcoes = [
        chip("16:9", ft.Icons.CROP_16_9, escolher_proporcao, selecionado=True),
        chip("9:16", ft.Icons.CROP_PORTRAIT, escolher_proporcao),
    ]

    contador = {"n": 0}

    def novo_projeto_click(e):
        contador["n"] += 1
        nome = f"Projeto novo {contador['n']}.wfp"
        projetos.controls.insert(
            0, projeto(nome, "agora", "0 KB", ["#1d6f5e", "#2de2c0"], abrir)
        )
        page.update()
        avisar(page, f"Criado: {nome}")

    def hover_novo(e):
        dentro = mouse_dentro(e)
        novo.scale = 1.01 if dentro else 1.0
        novo.shadow = (
            ft.BoxShadow(blur_radius=24, color="#552de2c0", offset=ft.Offset(0, 8))
            if dentro
            else None
        )
        novo.update()

    novo = ft.Container(
        expand=True,
        height=138,
        border_radius=10,
        ink=True,
        padding=ft.Padding.all(20),
        scale=1.0,
        animate=ANIM,
        animate_scale=ANIM,
        on_click=novo_projeto_click,
        on_hover=hover_novo,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=["#22e5c3", "#3b6bff"],
        ),
        alignment=ft.Alignment.BOTTOM_LEFT,
        content=ft.Column(
            [
                ft.Icon(ft.Icons.ADD_BOX_OUTLINED, size=26, color="black"),
                ft.Text("Novo Projeto", size=20, color="black"),
            ],
            alignment=ft.MainAxisAlignment.END,
            spacing=8,
        ),
    )

    def hover_promo(e):
        promo.bgcolor = CARD_HOVER if mouse_dentro(e) else CARD
        promo.update()

    promo = ft.Container(
        width=225,
        height=138,
        border_radius=10,
        bgcolor=CARD,
        padding=ft.Padding.all(12),
        ink=True,
        animate=ANIM,
        on_click=lambda e: abrir("Clipes curtos inteligentes"),
        on_hover=hover_promo,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            width=60,
                            height=70,
                            border_radius=6,
                            bgcolor="#3a2f4a",
                            content=ft.Icon(ft.Icons.PLAY_CIRCLE_OUTLINE),
                        ),
                        ft.Column(
                            [
                                ft.Container(
                                    ft.Text("New", size=10, color="black", weight=ft.FontWeight.BOLD),
                                    bgcolor=DESTAQUE,
                                    border_radius=10,
                                    padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                                ),
                                ft.Text("9.5 / 10", size=14, weight=ft.FontWeight.BOLD),
                            ],
                            spacing=4,
                        ),
                    ],
                    spacing=10,
                ),
                ft.Text("Clipes curtos inteligentes", size=11, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "Transforme vídeos longos em shorts envolventes.",
                    size=9,
                    color=TEXTO_SECUNDARIO,
                    max_lines=2,
                ),
            ],
            spacing=6,
        ),
    )

    ferramentas = ft.Row(
        [
            ferramenta(ft.Icons.PALETTE_OUTLINED, "Paleta de cores", abrir),
            ferramenta(ft.Icons.CONTENT_CUT, "Clipes curtos", abrir),
            ferramenta(ft.Icons.VIDEOCAM_OUTLINED, "Corte de cena", abrir),
            ferramenta(ft.Icons.AUTO_FIX_HIGH, "Aprimorador", abrir),
            ferramenta(ft.Icons.GRAPHIC_EQ, "Geração de BG", abrir),
            ferramenta(ft.Icons.CROP, "Reenquadrame.", abrir),
            ferramenta(ft.Icons.MORE_HORIZ, "", abrir),
        ],
        spacing=8,
        wrap=True,
    )

    projetos = ft.Row(
        [
            projeto("tayla.wfp", "16/08/2025 10:58", "3.51 MB", ["#c9b79c", "#6b5b4a"], abrir),
            projeto("Sem Título 3.wfp", "04/08/2025 15:44", "5.27 MB", ["#2f5d3a", "#7ab8e8"], abrir),
            projeto("Sem Título 2.wfp", "29/07/2025 11:25", "46.59 KB", ["#7c4fd0", "#d9a0e8"], abrir),
            projeto("Sem Título.wfp", "25/07/2025 19:38", "423.58 KB", ["#0e1116", "#1a2030"], abrir),
        ],
        spacing=10,
        wrap=True,
        vertical_alignment=ft.CrossAxisAlignment.START,
    )

    return ft.Container(
        expand=True,
        bgcolor=FUNDO,
        padding=ft.Padding.all(20),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text("Proporção da Tela:", size=12, color=TEXTO_SECUNDARIO),
                        *proporcoes,
                        chip("Mais", ft.Icons.KEYBOARD_ARROW_DOWN, lambda c, t: abrir(t)),
                        ft.Container(expand=True),
                        chip("Abrir Projeto", ft.Icons.FOLDER_OPEN, lambda c, t: abrir(t)),
                    ],
                    spacing=8,
                ),
                ft.Row([novo, promo], spacing=12),
                ferramentas,
                ft.Container(height=4),
                ft.Row(
                    [
                        ft.Text("Projeto Local", size=12, color=DESTAQUE),
                        ft.Container(expand=True),
                        icone_botao(ft.Icons.SEARCH, "Buscar", abrir),
                        icone_botao(ft.Icons.REFRESH, "Atualizar", abrir),
                        icone_botao(ft.Icons.VIEW_LIST, "Alternar lista", abrir),
                    ],
                    spacing=0,
                ),
                projetos,
            ],
            spacing=14,
            scroll=ft.ScrollMode.AUTO,
        ),
    )


def main(page: ft.Page):
    page.title = "Souza Vídeo Studio"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.bgcolor = FUNDO
    page.window.width = 1100
    page.window.height = 700

    page.add(
        ft.Row([barra_lateral(page), conteudo_principal(page)], expand=True, spacing=0)
    )


ft.run(main)
