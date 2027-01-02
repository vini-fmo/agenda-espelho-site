# Agenda Espelho (site)

Site estático de duas páginas. Segundo o texto de `index.html`, é a ferramenta de uso pessoal do desenvolvedor que mantém sincronizados os horários das próprias agendas Google, evitando conflitos entre compromissos.

## Publicação

- Todo merge na `main` publica o site pelo GitHub Pages. Essa publicação não está no workflow versionado: o Pages roda por fora de `.github/workflows/ci.yml`.
- Observado em 26/12/2026: o run `pages build and deployment` aparece logo após o merge na `main` (comando e saída no corpo do PR que adicionou este arquivo).
- Não verificado: a configuração do Pages (branch e pasta de origem) não foi consultada.
- Hipótese não verificada: o Pages publica mesmo com a CI vermelha.

## Páginas

- `index.html`: página inicial, com link para a política.
- `privacidade.html`: política de privacidade.
- `estilo.css`: folha de estilo única das duas páginas, ligada por `<link rel="stylesheet" href="estilo.css">`. O caminho é relativo de propósito: o site é servido em `/agenda-espelho-site/`, então um `/estilo.css` absoluto quebraria.
- As duas páginas declaram um ícone vazio, `<link rel="icon" href="data:,">`, para o navegador não pedir ícone. Não há `favicon.ico`.
- **Estas URLs estão cadastradas na tela de consentimento OAuth do Google; não renomeie nem mova.** (Cadastro no Google: não verificado; confirmar com o Vinícius.)

URLs padrão do Pages (não verificadas; confirmar com o Vinícius qual URL está cadastrada no Google):

- https://vini-fmo.github.io/agenda-espelho-site/
- https://vini-fmo.github.io/agenda-espelho-site/privacidade.html

## CI

Workflow `ci` (`.github/workflows/ci.yml`), job `html`, roda em pull request e em push na `main`. Passos, na ordem (o nome é o `name:` do passo no `ci.yml`):

1. `Conferir que as páginas existem e não estão vazias`: protege contra publicar página faltando, vazia ou sem `<html`.
2. `Conferir seções obrigatórias e links internos`: protege o que o Google exige na política de privacidade e os links entre as páginas.
3. `Conferir que as tags HTML abrem e fecham em ordem`: protege contra tag que abre e não fecha, fecha sem abrir ou fecha fora de ordem, tag não vazia autofechada (`<div/>` segue aberta no HTML) e marcação truncada no fim do arquivo (comentário sem `-->` ou tag sem `>`). Toda tag fora de `VAZIOS` tem fechamento obrigatório, inclusive as que o HTML permite omitir (`p`, `li`, `td`, `tr`, `option`, `dd`, `dt`) (decisão em `docs/decisoes/2026-12-31-html-fechamento-obrigatorio-toda-tag-nao-vazia.md`).

4. `Rodar os testes do script de tags`: roda o `pytest` dos scripts num ambiente virtual criado a partir de `requirements-dev.txt`.
5. `Conferir o estilo dos scripts e testes com o ruff`: roda `ruff check .` nesse mesmo ambiente virtual; o `requirements-dev.txt` também fixa a versão do `ruff`.

A lista exata de âncoras obrigatórias está no `ci.yml`, e as exceções de link (`IGNORADOS`) estão em `.github/scripts/conferir_links.py`; é lá que se mudam, e este README não as repete.

Testes dos scripts: `pytest` (arquivos `tests/test_conferir_html.py` e `tests/test_conferir_links.py`). A CI do GitHub também roda esses testes, no passo `Rodar os testes do script de tags`, num ambiente virtual criado a partir de `requirements-dev.txt`; o script `.github/scripts/conferir_html.py` roda no passo `Conferir que as tags HTML abrem e fecham em ordem`.

As decisões sobre o pytest na CI e sobre a conferência de links em Python estão em `docs/decisoes/2027-01-02-ci-pytest-em-venv.md` e `docs/decisoes/2027-01-02-links-conferidos-em-python.md`.
