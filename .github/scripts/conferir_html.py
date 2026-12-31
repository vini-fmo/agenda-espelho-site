"""Confere que as tags de cada arquivo HTML abrem e fecham em ordem.

Uso: python3 .github/scripts/conferir_html.py arquivo.html [...]

Falha (saída 1) com mensagens "arquivo:linha:tag: motivo" quando uma tag que
não é vazia abre e não fecha, fecha sem ter aberto ou fecha fora de ordem.
Só biblioteca padrão. Toda tag fora de VAZIOS tem fechamento obrigatório,
inclusive as que o HTML permite omitir (p, li, td, tr, option, dd, dt).
"""

import sys
from html.parser import HTMLParser

VAZIOS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "source", "track", "wbr",
}  # fmt: skip


class Conferidor(HTMLParser):
    def __init__(self, arquivo: str) -> None:
        super().__init__(convert_charrefs=True)
        self.arquivo = arquivo
        self.pilha: list[tuple[str, int]] = []  # (tag, linha)
        self.erros: list[str] = []

    def _erro(self, linha: int, tag: str, motivo: str) -> None:
        self.erros.append(f"{self.arquivo}:{linha}:{tag}: {motivo}")

    def handle_starttag(self, tag: str, attrs: list) -> None:
        if tag not in VAZIOS:
            self.pilha.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag: str, attrs: list) -> None:
        # <tag/> já vem fechada
        pass

    def handle_endtag(self, tag: str) -> None:
        linha = self.getpos()[0]
        if tag in VAZIOS:
            return
        nomes = [t for t, _ in self.pilha]
        if tag not in nomes:
            self._erro(linha, tag, "fecha sem ter aberto")
            return
        while self.pilha[-1][0] != tag:
            aberta, linha_aberta = self.pilha.pop()
            self._erro(
                linha_aberta, aberta,
                f"aberta aqui e não fechada; </{tag}> da linha {linha} chegou antes (fora de ordem)",
            )  # fmt: skip
        self.pilha.pop()

    def fim(self) -> list[str]:
        self.close()
        for tag, linha in self.pilha:
            self._erro(linha, tag, "abre e não fecha")
        return self.erros


def conferir(caminho: str) -> list[str]:
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    c = Conferidor(caminho)
    c.feed(texto)
    return c.fim()


def main(argv: list[str]) -> int:
    if not argv:
        print("uso: conferir_html.py arquivo.html [...]", file=sys.stderr)
        return 2
    erros = []
    for caminho in argv:
        erros += conferir(caminho)
    for e in erros:
        print(e)
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
