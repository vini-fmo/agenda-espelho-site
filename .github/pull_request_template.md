## O que e por que

Descreva o que muda e por quê. Afirmação de resultado medido (número, "passa", saída de comando) precisa do comando e do fim da saída colados; sem prova, marque como "relato não verificado" ou retire a frase.

Rotas do backend: nenhuma

## Nível de risco

Leve, Normal, Sensível ou Crítico (na dúvida, o mais alto). Todo merge na `main` publica o site pelo GitHub Pages.

## Provas

Cole aqui `pytest -q` e `ruff check .` (o fim da saída de cada um).

## Definition of Done

Copie todos os itens, na ordem. Marque `[x]` só no que foi feito e tem saída para mostrar; item que não se aplica leva `[x]` com `n/a: <motivo>`; o que não foi rodado leva `[ ]` com `não rodei: <motivo>`.

- [ ] 1. Contrato: `python scripts/gerar_openapi.py` + `npm run tipos` (gera e confere o contrato)
  - Evidência: 
- [ ] 2. Testes: `pytest`, `ruff`, `npm test` e `npm run e2e` passam
  - Evidência: 
- [ ] 3. Ensaio: `scripts/ensaio.py` no servidor, saída colada abaixo
  - Evidência: 
- [ ] 4. Todo "achado" no texto tem a evidência (comando + saída)
  - Evidência: 
- [ ] 5. Revisor (outra sessão) leu o diff; segunda opinião se Sensível
  - Evidência: 
- [ ] 6. Produção continua na `main`; trabalho feito no worktree
  - Evidência: 
- [ ] 7. Docs atualizados e decisão nova em `docs/decisoes/` no mesmo PR
  - Evidência: 

## Como voltar

Diga como desfazer (por exemplo, `git revert <merge deste PR>` na `main`) e o efeito no site.
