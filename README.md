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
- **Estas URLs estão cadastradas na tela de consentimento OAuth do Google; não renomeie nem mova.** (Cadastro no Google: não verificado; confirmar com o Vinícius.)

URLs padrão do Pages (não verificadas; confirmar com o Vinícius qual URL está cadastrada no Google):

- https://vini-fmo.github.io/agenda-espelho-site/
- https://vini-fmo.github.io/agenda-espelho-site/privacidade.html

## CI

Workflow `ci` (`.github/workflows/ci.yml`), job `html`, roda em pull request e em push na `main`. Hoje ele:

- confere que `index.html` e `privacidade.html` existem e não estão vazios;
- confere que cada um contém `<html` (busca sem diferenciar maiúsculas).

Não confere links internos nem as seções obrigatórias da política.
