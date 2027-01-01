import importlib.util
from pathlib import Path

import pytest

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


@pytest.mark.xfail(strict=True, reason="D13: <div/> autofechada")
def test_div_autofechada_falha(tmp_path):
    p = escrever(tmp_path, "<html><body>\n<div/>\n</body></html>\n")
    assert conferir_html.main([p]) == 1


@pytest.mark.xfail(strict=True, reason="D13: <ul/> autofechada")
def test_ul_autofechada_falha(tmp_path):
    p = escrever(tmp_path, "<html><body>\n<ul/>\n</body></html>\n")
    assert conferir_html.main([p]) == 1


@pytest.mark.xfail(strict=True, reason="D13: comentário sem fim")
def test_comentario_sem_fim_falha(tmp_path):
    p = escrever(tmp_path, "<html><body></body></html>\n<!-- sem fim")
    assert conferir_html.main([p]) == 1


@pytest.mark.xfail(strict=True, reason="D13: tag truncada no fim")
def test_tag_truncada_no_fim_falha(tmp_path):
    p = escrever(tmp_path, '<html><body></body></html>\n<p class="x"')
    assert conferir_html.main([p]) == 1


def test_vazios_autofechados_passam(tmp_path):
    p = escrever(
        tmp_path,
        '<html><body><br/><img src="data:," alt=""/></body></html>\n',
    )
    assert conferir_html.main([p]) == 0


def test_meta_e_link_sem_fechar_passam(tmp_path):
    p = escrever(
        tmp_path,
        '<html><head><meta charset="utf-8"><link rel="icon" href="data:,"></head>'
        "<body></body></html>\n",
    )
    assert conferir_html.main([p]) == 0
