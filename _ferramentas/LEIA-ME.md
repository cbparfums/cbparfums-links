# Ferramentas da C&B Parfums

Pasta com underline: o GitHub Pages não publica. É a fonte do site cbparfumss.com.br.

- `site/build.py` — dados de todos os perfumes (links, vendedores, OFERTAS, OCULTOS, INSPIRADO, LEMBRA...) e o HTML do site antigo.
- `site/precos.json` — preço de cada link na última conferência (de, por, parcelas, vendedor, observações, data).
- `site/historico.json` — todas as conferências, para o histórico de preços.
- `registrar_precos.py` — lê os textos extraídos do Mercado Livre e atualiza precos.json e historico.json.
- `novo_site/gerar.py` — site novo (premium): home, catálogo, ofertas, categorias, seleções, página de cada perfume, teste "Descubra seu perfume", sobre, privacidade, termos, sitemap. `--previa` publica em /novo/.
- `atualizar_site.py` — publica o que estiver valendo: se existir `novo_site/NO_AR`, gera o site novo na raiz; senão gera o site antigo e atualiza a prévia /novo/.
- `listar_links.py` — gera `links.json` com todos os links de compra ([nome, tamanho, url]).
- `canal.py` + `canal_base.py` — imagens de oferta 1080x1080 para o canal do WhatsApp.
- `oferta_do_dia.py` + `canal_historico.json` — escolhe a oferta do dia (só loja oficial, 20% ou mais, sem repetir em 45 dias), gera a imagem e o texto. Uso no topo do arquivo.
- `conferir_links.js` — confere todos os meli.la em cerca de 1 minuto, no Chrome.

## Conferência de preços
**Use o Chrome (extensão Claude in Chrome) com `conferir_links.js`, numa aba de www.mercadolivre.com.br/ajuda.** O navegador embutido recebe erro 403 do Mercado Livre desde 29/12/2026. O passo 2 abaixo é o jeito antigo, um link por vez; os outros passos continuam valendo.
1. `python3 _ferramentas/listar_links.py`
2. No navegador embutido, para cada url: navegar e rodar este JS (o meli.la abre o perfil social do afiliado com o produto em destaque):
   `(()=>{const t=document.querySelector('main')?.innerText||'';const a=t.indexOf('Seguir');const b=t.indexOf('Ir para produto');return t.slice(a+6,b).replace(/\s+/g,' ').replace(/Classifica.*$/,'').trim()})()`
   Se a página abrir em /lists (lista do afiliado) em vez do produto, o link está quebrado: salve o texto mesmo assim.
3. Salve os textos num JSON `{url: texto}` (ex.: /tmp/brutos.json) e rode
   `python3 _ferramentas/registrar_precos.py /tmp/brutos.json AAAA-MM-DDTHH:MM` (data e hora de Brasília da conferência).
   Ele mostra os links com problema e os maiores descontos.
4. Em `site/build.py`: refaça OFERTAS (só desconto sem cupom e sem Pix, mínimo 20%, maior desconto entre os tamanhos; use a saída do passo 3), atualize OCULTOS (anúncio pausado ou link quebrado entra; o que voltou sai) e a data da nota "Descontos conferidos em DD/MM". O site novo calcula as ofertas sozinho a partir de precos.json.
5. `python3 _ferramentas/atualizar_site.py`, confira, faça commit e push na branch main.

## Site novo
- Regras: só é "oferta" o desconto de 20% ou mais sem cupom/Pix; preço com cupom aparece à parte; link pausado/quebrado some do site.
- Família olfativa e intensidade são derivadas das notas e da concentração (`familias()`, `PRINCIPAL`, `intensidade()` em gerar.py). Nunca inventar fixação, projeção, avaliações ou depoimentos.
- Google Analytics 4: preencha `GA_ID` em gerar.py. O site já envia o evento `clique_oferta` em cada clique de oferta e `quiz_concluido` no teste.
- Backup do site antigo: branch `backup-site-antigo` (commit 5efc3f7).

## Conversão e medição (02/12/2026)
- Clube de Ofertas VIP (WhatsApp): CTAs na home, listas, páginas de perfume, comparações, teste e barra fixa no celular. Todo link tem `data-wpp="<origem>"`.
- Eventos GA4 (só com consentimento de cookies, LGPD): `clique_oferta` (perfume, tamanho, loja, preco, origem, navegador_app), `entrada_clube_vip` (origem, pagina), `quiz_concluido`, `filtro_usado`. Dimensões personalizadas criadas no GA4: Perfume, Loja, Origem do clique. Marcar `clique_oferta` e `entrada_clube_vip` como eventos principais quando aparecerem no GA4.
- Páginas novas: perfumes-ate-200/300/500, comparar/ (pares em `PARES` no gerar.py).
- Links para a bio (origem do tráfego no GA4): https://cbparfumss.com.br/?utm_source=instagram&utm_medium=bio e https://cbparfumss.com.br/?utm_source=tiktok&utm_medium=bio
- Backups: branches `backup-site-antigo` e `backup-site-premium-v1`.

