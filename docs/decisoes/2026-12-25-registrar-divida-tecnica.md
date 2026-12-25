# Decisão: registrar a dívida técnica do site em docs/divida.md

Data: 2026-12-25

## Decisão
A crítica do repositório (9 achados, cada um com prova, efeito, conserto, tamanho, risco e estado) fica em `docs/divida.md`. É só documentação: nenhum código, CI, dependência ou configuração muda.

## Por quê
O site é estático (duas páginas HTML e um workflow). Um registro único e datado evita que os achados se percam e deixa claro o que espera decisão do Vinícius.

## O que não foi decidido
Dois pontos seguem com o Vinícius e estão em `docs/divida.md`: a fonte da verdade dos escopos OAuth (item 1) e a nova redação dos dois trechos ambíguos da política (item 3).

## Como voltar
`git revert -m 1 <commit do merge>` remove `docs/divida.md` e esta decisão. Nada mais depende deles.
