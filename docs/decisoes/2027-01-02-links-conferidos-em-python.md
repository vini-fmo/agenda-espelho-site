# Decisão: links internos conferidos por conferir_links.py, em Python

Data: 2027-01-02 (registro tardio; a mudança entrou no PR #28, commits a6d3cf7 e 0aa4387, de 01/01/2027)

## Contexto
O item 14 de `docs/divida.md` apontava que o laço de shell da CI só extraía atributos entre aspas duplas. O PR #28 trocou o laço por `python3 .github/scripts/conferir_links.py *.html` e não registrou decisão; este arquivo corrige isso. Os testes ficam em `tests/test_conferir_links.py`.

## Decisão
O script lê todo `href` e `src` com `HTMLParser` (biblioteca padrão) e confere cada alvo assim:

1. **Formas do atributo.** Aspas duplas, aspas simples, sem aspas e espaço em volta do `=` são lidos. Quebrado em qualquer forma dá saída 1 e a mensagem `arquivo:linha: link quebrado: <alvo>`. Testes: `test_aspas_duplas_quebrado_falha`, `test_aspa_simples_quebrado_falha`, `test_sem_aspas_quebrado_falha`, `test_espaco_em_volta_do_igual_quebrado_falha`, `test_src_quebrado_falha`.
2. **Lista IGNORADOS.** Hoje: `http:`, `https:`, `mailto:`, `tel:`, `data:`, `//` e `#`. Alvo que começa com um deles não é conferido e passa. Testes: `test_ancora_passa` (`#`) e `test_tel_e_barra_dupla_passam` (`tel:` e `//`). `http:`, `https:`, `mailto:` e `data:` estão no código sem teste próprio: hipótese. A comparação ignora maiúsculas (`.lower()`) e tira espaços das pontas do valor: hipótese, sem teste.
3. **Corte no `?` e no `#`.** O alvo é cortado no primeiro `?` ou `#` antes de conferir. `existe.css?v=2` passa se `existe.css` existe (`test_versao_no_css_existente_passa`). `?v=2` sozinho fica com alvo vazio e falha (`test_href_so_com_query_falha`). Alvo com `#` no meio (`pagina.html#topo`) passa se `pagina.html` existe: hipótese, sem teste.
4. **Resolução pela pasta do HTML.** O alvo é resolvido a partir da pasta do arquivo HTML, não do diretório onde o comando roda. Hipótese: nenhum teste muda o diretório de trabalho; todos usam `tmp_path` com o HTML dentro dele, o que só mostra que o caminho é relativo ao arquivo nesse caso simples. Alvo começando com `/` (absoluto) deixa de ser relativo ao HTML: hipótese.
5. **Arquivo não vazio.** O alvo tem de existir e ter tamanho maior que zero. Teste: `test_arquivo_vazio_falha`. Alvo que é pasta falha, por `os.path.isfile`: hipótese, sem teste.
6. **Alvo vazio é erro.** `href=""` falha (`test_href_vazio_falha`).
7. **Sem argumento** o script sai com 2 (`test_sem_argumento_devolve_2`).
8. **Páginas do site.** `index.html` e `privacidade.html` passam hoje (`test_paginas_do_site_passam`); esse teste depende do conteúdo atual das páginas.

## Consequência
- Passa: alvo existente e não vazio, âncora `#...`, URL externa, `mailto:`, `tel:`, `data:`, `//...`, alvo com `?v=2` cujo arquivo existe.
- Fica vermelho: alvo inexistente, arquivo vazio, `href` vazio, `href` só com `?...`, em qualquer das quatro formas de escrever o atributo.
- Acrescentar uma exceção nova é editar `IGNORADOS` em `.github/scripts/conferir_links.py` e o teste correspondente.
- Link externo quebrado não é detectado (por desenho: estão em IGNORADOS).
- Falso vermelho trava o merge, não derruba o site (corpo do PR #28).

## Como voltar
`git revert` do merge do PR #28: o passo volta ao laço de shell e o item 14 de `docs/divida.md` volta a aberto. Atenção: o laço antigo só via aspas duplas.
