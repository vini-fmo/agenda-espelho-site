"""Confere que as tags de cada arquivo HTML abrem e fecham em ordem.

Uso: python3 .github/scripts/conferir_html.py arquivo.html [...]

Falha (saída 1) com mensagens "arquivo:linha:tag: motivo" quando uma tag que
não é vazia abre e não fecha, fecha sem ter aberto ou fecha fora de ordem.
Também falha com tag autofechada que não é vazia (<div/> segue aberta no HTML)
e com marcação truncada no fim do arquivo (comentário sem --> ou tag sem >).
Só biblioteca padrão. Toda tag fora de VAZIOS tem fechamento obrigatório,
inclusive as que o HTML permite omitir (p, li, td, tr, option, dd, dt).
"""

import re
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
        # No HTML a barra só vale para tag vazia: <div/> segue aberta.
        if tag not in VAZIOS:
            self._erro(
                self.getpos()[0], tag,
                "autofechada, mas não é vazia (o HTML a trata como aberta)",
            )  # fmt: skip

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

    def truncado(self, texto: str) -> None:
        # Antes do close(), o que o parser não conseguiu fechar fica em rawdata.
        # O close() descarta ou repassa esse resto como texto, conforme a versão
        # do Python, por isso a checagem é feita aqui.
        resto = self.rawdata
        if not resto.startswith("<") or len(resto) > len(texto):
            return
        linha = texto.count("\n", 0, len(texto) - len(resto)) + 1
        if resto.startswith("<!--"):
            self._erro(linha, "<!--", "comentário sem --> até o fim do arquivo")
        elif re.match(r"</?[A-Za-z]", resto):
            nome = re.match(r"</?([A-Za-z][^\s/>]*)", resto).group(1).lower()
            self._erro(linha, nome, "tag sem > até o fim do arquivo (marcação truncada)")
        elif re.match(r"<[!?]", resto):
            self._erro(linha, resto[:2], "marcação sem > até o fim do arquivo")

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
    c.truncado(texto)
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
