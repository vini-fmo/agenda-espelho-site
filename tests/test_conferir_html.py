import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "conferir_html", RAIZ / ".github" / "scripts" / "conferir_html.py"
)
conferir_html = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(conferir_html)


def escrever(tmp_path, texto):
    p = tmp_path / "x.html"
    p.write_text(texto, encoding="utf-8")
    return str(p)


def test_paginas_do_site_passam():
    for nome in ("index.html", "privacidade.html"):
        assert conferir_html.main([str(RAIZ / nome)]) == 0


def test_ul_sem_fechar_falha(tmp_path, capsys):
    p = escrever(tmp_path, "<html><body>\n<ul>\n<li>a</li>\n</body></html>\n")
    assert conferir_html.main([p]) == 1
    saida = capsys.readouterr().out
    assert f"{p}:2:ul" in saida


def test_fecha_sem_abrir_falha(tmp_path, capsys):
    p = escrever(tmp_path, "<html><body>\n</p>\n</body></html>\n")
    assert conferir_html.main([p]) == 1
    assert f"{p}:2:p" in capsys.readouterr().out


def test_meta_e_link_sem_fechar_passam(tmp_path):
    p = escrever(
        tmp_path,
        '<html><head><meta charset="utf-8"><link rel="icon" href="data:,"></head>'
        "<body></body></html>\n",
    )
    assert conferir_html.main([p]) == 0
