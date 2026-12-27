# Dívida técnica: agenda-espelho-site

**O que vale a pena agora:** (1) item 1: a política descreve escopos e comportamento de um backend que vive em outro repositório, sem nada que obrigue as duas coisas a mudarem juntas. A política deixa de valer sem ninguém perceber e a verificação do app no Google pode cair. (2) item 2: a CI só confere que o arquivo existe e tem `<html`. Um link quebrado ou uma seção obrigatória apagada passam verde. (3) item 3: dois trechos da política são ambíguos ("não lê descrições para copiá-las", "podem ser apagadas"), e é isso que um revisor do Google lê. A redação é do Vinícius (espera decisão).

Escopo da revisão: os três arquivos versionados na main (`index.html`, `privacidade.html`, `.github/workflows/ci.yml`), no commit 047a81a. É um site estático de duas páginas, sem backend neste repositório. Não há gargalo de desempenho que valha registrar: a CI faz um único laço de `test`/`grep`. Medido com `gh run list --limit 3` em 25/12/2026: o job `ci` levou 11 s na main e 6 s no PR, e o `pages build and deployment` levou 37 s. O item 8 é a única leitura desnecessária, e é menor.

| Ordem | Item | Categoria | Tamanho | Risco | Estado |
|---|---|---|---|---|---|
| 1 | Política acoplada ao backend sem amarração | arquitetura | M | baixo | espera decisão |
| 2 | CI não confere links nem as seções obrigatórias | confiabilidade | P | baixo | feito (PR #4) |
| 3 | Trechos ambíguos na política | uso | P | médio | espera decisão |
| 4 | Lista de páginas fixa na CI | confiabilidade | P | baixo | feito (PR #7) |
| 5 | `<head>` e CSS copiados nas duas páginas | arquitetura | P | baixo | feito (PR #6) |
| 6 | Nenhum registro de como o site é publicado | uso | P | baixo | feito (PR #5) |
| 7 | Contato em texto puro, sem link | uso | P | baixo | feito (PR #8) |
| 8 | Páginas sem ícone declarado | gargalo | P | baixo | feito (PR #9) |
| 9 | Action da CI presa por tag, não por SHA | confiabilidade | P | baixo | aberto |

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
- **Risco de mexer:** médio, porque é texto com efeito legal e de verificação. Espera decisão do Vinícius sobre a redação.
- **Estado:** espera decisão (proposta de redação no PR #11; vira "feito" só depois do merge)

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
