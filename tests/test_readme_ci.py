"""Confere que a seção '## CI' do README e os passos do ci.yml dizem o mesmo.

Critério para distinguir nome de passo de outro código entre crases (como
`VAZIOS` ou `p`): só vale como nome de passo o trecho entre crases que vem
logo depois de 'passo ' (ex.: 'no passo `...`') ou que abre um item da lista
numerada ('1. `...`'). Qualquer outra crase da seção é ignorada.
"""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

RE_PASSO_YML = re.compile(r"^\s*-\s+name:\s*(.+?)\s*$")
RE_ITEM = re.compile(r"^\d+\.\s+`([^`]+)`")
RE_NO_PASSO = re.compile(r"passo\s+`([^`]+)`")


def nomes_no_yml(caminho):
    nomes = []
    em_steps = False
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if re.match(r"^\s*steps:\s*$", linha):
            em_steps = True
            continue
        if not em_steps:
            continue
        m = RE_PASSO_YML.match(linha)
        if m:
            nomes.append(m.group(1).strip("'\""))
    return nomes


def secao_ci(caminho):
    linhas = []
    dentro = False
    for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
        if re.match(r"^## ", linha):
            if dentro:
                break
            dentro = linha.strip() == "## CI"
            continue
        if dentro:
            linhas.append(linha)
    return linhas


def nomes_no_readme(caminho):
    """(todas as crases da seção, crases que o README usa como nome de passo)"""
    todas, citados = [], []
    for linha in secao_ci(caminho):
        todas += re.findall(r"`([^`]+)`", linha)
        m = RE_ITEM.match(linha)
        if m:
            citados.append(m.group(1))
        citados += RE_NO_PASSO.findall(linha)
    return todas, citados


def divergencias(readme, yml):
    erros = []
    passos = nomes_no_yml(yml)
    todas, citados = nomes_no_readme(readme)
    for nome in passos:
        if nome not in todas:
            erros.append(f"passo '{nome}' do {Path(yml).name} não é citado na seção CI de {Path(readme).name}")
    for nome in citados:
        if nome not in passos:
            erros.append(f"'{nome}' citado como passo em {Path(readme).name} não existe em {Path(yml).name}")
    return erros


def test_readme_ci_bate_com_ci_yml():
    erros = divergencias(RAIZ / "README.md", RAIZ / ".github" / "workflows" / "ci.yml")
    assert not erros, "\n".join(erros)


def test_leitor_acha_passos_no_repositorio():
    assert len(nomes_no_yml(RAIZ / ".github" / "workflows" / "ci.yml")) >= 4


YML_MIN = "jobs:\n  a:\n    steps:\n      - uses: x\n      - name: Passo um\n        run: y\n"
README_MIN = "# T\n\n## CI\n\n1. `Passo um`: ok.\n\nUse `VAZIOS`.\n\n## Outra\n\nno passo `Fora`\n"


def test_leitor_ok_quando_bate(tmp_path):
    (tmp_path / "ci.yml").write_text(YML_MIN, encoding="utf-8")
    (tmp_path / "README.md").write_text(README_MIN, encoding="utf-8")
    assert divergencias(tmp_path / "README.md", tmp_path / "ci.yml") == []


def test_leitor_falha_passo_nao_citado(tmp_path):
    (tmp_path / "ci.yml").write_text(YML_MIN + "      - name: Passo dois\n        run: z\n", encoding="utf-8")
    (tmp_path / "README.md").write_text(README_MIN, encoding="utf-8")
    erros = divergencias(tmp_path / "README.md", tmp_path / "ci.yml")
    assert len(erros) == 1 and "Passo dois" in erros[0] and "ci.yml" in erros[0]


def test_leitor_falha_nome_inexistente(tmp_path):
    (tmp_path / "ci.yml").write_text(YML_MIN, encoding="utf-8")
    (tmp_path / "README.md").write_text(README_MIN.replace("Use `VAZIOS`.", "No passo `Fantasma`."), encoding="utf-8")
    erros = divergencias(tmp_path / "README.md", tmp_path / "ci.yml")
    assert len(erros) == 1 and "Fantasma" in erros[0] and "README.md" in erros[0]
