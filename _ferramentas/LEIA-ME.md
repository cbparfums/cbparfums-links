# Ferramentas da C&B Parfums

Pasta com underline: o GitHub Pages não publica. É a fonte do site cbparfumss.com.br.

- `site/build.py` — dados de todos os perfumes (links, vendedores, OFERTAS, OCULTOS, INSPIRADO...) e o HTML.
- `atualizar_site.py` — roda o build e grava `index.html` na raiz do repositório.
- `listar_links.py` — gera `links.json` com todos os links de compra ([nome, tamanho, url]).
- `canal.py` + `canal_base.py` — imagens de oferta 1080x1080 para o canal do WhatsApp.

## Conferência de preços (como foi feita em 01/12/2026)
1. `python3 _ferramentas/listar_links.py`
2. No navegador embutido, para cada url: navegar e rodar este JS (o meli.la abre o perfil social do afiliado com o produto em destaque):
   `(()=>{const t=document.querySelector('main')?.innerText||'';const a=t.indexOf('Seguir');const b=t.indexOf('Ir para produto');return t.slice(a+6,b).replace(/\s+/g,' ').replace(/Classifica.*$/,'').trim()})()`
   Saída típica: "Nome do produto Por VENDEDOR R$ de R$ por NN% OFF ...". "Anúncio pausado" = fora de estoque. Se abrir a página /lists em vez do produto, o link está quebrado.
3. Regras de OFERTAS: só desconto que vale sem cupom e sem Pix, mínimo 20%; o número por perfume é o maior desconto entre os tamanhos.
4. Perfume pausado ou com link quebrado vai para `OCULTOS`; se voltou, sai de `OCULTOS`.
5. Atualizar a data da nota "Descontos conferidos em DD/MM" no build.py.
6. `python3 _ferramentas/atualizar_site.py`, commit e push na branch main.
