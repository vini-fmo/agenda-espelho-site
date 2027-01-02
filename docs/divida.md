# Dívida técnica: agenda-espelho-site

**O que vale a pena agora (02/01/2027):** (1) item 18: um `href` com `../` passa verde se o arquivo existir fora do site (falso verde, o único dos achados de hoje que esconde erro); (2) item 19: o nome do passo dos testes ficou velho e está em três lugares; (3) itens 21 a 23 e 20, todos falso vermelho do `conferir_links.py` (`%20`, pasta, `javascript:`, alvo absoluto; o 20 espera o Vinícius), que só travam o merge de quem escrever esses links. Depois vêm os que já estavam abertos, abaixo.

**Abertos de 01/01/2027, ainda válidos:** (1) item 17: o modelo de PR cita comandos de outro projeto (`scripts/gerar_openapi.py`, `npm run tipos`, `npm test`, `npm run e2e`, `scripts/ensaio.py`) que não existem aqui; espera o Vinícius. O item 9 (checkout por SHA) já está numa tarefa da leva de 26/12, o item 14 (laço de links) foi feito (PR #28), e os itens 1 e 12 seguem esperando o Vinícius. Os itens 13 (PR #26) e 15 (PR #25) foram feitos.

**Abertos de hoje (02/01/2027):** itens 18, 19, 21, 22 e 23 (abertos, novos), item 20 (novo, espera decisão do Vinícius), item 9 (checkout por tag, numa tarefa da leva de 26/12), item 17 (espera decisão do Vinícius), item 1 (espera decisão do Vinícius) e item 12 (espera decisão do Vinícius). Pelo que vale a pena: 18, 19, 21, 22, 23, 9; depois 20, 17, 1 e 12, que dependem do Vinícius. Antes deste dia (01/01/2027): item 17 (espera decisão do Vinícius), item 9 (checkout por tag, numa tarefa da leva de 26/12), item 1 (espera decisão do Vinícius) e item 12 (espera decisão do Vinícius). Pelo que vale a pena: 9; depois 17, 1 e 12, que dependem do Vinícius.

Escopo da revisão de 02/01/2027: todos os arquivos de `git ls-tree -r --name-only origin/main` no commit 1deb28a, com foco no que entrou depois de 30feb30: `.github/scripts/conferir_links.py` e `tests/test_conferir_links.py` (PR #28), o `tests/test_readme_ci.py` e o passo do `ruff` no `ci.yml` (PR #32). `gh pr list --state open` -> sem saída (nenhum PR aberto em 02/01/2027). Nenhum item estava com o estado atrasado: o 14 (PR #28) e o 16 (PR #32) já dizem "feito". Ficaram de fora, por já estarem numa tarefa ou esperarem o Vinícius, os itens 1, 9, 12 e 17. Medidas as seis hipóteses lidas no código pelo planejador em 01/01/2027, com um teste descartável em `tmp/` (não versionado), rodado com `pytest -q -s`: (a) confirmada (item 18), (b) confirmada (item 22), (c) confirmada (item 21), (d) confirmada (item 23), (e) confirmada (item 20), (f) confirmada (item 19). Nada do teste `tests/test_conferir_links.py` cobre esses seis casos. Páginas de hoje: `grep -n -o -e "href=\"[^\"]*\"" -e "src=\"[^\"]*\"" index.html privacidade.html` -> só `estilo.css`, `data:,`, `privacidade.html` e três links `https:`/`mailto:`, então nenhum dos seis casos acontece hoje; o risco é de edição futura. Escopo da revisão de 01/01/2027: todos os arquivos de `git ls-tree -r --name-only origin/main` no commit 30feb30, com foco no que entrou depois de 6113db2 (`.gitignore`, `.github/pull_request_template.md`, `requirements-dev.txt`, o passo do pytest no `ci.yml`, os testes do D13 e o D15). Em 01/01/2027, com a main em f7cdfdd, `gh pr list --state open` -> `27	[VERDE] Revisão da dívida técnica de 01/01/2027: itens 16 e 17	rot/T-3804-divida-revisao	OPEN	2027-01-01T06:12:58Z` (só este PR; o #26, do item 13, já está mesclado). Ficaram de fora, por já estarem registrados antes, os itens 9, 12 e 14 (o 12 espera decisão do Vinícius) e o 13 (feito, PR #26). O `.gitignore` (`__pycache__/`, `*.pyc`, `.pytest_cache/`, `.ruff_cache/`, `.venv/`, `tmp/`) cobre o que a CI e os testes geram e não rendeu item. Revisões anteriores: os três arquivos versionados na main (`index.html`, `privacidade.html`, `.github/workflows/ci.yml`), no commit 047a81a. Revisão de 28/12/2026 no commit 6113db2 (`git ls-tree -r --name-only origin/main`), sobre todos os arquivos versionados, com foco no que entrou depois de c33e9b8 (`.github/scripts/conferir_html.py`, `tests/`, `docs/decisoes/`, o README e o `ci.yml` de hoje): acrescentou os itens 13 a 15. Ficaram de fora, por já estarem numa tarefa, o pytest na CI e a dependência dele (`docs/planos/2026-12-28-leva.json`), o `.gitignore` (a main ainda não o tem) e o checkout por SHA (item 9). `gh pr list --state open` não achou PR aberto. Revisão de 27/12/2026 no commit c33e9b8, sobre os arquivos de hoje (`README.md`, `estilo.css`, `docs/`, as duas páginas e o `ci.yml`): acrescentou os itens 10 a 12. Ficaram de fora, por já estarem numa tarefa, o HTML bem formado e os alvos de `src` (PR #13 aberto), o checkout por SHA (item 9) e os trechos ambíguos (item 3). A hipótese de que o Pages publica por fora da CI já está no item 6 (`docs/divida.md:68`) e no README (`README.md:10`, "Hipótese não verificada: o Pages publica mesmo com a CI vermelha."), e não virou item novo. A ligação entre a data da política e o texto é parte do item 1. É um site estático de duas páginas, sem backend neste repositório. Não há gargalo de desempenho que valha registrar: a CI faz um único laço de `test`/`grep`. Medido com `gh run list --limit 3` em 25/12/2026: o job `ci` levou 11 s na main e 6 s no PR, e o `pages build and deployment` levou 37 s. O item 8 é a única leitura desnecessária, e é menor.

| Ordem | Item | Categoria | Tamanho | Risco | Estado |
|---|---|---|---|---|---|
| 1 | Política acoplada ao backend sem amarração | arquitetura | M | baixo | espera decisão |
| 2 | CI não confere links nem as seções obrigatórias | confiabilidade | P | baixo | feito (PR #4) |
| 3 | Trechos ambíguos na política | uso | P | médio | feito (PR #11) |
| 4 | Lista de páginas fixa na CI | confiabilidade | P | baixo | feito (PR #7) |
| 5 | `<head>` e CSS copiados nas duas páginas | arquitetura | P | baixo | feito (PR #6) |
| 6 | Nenhum registro de como o site é publicado | uso | P | baixo | feito (PR #5) |
| 7 | Contato em texto puro, sem link | uso | P | baixo | feito (PR #8) |
| 8 | Páginas sem ícone declarado | gargalo | P | baixo | feito (PR #9) |
| 9 | Action da CI presa por tag, não por SHA | confiabilidade | P | baixo | aberto |
| 10 | README repete a lista da CI e das páginas sem conferência | confiabilidade | P | baixo | feito (PR #18) |
| 11 | Workflow sem `permissions` e sem `concurrency` | confiabilidade | P | baixo | feito (PR #19) |
| 12 | Contato da política é de um domínio de trabalho | uso | P | baixo | espera decisão |
| 13 | Conferidor de tags deixa passar `<div/>` autofechado e marcação truncada | confiabilidade | P | baixo | feito (PR #26) |
| 14 | Laço de links da CI só vê atributo entre aspas duplas | confiabilidade | P | baixo | feito (PR #28) |
| 15 | Decisão e README dizem `p` e `li`, o script exige toda tag não vazia | uso | P | baixo | feito (PR #25) |
| 16 | CI não roda o `ruff`, que o modelo de PR e a casa exigem | confiabilidade | P | baixo | feito (PR #32) |
| 17 | Modelo de PR cita comandos que não existem neste repositório | uso | P | baixo | espera decisão |
| 18 | Conferidor de links aprova `../` que sai da raiz do site | confiabilidade | P | baixo | aberto |
| 19 | Nome do passo dos testes ficou velho e está em três arquivos | uso | P | baixo | aberto |
| 20 | Conferidor de links acusa alvo absoluto (`/estilo.css`) como quebrado | confiabilidade | P | baixo | espera decisão |
| 21 | Conferidor de links não decodifica `%20` | confiabilidade | P | baixo | aberto |
| 22 | Conferidor de links acusa link para pasta (`docs/`) | confiabilidade | P | baixo | aberto |
| 23 | Conferidor de links acusa `javascript:` e outros esquemas | confiabilidade | P | baixo | aberto |

## Detalhe dos itens

### 1. Política acoplada ao backend sem amarração
- **Problema:** a página afirma o que o backend faz (campos lidos, o que cria e apaga, o que guarda), mas esse código está em outro repositório. Nada aqui diz qual versão ou quais escopos do backend a página descreve, e a data de atualização é escrita à mão.
- **Prova:** `privacidade.html:7` (data à mão), `privacidade.html:15-17` (lista do que é lido e escrito), `privacidade.html:23-24` (o que a cópia mostra), `privacidade.html:31-32` (o que fica guardado).
- **Efeito prático:** se o backend passar a ler outro campo ou a guardar mais coisa, a política fica falsa sem ninguém perceber. Para um app OAuth com consentimento Externo, isso é motivo para reprovar ou suspender a verificação.
- **Conserto proposto:** criar `docs/escopos.md` com os escopos OAuth e os campos usados, apontando para o arquivo do backend que os define. No backend, um checklist no modelo de PR: "mudou escopo ou campo? atualize o site". A data passa a acompanhar cada mudança de conteúdo.
- **Risco de mexer:** baixo (só documentação e processo). Espera decisão do Vinícius sobre onde fica a fonte da verdade (aqui ou no backend).

### 2. CI não confere links nem as seções obrigatórias
- **Problema:** a CI só testa que o arquivo não está vazio e contém `<html`.
- **Prova:** `.github/workflows/ci.yml:15-16`. O link interno em `index.html:8` e as seções exigidas pela política do Google (`privacidade.html:36-37` Uso limitado, `privacidade.html:39-40` revogação, `privacidade.html:42-43` contato) não são conferidos.
- **Efeito prático:** apagar a seção de Uso limitado, quebrar o link da página inicial ou deixar o HTML mal formado passa verde.
- **Conserto proposto:** acrescentar ao passo um `grep -q` para cada âncora obrigatória ("Uso limitado", "myaccount.google.com/permissions", "Contato", `href="privacidade.html"` no index) e conferir que cada `href` relativo aponta para um arquivo que existe.
- **Risco de mexer:** baixo. Só a CI muda; um grep mal escrito dá falso vermelho, nunca derruba o site.
- **Estado:** feito (PR #4)

### 3. Trechos ambíguos na política
- **Problema:** "Ela não lê descrições para copiá-las" admite a leitura de que ela lê as descrições para outro fim. "As cópias criadas podem ser apagadas" não diz quem apaga nem como, e "excluído a pedido" não diz a quem se pede.
- **Prova:** `privacidade.html:19`, `privacidade.html:40`.
- **Efeito prático:** quem lê (o titular ou o revisor do Google) não sabe o que acontece com os dados ao revogar. É o tipo de frase que o revisor devolve pedindo esclarecimento.
- **Conserto proposto:** reescrever na voz ativa. Por exemplo: "A ferramenta não copia descrições" e "Ao revogar, o desenvolvedor apaga as cópias e o índice; para pedir, escreva para o contato abaixo".
- **Risco de mexer:** médio, porque é texto com efeito legal e de verificação. Redação decidida no PR #11.
- **Estado:** feito (PR #11)

### 4. Lista de páginas fixa na CI
- **Problema:** os nomes das páginas estão escritos no laço da CI.
- **Prova:** `.github/workflows/ci.yml:14`.
- **Efeito prático:** uma página nova (por exemplo, termos de uso, que o Google costuma pedir junto) entra sem nenhuma conferência. Renomear uma página exige lembrar de mexer na CI.
- **Conserto proposto:** iterar sobre `*.html` e manter a lista fixa só para as páginas obrigatórias, que precisam existir.
- **Risco de mexer:** baixo.
- **Estado:** feito (PR #7)

### 5. `<head>` e CSS copiados nas duas páginas
- **Problema:** a mesma regra de estilo e o mesmo cabeçalho estão repetidos em cada página.
- **Prova:** `index.html:2` e `privacidade.html:2` (meta charset e viewport); `index.html:4` e `privacidade.html:4` (bloco `<style>` idêntico).
- **Efeito prático:** mudar a aparência exige editar cada página, e uma terceira página copia o bloco outra vez. As páginas tendem a divergir.
- **Conserto proposto:** mover o CSS para `estilo.css` e ligá-lo com `<link rel="stylesheet">` nas duas páginas.
- **Risco de mexer:** baixo. Se o caminho do CSS errar, a página perde só o estilo.
- **Estado:** feito (PR #6)

### 6. Nenhum registro de como o site é publicado
- **Problema:** o repositório não tem README nem doc. A publicação acontece pelo GitHub Pages, que roda sozinho a cada push na main: `gh run list` mostra o `pages build and deployment` junto com o merge do PR #1. Essa publicação fica fora do workflow versionado e não está escrita em lugar nenhum, nem qual URL foi cadastrada no Google.
- **Prova:** `.github/workflows/ci.yml:6-17` (único job, `html`, sem passo de publicação); na raiz só existem `index.html` e `privacidade.html`.
- **Efeito prático:** quem for mexer não sabe que o merge na main já publica, e provavelmente também não sabe que o Pages publica mesmo com a CI vermelha (hipótese, não verificada: as duas execuções começaram no mesmo segundo e não aparecem ligadas). Renomear um arquivo pode quebrar a URL cadastrada no consentimento OAuth.
- **Conserto proposto:** `README.md` curto com a forma de publicação, a URL pública das duas páginas e o aviso "estas URLs estão cadastradas na tela de consentimento; não renomeie".
- **Risco de mexer:** baixo.
- **Estado:** feito (PR #5)

### 7. Contato em texto puro, sem link
- **Problema:** o e-mail de contato é texto solto.
- **Prova:** `privacidade.html:43`.
- **Efeito prático:** quem quer pedir a exclusão do índice (`privacidade.html:40`) precisa copiar o endereço à mão. No celular isso confunde.
- **Conserto proposto:** envolver o endereço em `<a href="mailto:...">`.
- **Risco de mexer:** baixo.
- **Estado:** feito (PR #8)

### 8. Páginas sem ícone declarado
- **Problema:** nenhuma página declara ícone, e o navegador pede `/favicon.ico` por conta própria.
- **Prova:** `index.html:2-5` e `privacidade.html:2-5` (o `<head>` não tem `<link rel="icon">`); a raiz não tem `favicon.ico`.
- **Efeito prático (hipótese, não medida, pelo comportamento padrão dos navegadores):** uma requisição a mais com 404 em cada primeira visita, que aparece no console. Efeito pequeno.
- **Conserto proposto:** `<link rel="icon" href="data:,">` no `<head>`, ou um `favicon.ico` na raiz.
- **Risco de mexer:** baixo.
- **Estado:** feito (PR #9)

### 9. Action da CI presa por tag, não por SHA
- **Problema:** o checkout usa a tag móvel `v4`.
- **Prova:** `.github/workflows/ci.yml:11`.
- **Efeito prático:** se a tag for movida, a CI roda outro código sem que nada mude no repositório. O risco é pequeno porque o job não tem segredo, mas a CI deixa de ser reproduzível.
- **Conserto proposto:** fixar `actions/checkout@<sha>` com a versão num comentário e deixar o Dependabot atualizar.
- **Risco de mexer:** baixo.

### 10. README repete a lista da CI e das páginas sem conferência
- **Problema:** a seção CI do README copia à mão os passos do `ci.yml` e a lista de âncoras obrigatórias. Nada confere um contra o outro. Não verificado: já divergiram uma vez (o README dizia que a CI não conferia links, depois do PR #4). O PR 13 muda o `ci.yml` e o README ao mesmo tempo (`gh pr diff 13 --name-only` -> `.github/workflows/ci.yml` e `README.md`, entre outros), sem trava que impeça o próximo de mudar só um.
- **Prova:** `README.md:27-34` (passos e âncoras escritos à mão) contra `.github/workflows/ci.yml:22` (`grep -qi "<html"`) e `.github/workflows/ci.yml:30-35` (as seis linhas `exigir`). Não verificado: se hoje as duas listas batem. A única amarração é a memória de quem edita.
- **Efeito prático:** uma âncora nova no `ci.yml` sem README, ou o inverso, deixa o README dizendo o que a CI não faz (ou calando o que ela faz). Quem decide pelo README confia numa conferência que não existe.
- **Conserto proposto:** o README remete ao `ci.yml` pelo nome do passo e lista só o que é estável (o que cada passo protege), sem repetir as âncoras. Alternativa mais cara: um passo da CI que confere que cada âncora das linhas `exigir` aparece no README.
- **Risco de mexer:** baixo. Só texto; a alternativa com passo novo pode dar falso vermelho.
- **Estado:** feito (PR #18)

### 11. Workflow sem `permissions` e sem `concurrency`
- **Problema:** o workflow não declara o que o `GITHUB_TOKEN` pode fazer nem cancela execuções repetidas do mesmo branch.
- **Prova:** `.github/workflows/ci.yml:1-9` (cabeçalho até `runs-on`). `grep -n -e permissions -e concurrency .github/workflows/ci.yml` só acha a linha 32, que é o texto `myaccount.google.com/permissions` de uma âncora, não uma chave do workflow.
- **Efeito prático:** sem `permissions:`, o token herda o padrão do repositório, que não foi consultado aqui (hipótese: se o padrão for leitura e escrita, o job tem mais poder do que precisa, embora hoje só leia arquivos). Sem `concurrency`, dois pushes seguidos no mesmo PR rodam duas CIs; o custo é pequeno, pois a CI leva segundos.
- **Conserto proposto:** `permissions: contents: read` no topo e, se quiser, `concurrency` com `cancel-in-progress` para pull request.
- **Risco de mexer:** baixo. Se um passo futuro precisar escrever, falha com erro de permissão claro.
- **Estado:** feito (PR #19)

### 12. Contato da política é de um domínio de trabalho
- **Problema:** o único contato da política, a quem o titular pede a exclusão do índice, usa um domínio de empresa (`grep -n -o -e "mailto:[^\"]*" privacidade.html` -> `44:mailto:viniciusfmo@skyventure.com.br`), e a página descreve uma ferramenta de uso pessoal e não comercial.
- **Prova:** `privacidade.html:44` (`mailto:` e texto do endereço); `privacidade.html:11` (uso pessoal e não comercial) e `privacidade.html:41` (exclusão a pedido pelo contato).
- **Efeito prático (hipótese, não verificada):** se a caixa deixar de existir ou mudar de dono, o pedido de exclusão e o contato do revisor do Google ficam sem resposta. Um revisor também pode estranhar o domínio de empresa num app declarado pessoal.
- **Conserto proposto:** confirmar que a caixa continua sob controle do desenvolvedor, ou trocar por um endereço pessoal estável. Trocar é mexer em texto de política (valem as regras do item 3 e da CI).
- **Risco de mexer:** baixo se só confirmar; médio se trocar, pelo mesmo motivo do item 3.
- **Estado:** espera decisão do Vinícius sobre se o contato atual é o que ele quer manter na política

### 13. Conferidor de tags deixa passar `<div/>` autofechado e marcação truncada
- **Problema:** o script trata `<tag/>` como já fechada para qualquer tag, mas no HTML a barra final só vale para tag vazia: `<div/>`, `<ul/>` e `<p/>` seguem abertos para o navegador (pelo padrão HTML, não medido num navegador). O script também termina sem erro quando o arquivo acaba num comentário sem `-->` ou numa tag sem `>`.
- **Prova:** `.github/scripts/conferir_html.py:33-35` (`handle_startendtag` com `pass` e o comentário `<tag/> já vem fechada`) e `.github/scripts/conferir_html.py:53-57` (`fim` só olha a pilha). Medido em 28/12/2026 com um teste descartável em `tmp/`, rodado com `pytest -q -s`: `div_autofechada` -> saída 0, `ul_autofechada` -> 0, `comentario_aberto` -> 0, `tag_truncada` -> 0. Os quatro testes de `tests/test_conferir_html.py` não cobrem nenhum desses casos. Os quatro casos agora são testes marcados `xfail(strict=True)`: `test_div_autofechada_falha`, `test_ul_autofechada_falha`, `test_comentario_sem_fim_falha` e `test_tag_truncada_no_fim_falha`; o conserto deve tirar as marcas.
- **Efeito prático:** quem escrever `<ul/>` ou `<div/>` por hábito de XML passa verde, e o navegador junta o resto da página dentro da tag. Um `-->` esquecido esconde o fim da página sem erro. Conferido em 28/12/2026: `grep -n -E -e '<[a-z]+[^>]*/>' -e '<!--' *.html` -> sem saída em `index.html` e `privacidade.html` (nenhuma tag autofechada nem comentário), então o risco é de edição futura.
- **Conserto proposto:** em `handle_startendtag`, aceitar a barra só em `VAZIOS` e dar erro "autofechada, mas não é vazia" nos outros. Em `fim`, acusar comentário ou tag sem fim (por exemplo, olhando `self.rawdata` depois de `close()`). Um teste por caso em `tests/test_conferir_html.py`.
- **Risco de mexer:** baixo. Só a CI e o teste mudam; um falso vermelho trava o merge, nunca derruba o site. Svg embutido com `<path/>` passaria a falhar se entrar numa página (`grep -n -i -e '<svg' *.html` -> sem saída em 28/12/2026: hoje não há svg).
- **Estado:** feito (PR #26)

### 14. Laço de links da CI só vê atributo entre aspas duplas
- **Problema:** o passo que confere `href` e `src` extrai os alvos com um regex que exige aspas duplas e nenhum espaço em volta do `=`. Atributo com aspa simples, sem aspas ou com espaço antes do `=` não é extraído e, portanto, não é conferido.
- **Prova:** `.github/workflows/ci.yml:44` (`grep -o -E -e '(href|src)="[^"]*"'`). Medido em 28/12/2026 sobre um arquivo descartável em `tmp/` com cinco links (aspas duplas, aspa simples, sem aspas, com espaço, `estilo.css?v=2`): `grep -o -E -e '(href|src)="[^"]*"' tmp/sonda_links.html` -> só `href="nao_existe_aspas_duplas.html"` e `href="estilo.css?v=2"`; os outros três não saem.
- **Efeito prático:** um link quebrado escrito com aspa simples passa verde, o que é a falha que o item 2 quis fechar. O mesmo regex entrega `estilo.css?v=2` inteiro ao `test -s` (`.github/workflows/ci.yml:49`), que falharia por arquivo inexistente, um falso vermelho para quem puser versão no CSS (hipótese, lida no código e não rodada na CI). As exceções de `ci.yml:46` também não cobrem `tel:` nem `//host`, que dariam falso vermelho (hipótese, não rodada).
- **Conserto proposto:** mover a conferência de links para o script Python que já existe, usando o `HTMLParser` (`attrs` já vem sem as aspas) e tirando `?` e `#` do alvo; ou, na CI, aceitar `["']` no regex. Um teste por forma de atributo.
- **Risco de mexer:** baixo a médio. Mover o laço para o Python muda o passo que protege os links do item 2; manter o `grep` e só alargar o regex é baixo. Falso vermelho trava o merge, nunca derruba o site.
- **Estado:** feito (PR #28)

### 15. Decisão e README dizem `p` e `li`, o script exige toda tag não vazia
- **Problema:** a decisão de 27/12, o README e a docstring dizem que `p` e `li` são as tags de fechamento obrigatório. O código exige o fechamento de toda tag que não está em `VAZIOS`: `td`, `tr`, `option`, `dd`, `dt` e as demais cujo fechamento o HTML também permite omitir.
- **Prova:** `.github/scripts/conferir_html.py:7` (docstring), `.github/scripts/conferir_html.py:30` (`if tag not in VAZIOS` empilha tudo), `docs/decisoes/2026-12-27-html-p-li-fechamento-obrigatorio.md:6` e `:9`, `README.md:31`. Medido em 28/12/2026 com o mesmo teste descartável: `tabela_sem_td` (uma tabela com `<table><tr>` e dois `<td>` sem `</td>`; a entrada literal está no teste descartável e não foi copiada aqui) -> saída 1 com erros `td`, `td` e `tr`; `option_sem_fechar` -> saída 1.
- **Efeito prático:** quem seguir a decisão acha que só `p` e `li` travam. Uma tabela ou lista de opções, escrita legitimamente sem `</td>` ou `</option>`, dá vermelho com a mensagem "abre e não fecha", e a decisão manda mudar o script só quando for `p` ou `li`. Conferido em 28/12/2026: `grep -n -i -e "<td" -e "<tr" -e "<option" -e "<dd" -e "<dt" *.html` -> sem saída em `index.html` e `privacidade.html`: hoje as páginas não usam essas tags.
- **Conserto proposto:** escolher entre (a) corrigir a decisão, o README e a docstring para dizer "toda tag não vazia", ou (b) criar o conjunto `OPCIONAIS` e exigir fechamento só de `p` e `li`. A (a) é só texto e combina com o script como está.
- **Risco de mexer:** baixo na (a). Na (b), o script e a decisão mudam juntos e a regra do item 13 precisa ser revista.
- **Estado:** feito (PR #25)

### 16. CI não roda o `ruff`, que o modelo de PR e a casa exigem
- **Problema:** o modelo de PR pede `ruff check .` nas provas e no item 2 da Definition of Done, mas a CI só roda o `pytest`. O `ruff` não está no `requirements-dev.txt` nem em nenhum passo; fora do modelo de PR e do `.gitignore` (`.ruff_cache/`), só os planos em `docs/planos/` o citam (`git grep -l -i -e ruff origin/main` -> `.github/pull_request_template.md`, `.gitignore` e `docs/planos/2026-12-26-leva.json`, `2026-12-27-leva.json`, `2026-12-27-leva.md`, `2026-12-28-leva.json`, `2026-12-28-leva.md`, `2026-12-31-leva.json`, `2026-12-31-leva.md`). Também não há arquivo de configuração do `ruff`: `git ls-tree -r --name-only origin/main | grep -c -e pyproject.toml -e ruff.toml` -> `0` (main em f7cdfdd, 01/01/2027).
- **Prova:** `.github/pull_request_template.md:13` e `:21` (pedem `ruff`); `.github/workflows/ci.yml:57-58` (o passo instala o `requirements-dev.txt` e roda só o `pytest`); `requirements-dev.txt:1` (`pytest==9.2.0`, nada mais). Medido em 01/01/2027: `git grep -n -i -e ruff origin/main -- .github/workflows/ci.yml requirements-dev.txt README.md | wc -l` -> `0`.
- **Efeito prático:** o lint só roda na máquina de quem abre o PR; um erro de estilo ou de import não usado em `.github/scripts/` ou `tests/` passa verde na CI. A versão do `ruff` de cada um pode divergir, e a saída colada no PR não é reproduzível.
- **Conserto proposto:** pôr `ruff==<versão>` no `requirements-dev.txt` e um passo `.venv/bin/ruff check .` depois do `pytest` no `ci.yml`. Se o `ruff` achar algo hoje, consertar no mesmo PR ou começar com um conjunto mínimo de regras em `pyproject.toml`.
- **Risco de mexer:** baixo a médio. Muda a CI (trava o merge) e pode dar falso vermelho na primeira rodada; nunca derruba o site.
- **Estado:** feito (PR #32)

### 17. Modelo de PR cita comandos que não existem neste repositório
- **Problema:** os itens 1 a 3 da Definition of Done do modelo de PR mandam rodar `python scripts/gerar_openapi.py`, `npm run tipos`, `npm test`, `npm run e2e` e `scripts/ensaio.py`. Este repositório é um site estático sem backend, sem `package.json` e sem pasta `scripts/`; o modelo parece copiado de outro projeto. Quem abre PR aqui marca o item como `n/a` ou deixa em branco, e, não verificado (é outro repositório), o executor do jarvis-hub talvez confira o corpo do PR contra esses itens.
- **Prova:** `.github/pull_request_template.md:19` (`gerar_openapi.py` e `npm run tipos`), `:21` (`npm test` e `npm run e2e`), `:23` (`scripts/ensaio.py`). Medido em 01/01/2027: `git ls-tree -r --name-only origin/main | grep -c -e package.json -e "^scripts/"` -> `0`, e `Glob` por `**/{gerar_openapi.py,ensaio.py,package.json}` e por `scripts/**` -> `No files found`. O `.github/pull_request_template.md:5` ("Rotas do backend: nenhuma") confirma que não há backend aqui.
- **Efeito prático:** três dos sete itens nunca se aplicam e geram `n/a` repetido, o que esconde o dia em que um item realmente deixar de ser cumprido. Um item `[x]` com `n/a` também não prova nada.
- **Conserto proposto:** (a) manter o modelo como está, porque o executor do jarvis-hub exige os sete itens, e só tratar os três como `n/a` de propósito; ou (b) trocar os itens 1 a 3 por comandos que existam aqui (`pytest -q`, `ruff check .`, a CI verde) e avisar o executor. A (b) mexe no contrato com o executor.
- **Risco de mexer:** médio na (b): se o executor conferir o número ou o texto dos itens, um modelo diferente pode travar todos os PRs. Nenhum na (a).
- **Estado:** espera decisão do Vinícius: o modelo de PR continua com os sete itens de hoje (com `n/a` nos três que não se aplicam a um site estático) ou ele quer que o executor do jarvis-hub passe a aceitar um modelo enxuto para este repositório?

### 18. Conferidor de links aprova `../` que sai da raiz do site
- **Problema:** o alvo é juntado à pasta do HTML sem conferir que o resultado continua dentro do repositório. Um `../fora.css` é resolvido na pasta de cima, e passa se o arquivo existir na máquina (a do revisor ou o runner da CI).
- **Prova:** `.github/scripts/conferir_links.py:37` (`os.path.join(self.pasta, alvo)`, sem limite de raiz) e `:40` (`os.path.isfile`). Medido em 02/01/2027 com o teste descartável `tmp/test_sonda_links.py::test_a_dotdot_fora_da_raiz` (`fora.css` na pasta de cima do HTML, `<link href="../fora.css">`), rodado com `pytest -q -s tmp/test_sonda_links.py` -> `a_dotdot_fora_da_raiz -> 0`. `tests/test_conferir_links.py` não tem caso com `../`.
- **Efeito prático:** falso verde: no Pages o `../` não sai da raiz do site, então o link fica quebrado na publicação, mas a CI passa se um arquivo de mesmo nome existir fora da pasta (não medido na CI, só na máquina local). As páginas ficam na raiz, e qualquer `../` delas já sai do site.
- **Conserto proposto:** passar a raiz do site (a pasta do repositório) ao `Conferidor`, resolver com `os.path.normpath` e acusar o alvo cujo caminho não começa na raiz. Um teste com `../` para arquivo existente fora da raiz, esperando saída 1.
- **Risco de mexer:** baixo. Só a CI e o teste mudam; falso vermelho trava o merge, nunca derruba o site.
- **Estado:** aberto

### 19. Nome do passo dos testes ficou velho e está em três arquivos
- **Problema:** o passo chama-se `Rodar os testes do script de tags`, mas o `pytest -q` roda os testes de todos os scripts e do README.
- **Prova:** `.github/workflows/ci.yml:44` (o nome) e `:48` (`.venv/bin/python -m pytest -q`, sem caminho). Medido em 02/01/2027: `pytest -q --collect-only | cut -d: -f1 | sort -u | tail -n 8` -> `tests/test_conferir_html.py`, `tests/test_conferir_links.py`, `tests/test_readme_ci.py`. O nome velho aparece em `README.md:33` e `README.md:38`, e em `docs/decisoes/2027-01-02-ci-pytest-em-venv.md:9` e `:19` (este é registro histórico). `tests/test_readme_ci.py` amarra os nomes do README aos do `ci.yml`.
- **Efeito prático:** quem vê o passo vermelho procura erro no script de tags, quando pode ser o teste de links ou o do README. Renomear só o `ci.yml` deixaria o `tests/test_readme_ci.py` vermelho (hipótese, lida na docstring do teste e não rodada).
- **Conserto proposto:** renomear para `Rodar os testes dos scripts` no `ci.yml:44`, no `README.md:33` e no `README.md:38` no mesmo PR. A decisão de 02/01 fica como está, por ser registro.
- **Risco de mexer:** baixo. Se um dos três lugares ficar para trás, o teste do README acusa.
- **Estado:** aberto

### 20. Conferidor de links acusa alvo absoluto (`/estilo.css`) como quebrado
- **Problema:** `os.path.join(pasta, "/estilo.css")` devolve `/estilo.css`, a raiz do disco, e não a raiz do site.
- **Prova:** `.github/scripts/conferir_links.py:37`. Medido em 02/01/2027 com `tmp/test_sonda_links.py::test_e_absoluto` (`existe.css` ao lado do HTML, `<link href="/existe.css">`), rodado com `pytest -q -s tmp/test_sonda_links.py` -> `x.html:3: link quebrado: /existe.css` e `e_absoluto -> 1`.
- **Efeito prático:** falso vermelho para quem escrever `/estilo.css` (no Windows o caminho vira a raiz do drive). Não verificado: se em produção o `/estilo.css` funcionaria, pois numa URL de projeto do Pages (`usuario.github.io/repo/`) a barra inicial aponta para a raiz do domínio, e então o vermelho acertaria por acaso. A decisão de aceitar ou proibir o alvo absoluto é do Vinícius, que sabe a URL cadastrada.
- **Conserto proposto:** ou tratar o alvo que começa com `/` como erro com mensagem própria ("alvo absoluto; use caminho relativo"), ou resolvê-lo a partir da raiz do site. Um teste para o caminho escolhido.
- **Risco de mexer:** baixo.
- **Estado:** espera decisão do Vinícius: o site deve aceitar alvo absoluto (`/estilo.css`), dado como a URL cadastrada é de projeto ou de domínio próprio, ou proibir e exigir caminho relativo?

### 21. Conferidor de links não decodifica `%20`
- **Problema:** o alvo vai para o disco como está; `com%20espaco.css` procura um arquivo com `%20` no nome, e o navegador pediria `com espaco.css`.
- **Prova:** `.github/scripts/conferir_links.py:36-37` (corta `?` e `#`, não chama `urllib.parse.unquote`). Medido em 02/01/2027 com `tmp/test_sonda_links.py::test_c_escape` (arquivo `com espaco.css` existe, `<link href="com%20espaco.css">`), rodado com `pytest -q -s tmp/test_sonda_links.py` -> `x.html:3: link quebrado: com%20espaco.css` e `c_escape -> 1`.
- **Efeito prático:** falso vermelho para arquivo com espaço ou acento escapado. Hoje nenhum alvo tem escape (`grep -n -o -e "href=\"[^\"]*\"" -e "src=\"[^\"]*\"" index.html privacidade.html` -> nada com `%`).
- **Conserto proposto:** aplicar `urllib.parse.unquote` ao alvo, depois de cortar `?` e `#`. Um teste com `%20`.
- **Risco de mexer:** baixo. O `unquote` pode deixar passar `%2e%2e/`, que o item 18 cobre se a conferência de raiz vier depois do `unquote`.
- **Estado:** aberto

### 22. Conferidor de links acusa link para pasta (`docs/`)
- **Problema:** só `os.path.isfile` vale; uma pasta é acusada, embora o Pages sirva o `index.html` dela.
- **Prova:** `.github/scripts/conferir_links.py:40`. Medido em 02/01/2027 com `tmp/test_sonda_links.py::test_b_pasta` (`docs/index.html` existe, `<a href="docs/">`), rodado com `pytest -q -s tmp/test_sonda_links.py` -> `x.html:3: link quebrado: docs/` e `b_pasta -> 1`. Hoje `docs/` não tem `index.html` (`git ls-tree -r --name-only origin/main` lista só `docs/decisoes/`, `docs/planos/` e `docs/divida.md`), então um link para `docs/` estaria de fato quebrado no Pages.
- **Efeito prático:** falso vermelho só para pasta que tenha `index.html`. Um vermelho a favor da segurança para as demais. O efeito é pequeno.
- **Conserto proposto:** se o alvo for pasta, exigir `index.html` dentro dela e não vazio. Um teste com e outro sem `index.html`.
- **Risco de mexer:** baixo.
- **Estado:** aberto

### 23. Conferidor de links acusa `javascript:` e outros esquemas
- **Problema:** `IGNORADOS` lista só `http:`, `https:`, `mailto:`, `tel:`, `data:`, `//` e `#`. Qualquer outro esquema (`javascript:`, `sms:`, `ftp:`, `blob:`) é tratado como arquivo local.
- **Prova:** `.github/scripts/conferir_links.py:18` (a lista) e `:34`. Medido em 02/01/2027 com `tmp/test_sonda_links.py::test_d_javascript` (`<a href="javascript:void(0)">`), rodado com `pytest -q -s tmp/test_sonda_links.py` -> `x.html:3: link quebrado: javascript:void(0)` e `d_javascript -> 1`. Os outros esquemas além do `javascript:` não foram medidos; seguem a mesma linha do código.
- **Efeito prático:** falso vermelho para um link que não é arquivo. Nenhum no site hoje. Nota: a política do Google para a página não pede `javascript:`, então o vermelho pode até ser desejável; a decisão é de quem mexe.
- **Conserto proposto:** ignorar qualquer alvo que case `^[a-zA-Z][a-zA-Z0-9+.-]*:` (esquema), no lugar da lista fixa, ou manter a lista e documentar que esquema novo dá vermelho de propósito. Um teste para `sms:` ou `javascript:`.
- **Risco de mexer:** baixo. Ignorar todo esquema tira o aviso de erro de digitação como `htp:`.
- **Estado:** aberto
