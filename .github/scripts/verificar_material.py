"""Confira os notebooks e arquivos de execução que entram no repositório."""

import json
from pathlib import Path
import subprocess
import sys


def arquivos_versionados():
    saida = subprocess.check_output(["git", "ls-files", "-z"])
    return [Path(nome) for nome in saida.decode(sys.getfilesystemencoding(), "surrogateescape").split("\0") if nome]


def verificar_notebook(caminho):
    try:
        notebook = json.loads(caminho.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return [f"{caminho} — arquivo ilegível ou JSON inválido."]

    if not isinstance(notebook, dict) or not isinstance(notebook.get("cells"), list):
        return [f"{caminho} — lista de células do notebook ausente."]

    problemas = []
    for numero, celula in enumerate(notebook["cells"], start=1):
        if not isinstance(celula, dict):
            problemas.append(f"{caminho}, célula {numero} — estrutura inválida.")
        elif celula.get("cell_type") == "code" and (
            celula.get("outputs") != [] or celula.get("execution_count") is not None
        ):
            problemas.append(f"{caminho}, célula {numero} — limpe as saídas e a contagem de execução.")
    return problemas


def main():
    problemas = []
    notebooks = 0
    for caminho in arquivos_versionados():
        extensao = caminho.suffix.lower()
        if extensao == ".dbc":
            problemas.append(f"{caminho} — envie o notebook em .ipynb sem saídas gravadas.")
        elif extensao == ".ipynb" and caminho.is_file():
            notebooks += 1
            problemas.extend(verificar_notebook(caminho))

    if problemas:
        print("\n".join(problemas), file=sys.stderr)
        return 1

    print(f"{notebooks} notebooks conferidos. Nenhum .dbc ou saída gravada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
