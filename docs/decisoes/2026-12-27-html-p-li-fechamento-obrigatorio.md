# Decisão: `p` e `li` têm fechamento obrigatório na conferência de HTML
Substituída por docs/decisoes/2026-12-31-html-fechamento-obrigatorio-toda-tag-nao-vazia.md

Data: 2026-12-27

## Decisão
O script `.github/scripts/conferir_html.py` (passo novo da CI) trata `p` e `li` como tags de fechamento obrigatório. O HTML permite omitir `</p>` e `</li>`, mas as páginas de hoje (`index.html` e `privacidade.html`) fecham os dois, e a regra pega erro de digitação (por exemplo, um `</ul>` apagado).

## Consequência
Se um dia alguma página omitir `</p>` ou `</li>` de propósito, o passo da CI vai falhar. Nesse caso é preciso mudar o script (e esta decisão).

## Como voltar
`git revert -m 1 <commit do merge>` remove o script, o passo da CI e esta decisão.
