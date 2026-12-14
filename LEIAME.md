# Exemplos de Flet

## Instalação (no terminal do VSCode, dentro desta pasta)

    python -m venv .venv
    .venv\Scripts\activate        # Windows
    # source .venv/bin/activate   # Linux/macOS
    pip install -r requirements.txt

## Rodar

    flet run 01_contador.py
    flet run 02_login.py
    flet run 03_tarefas.py

Opções úteis:

    flet run -d -r 03_tarefas.py     # recarrega sozinho ao salvar
    flet run --web 03_tarefas.py     # abre no navegador

## Observação

Estes exemplos usam a API da versão 1.x (`ft.run`, `ft.Icons`, `ft.Colors`).
Se der erro com uma versão mais antiga, atualize: `pip install -U "flet[all]"`.
