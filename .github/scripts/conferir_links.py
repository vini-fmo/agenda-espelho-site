"""Confere que os links internos (href e src) de cada arquivo HTML apontam para arquivo que existe.

Uso: python3 .github/scripts/conferir_links.py arquivo.html [...]

Falha (saída 1) com mensagens "arquivo:linha: link quebrado: <alvo>" quando o alvo
está vazio, não existe ou é um arquivo vazio. O alvo é resolvido a partir da pasta
do arquivo HTML. Ignora alvos que começam com http:, https:, mailto:, tel:, data:,
// ou #. Corta o alvo no primeiro ? ou # antes de conferir.
Só biblioteca padrão. O HTMLParser entrega os atributos sem aspas, com aspa
simples ou com espaço em volta do =.
"""

import os
import re
import sys
from html.parser import HTMLParser

IGNORADOS = ("http:", "https:", "mailto:", "tel:", "data:", "//", "#")


class Conferidor(HTMLParser):
    def __init__(self, arquivo: str) -> None:
        super().__init__(convert_charrefs=True)
        self.arquivo = arquivo
        self.pasta = os.path.dirname(os.path.abspath(arquivo))
        self.erros: list[str] = []

    def _conferir(self, attrs: list) -> None:
        linha = self.getpos()[0]
        for nome, valor in attrs:
            if nome not in ("href", "src"):
                continue
            bruto = (valor or "").strip()
            if bruto.lower().startswith(IGNORADOS):
                continue
            alvo = re.split(r"[?#]", bruto, maxsplit=1)[0]
            caminho = os.path.join(self.pasta, alvo)
            if (
                not alvo
                or not os.path.isfile(caminho)
                or os.path.getsize(caminho) == 0
            ):
                self.erros.append(f"{self.arquivo}:{linha}: link quebrado: {bruto}")

    def handle_starttag(self, tag: str, attrs: list) -> None:
        self._conferir(attrs)

    def handle_startendtag(self, tag: str, attrs: list) -> None:
        self._conferir(attrs)


def conferir(caminho: str) -> list[str]:
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    c = Conferidor(caminho)
    c.feed(texto)
    c.close()
    return c.erros


def main(argv: list[str]) -> int:
    if not argv:
        print("uso: conferir_links.py arquivo.html [...]", file=sys.stderr)
        return 2
    erros = []
    for caminho in argv:
        erros += conferir(caminho)
    for e in erros:
        print(e)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
