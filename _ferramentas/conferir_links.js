// Conferência rápida de links meli.la, para rodar no Chrome (javascript_tool) numa aba de www.mercadolivre.com.br.
// O navegador embutido recebe erro 403 do Mercado Livre: usar o Chrome do Caio (extensão Claude in Chrome).
// 1) cole este arquivo inteiro na aba; 2) rode: await conferir(['28MsgWG', '2DzmBB9'])  (só o código do link, até ~200 por vez, 5 em paralelo)
// Resposta por link: [código, texto do card em destaque, destino do botão]. Destino "/up/" = vendedor travado; "LISTA" = link quebrado ou anúncio pausado.
window.lerLink = (codigo) => new Promise((ok) => {
  const f = document.createElement('iframe');
  f.style.cssText = 'position:fixed;left:-3000px;top:0;width:1200px;height:900px';
  f.src = 'https://meli.la/' + codigo;
  const t0 = Date.now();
  const fim = (r) => { clearInterval(i); f.remove(); ok(r); };
  const i = setInterval(() => {
    try {
      const d = f.contentDocument, u = f.contentWindow.location.pathname;
      const m = d && d.querySelector('main');
      const b = m && [...m.querySelectorAll('a')].find((a) => /Ir para produto/.test(a.innerText));
      if (b) {
        const t = m.innerText.replace(/^[\s\S]*?\bSegui(r|ndo)\b/, ''), z = t.indexOf('Ir para produto');
        const h = new URL(b.href);
        return fim([codigo, t.slice(0, z).replace(/\s+/g, ' ').trim(), h.pathname + (/pdp_filters=([^&]+)/.exec(h.search + h.hash) || [''])[0]]);
      }
      if (/\/lists/.test(u) && Date.now() - t0 > 6000) return fim([codigo, 'QUEBRADO', 'LISTA']);
    } catch (e) { /* ainda redirecionando */ }
    if (Date.now() - t0 > 20000) fim([codigo, 'SEM RESPOSTA', '']);
  }, 300);
  document.body.appendChild(f);
});
window.conferir = async (codigos, n = 5) => {
  const fila = [...codigos], out = [];
  await Promise.all(Array.from({ length: n }, async () => { while (fila.length) out.push(await lerLink(fila.shift())); }));
  window.ultimaConferencia = out;
  return out.map((x) => x.join(' | ')).join('\n');
};
// Compara com o site: conferirSite() roda tudo; depois, diferencas() lista só o que mudou (preço fora do Pix, igual ao site).
// Espere em chamadas separadas de até 40 s (o Chrome corta depois disso): veja ultimaConferencia.length.
const num = (s) => parseFloat(s.replace(/[.\s]/g, '').replace(',', '.'));
window.precoDe = (t) => {
  const pix = /no Pix[^R]*ou R\$\s*([\d.]+(?:\s*,\s*\d{2})?)/.exec(t);
  const v = [...t.split(/\d+x\s*R\$/)[0].matchAll(/R\$\s*([\d.]+(?:\s*,\s*\d{2})?)/g)].map((m) => num(m[1]));
  return pix ? num(pix[1]) : /% OFF/.test(t) && v.length > 1 ? v[1] : v[0];
};
window.conferirSite = async () => {
  const cat = await fetch('https://cbparfumss.com.br/assets/catalogo.json?x=' + Date.now()).then((r) => r.json());
  window.site = {}; cat.forEach((p) => p.o.forEach((o) => { if (o.l === 'ml') site[o.u.split('/').pop()] = [p.n, o.t, o.r, o.v]; }));
  window.ultimaConferencia = []; const fila = Object.keys(site);
  Array.from({ length: 5 }, async () => { while (fila.length) ultimaConferencia.push(await lerLink(fila.shift())); });
  return fila.length;
};
window.diferencas = () => ultimaConferencia.filter(([c, t]) => !(Math.abs(precoDe(t) - site[c][2]) < 0.02)).map(([c, t]) => c + ' | ' + site[c].join(' | ') + ' | agora: ' + t.slice(0, 160));
'pronto';