## Versão 3 (23/12/2026) — no ar desde 23/12/2026, aprovada pelo Caio
- Fonte: `novo_site/`. Para uma próxima versão, criar `novo_site_v2/` e rodar com `--previa`. Backup do site anterior: branch `backup-2026-12-23`.
- Banner Liquid Brun em AVIF/WebP (`hero-*`), fontes locais (`static/fonts`), catálogo com 24 por vez.
- Histórico: `historico.json` (só conferências reais; `"cond": true` = preço com cupom, o gráfico usa o preço sem cupom).
- `lista.js` + `assets/catalogo.json`: favoritos, preços desejados e comparador de até 3. Tudo em localStorage: `cb_favoritos`, `cb_comparar`, `cb_desejados`.
- Perfume sem link funcionando sai do catálogo, mas a página continua no ar com aviso (`pg_fora`).
- Eventos GA4 novos: `clique_oferta` (perfume, marca, tamanho, loja, site, preco, desconto, origem, posicao, pagina), `favoritou`, `comparar_adicionou`, `comparou`, `preco_desejado`. Só são enviados depois do "Aceitar" cookies.
- Preços da Amazon são vistos à mão (o navegador do Claude não abre a Amazon): com mais de 5 dias, o card mostra a data e o perfume não vai para a vitrine da home.

## Links que não "sorteiam" vendedor (30/12/2026)
- Página de catálogo (`/p/MLB...`) é dividida entre vários vendedores: o Mercado Livre escolhe um para cada pessoa e o preço muda junto. Mesmo gerando o link com `?pdp_filters=item_id:...` ele perde o vendedor.
- Só o anúncio próprio (`/up/MLBU...`) trava o vendedor. Sempre gerar o link a partir dele: abrir a página, conferir loja (oficial, ou +5 mil vendas com "NF-e verificada"; nunca SEMIKE), clicar em Compartilhar e copiar o meli.la.
- Testar todo link novo: se cair em `/social/.../lists`, o anúncio está pausado ou o link nasceu quebrado.
- Conferência rápida de todos os links (Chrome, numa aba de www.mercadolivre.com.br): abrir cada meli.la num iframe, ler o card em destaque e o destino do botão "Ir para produto" (`/up/` = travado; `/p/` sem `pdp_filters` = pode trocar) e comparar com `assets/catalogo.json`. Leva cerca de 1 minuto para 183 links.
- 30/12, 23h55: 198 links conferidos no site do ar, todos com preço e vendedor batendo. A Amazon não abre no navegador do Claude: preço de lá só com o Caio olhando. Preço com mais de 5 dias não vira o principal nem disputa "mais barato".

## Versão 4 (no ar desde 31/12/2026, aprovada pelo Caio)
- Backup do site anterior: branch `backup-2026-12-31`. O arquivo `novo_site/V4_NO_AR` liga a versão 4 no site oficial; `/novo/` só redireciona.
- `v4/links.json` agora só guarda "solto" (anúncio de catálogo). Troca de link é direto em `site/build.py` ou `site/amazon_novos.py` + `site/precos.json` + `site/links_trocados.json`.
- Fotos (31/12): 142 frascos sem fundo em `v4/frascos/`, conferidos um a um com a galeria do anúncio que o link abre. Foto nova: `https://http2.mlstatic.com/D_NQ_NP_2X_<id>-F.webp` (id da galeria do anúncio, até 1200 px, pelo navegador embutido).
- **Sempre olhar a foto do anúncio, não só o título**: o link do Eclaire (Sieno) vendia o Eclaire Pistache com o mesmo nome. Trocado pela Lipx em 31/12.
- Vendedor aceito: loja oficial, ou NF-e verificada com +5 mil vendas (regra do Caio desde 31/12). Nunca SEMIKE.
- `listar_links.py` agora inclui os perfumes de `amazon_novos.py` que têm link do Mercado Livre (antes 10 links ficavam fora da conferência).
- Gerar a prévia: `python3 _ferramentas/novo_site/gerar.py --previa --v4` (vai para /novo/, fora do Google). O site oficial não muda.
- `novo_site/dentro.py` (Ver por dentro, É pra você, pirâmide, títulos e descrições do Google, letra mínima de 14 px), `novo_site/v4/` (142 frascos 600x720 sem fundo, ingredientes, css, js) e `novo_site/v4/links.json` (links novos esperando o ok).
- Perfume novo: precisa da pirâmide em `notas/pir1.txt` ou `pir2.txt` (Fragrantica) e do frasco sem fundo em `v4/frascos/<slug>.webp`; sem isso a página sai no modelo antigo.
- **Achar o anúncio travado de uma loja oficial (31/12/2026):** abrir `https://lista.mercadolivre.com.br/loja/<nome-da-loja>/` no Chrome (não pede "não sou robô"; ex.: wathiq-parfums, lipx, klassey, azzaro, lancome), pegar o item, abrir `/p/MLB...?pdp_filters=item_id:MLB...`, ler `user_product_id` (MLBU...) no HTML e abrir `/perfume/up/MLBU...`: essa página é só daquela loja e o Compartilhar gera o link travado. Se a página cair na busca, o produto só existe no catálogo e o vendedor pode mudar.
- Ganho por link: na página do produto, logado, aparece "GANHOS 16%" ou "GANHOS EXTRAS 20 a 24%". Em 31/12, 30 links pagavam extra.
