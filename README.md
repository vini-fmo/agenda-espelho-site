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

Workflow `ci` (`.github/workflows/ci.yml`), job `html`, roda em pull request e em push na `main`. Passos, na ordem:

1. `index.html` e `privacidade.html` existem e não estão vazias.
2. Todo `*.html` da raiz não está vazio e contém `<html` (sem diferenciar maiúsculas). Se não houver nenhum `*.html` na raiz, falha.
3. Âncoras obrigatórias, busca literal:
   - em `privacidade.html`: `Uso limitado`, `api-services-user-data-policy`, `myaccount.google.com/permissions`, `<h2>Contato</h2>`, `Última atualização`;
   - em `index.html`: `href="privacidade.html"`.
4. Links internos: em todo `*.html` da raiz, cada `href="..."` e `src="..."` aponta para um arquivo que existe e não está vazio (a parte depois de `#` é descartada). Os alvos são lidos linha a linha, então um valor com espaço é um alvo só. Ignora `http:`, `https:`, `mailto:`, `data:` e `#...`.
5. Tags: `python3 .github/scripts/conferir_html.py *.html` (o `python3` do `ubuntu-latest`, sem dependência) falha, com mensagem `arquivo:linha:tag`, se uma tag não vazia abre e não fecha, fecha sem ter aberto ou fecha fora de ordem. Elementos vazios aceitos sem fechamento: `area`, `base`, `br`, `col`, `embed`, `hr`, `img`, `input`, `link`, `meta`, `source`, `track`, `wbr`. `p` e `li` têm fechamento obrigatório (decisão em `docs/decisoes/2026-12-27-html-p-li-fechamento-obrigatorio.md`).

Testes do script: `pytest` (arquivo `tests/test_conferir_html.py`). A CI do GitHub não roda o pytest; roda só o passo 5.
