# Decisão: toda tag não vazia tem fechamento obrigatório na conferência de HTML

Data: 2026-12-31

## Decisão
O script `.github/scripts/conferir_html.py` exige o fechamento de toda tag fora de `VAZIOS`, inclusive as que o HTML permite omitir (`p`, `li`, `td`, `tr`, `option`, `dd`, `dt`). Isso já era o que o código fazia; a decisão de 27/12 (que falava só de `p` e `li`) está substituída e o texto (docstring, README) foi corrigido. Resolve o item 15 de `docs/divida.md`, pela opção (a): só texto, sem mudar o script.

## Consequência
Uma página que omita `</td>` ou `</option>` de propósito faz a CI falhar. Nesse caso é preciso mudar o script (por exemplo, criar um conjunto `OPCIONAIS`) e esta decisão.

## Como voltar
`git revert -m 1 <commit do merge>` restaura o texto anterior e a decisão de 27/12.
