# Decisão: a CI roda o pytest num ambiente virtual criado de requirements-dev.txt

Data: 2027-01-02 (registro tardio; a mudança entrou no PR #22, commit 4ac5f05, de 31/12/2026)

## Contexto
A CI não rodava o pytest: uma mudança em `conferir_html.py` que quebrasse um teste passava verde (corpo do PR #22). O PR #22 não registrou decisão em `docs/decisoes/`; este arquivo corrige isso.

## Decisão
O `ci.yml` ganhou, no fim do job, o passo `Rodar os testes do script de tags`: `python3 -m venv .venv`, `.venv/bin/pip install -r requirements-dev.txt` e `.venv/bin/python -m pytest -q`. O `requirements-dev.txt` fixa `pytest==9.2.0`. O README passou a dizer que a CI roda os testes. Não verificado aqui: relato do PR #22 de que o `.gitignore` já ignora `.venv/`.

## Consequência
- Teste vermelho faz a CI falhar e trava o merge (decorre de o passo rodar `pytest -q`; o diff não traz execução de CI que o mostre).
- Trocar a versão do pytest exige editar `requirements-dev.txt`.
- O passo baixa o pytest da rede a cada execução (`pip install`): dedução do diff, não verificado.
- Não verificado: o resultado do passo na CI do GitHub; o próprio PR #22 o deixou como não verificado.
- O passo está depois dos demais; se um passo anterior falhar, ele não roda (comportamento padrão do GitHub Actions, não verificado aqui).

## Como voltar
Apagar o passo `Rodar os testes do script de tags` do `ci.yml`, apagar `requirements-dev.txt` e corrigir a frase do README. Ou `git revert` do merge do PR #22.
