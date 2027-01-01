import importlib.util
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "conferir_links", RAIZ / ".github" / "scripts" / "conferir_links.py"
)
conferir_links = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(conferir_links)


def pagina(tmp_path, corpo):
    (tmp_path / "existe.css").write_text("a{}", encoding="utf-8")
    p = tmp_path / "x.html"
    p.write_text(f"<html>\n<body>\n{corpo}\n</body>\n</html>\n", encoding="utf-8")
    return str(p)


def falha(tmp_path, capsys, corpo, alvo):
    p = pagina(tmp_path, corpo)
    assert conferir_links.main([p]) == 1
    assert f"{p}:3: link quebrado: {alvo}" in capsys.readouterr().out


def test_sem_argumento_devolve_2():
    assert conferir_links.main([]) == 2


def test_aspas_duplas_quebrado_falha(tmp_path, capsys):
    falha(tmp_path, capsys, '<a href="nao_existe.html">x</a>', "nao_existe.html")


def test_aspa_simples_quebrado_falha(tmp_path, capsys):
    falha(tmp_path, capsys, "<a href='nao_existe.html'>x</a>", "nao_existe.html")


def test_sem_aspas_quebrado_falha(tmp_path, capsys):
    falha(tmp_path, capsys, "<a href=nao_existe.html>x</a>", "nao_existe.html")


def test_espaco_em_volta_do_igual_quebrado_falha(tmp_path, capsys):
    falha(tmp_path, capsys, '<a href = "nao_existe.html">x</a>', "nao_existe.html")


def test_src_quebrado_falha(tmp_path, capsys):
    falha(tmp_path, capsys, '<img src="nao_existe.png">', "nao_existe.png")


def test_arquivo_vazio_falha(tmp_path, capsys):
    (tmp_path / "vazio.html").write_text("", encoding="utf-8")
    falha(tmp_path, capsys, '<a href="vazio.html">x</a>', "vazio.html")


def test_versao_no_css_existente_passa(tmp_path):
    p = pagina(tmp_path, '<link href="existe.css?v=2">')
    assert conferir_links.main([p]) == 0


def test_ancora_passa(tmp_path):
    assert conferir_links.main([pagina(tmp_path, '<a href="#secao">x</a>')]) == 0


def test_tel_e_barra_dupla_passam(tmp_path):
    corpo = '<a href="tel:+5511999999999">x</a>\n<script src="//cdn.exemplo.com/a.js"></script>'
    assert conferir_links.main([pagina(tmp_path, corpo)]) == 0


def test_href_vazio_falha(tmp_path, capsys):
    p = pagina(tmp_path, '<a href="">x</a>')
    assert conferir_links.main([p]) == 1
    assert f"{p}:3: link quebrado: " in capsys.readouterr().out


def test_href_so_com_query_falha(tmp_path):
    assert conferir_links.main([pagina(tmp_path, '<a href="?v=2">x</a>')]) == 1


def test_paginas_do_site_passam():
    # Depende do conteúdo atual de index.html e privacidade.html: se uma página
    # mudar e o teste ficar vermelho, confira primeiro o link da página.
    for nome in ("index.html", "privacidade.html"):
        assert conferir_links.main([str(RAIZ / nome)]) == 0
