/* Descubra seu perfume ideal — recomendação feita no navegador, com os dados do site. */
(function () {
  "use strict";
  var root = document.getElementById("quiz");
  if (!root) return;
  var P = JSON.parse(document.getElementById("quiz-dados").textContent);
  var FAM = JSON.parse(document.getElementById("quiz-familias").textContent);
  var REFS = JSON.parse(document.getElementById("quiz-refs").textContent);

  var steps = [
    { k: "genero", t: "Para quem é o perfume?", d: "", two: true, opts: [
      ["masculino", "Masculino", ""], ["feminino", "Feminino", ""], ["todos", "Tanto faz", "Mostro todos os estilos"]] },
    { k: "estilo", t: "Que tipo de perfume você procura?", d: "", two: true, opts: [
      ["importados", "Importado de grife", "Dior, Carolina Herrera, Paco Rabanne..."], ["arabes", "Árabe", "Fixação alta e preço menor"],
      ["parecido", "Parecido com um famoso", "O cheiro de um perfume caro, pagando menos"], ["todos", "Tanto faz", "Quero o que combinar mais"]] },
    { k: "familias", multi: 3, t: "Que tipo de cheiro te atrai?", d: "Escolha até três.", two: true,
      opts: FAM.map(function (f) { return [f[0], f[1], f[2]]; }) },
    { k: "ocasiao", multi: 2, t: "Quando você vai usar mais?", d: "Escolha até duas.", two: true, opts: [
      ["dia", "Dia a dia", "Agradável de perto, sem exagero"], ["trabalho", "Trabalho", "Discreto e elegante"],
      ["encontros", "Encontros e noite", "Para marcar presença"], ["festas", "Festas e eventos", "Ocasiões especiais"],
      ["calor", "Calor, praia e academia", "Frescor acima de tudo"]] },
    { k: "clima", t: "Em que clima?", d: "", two: true, opts: [
      ["verao", "Calor", ""], ["inverno", "Frio", ""], ["ano", "O ano todo", ""]] },
    { k: "intensidade", t: "Que intensidade você prefere?", d: "Estimada pela concentração do perfume (Eau de Toilette, Eau de Parfum, Parfum).", opts: [
      ["leve", "Leve e discreto", "Eau de Toilette e similares"], ["media", "Equilibrado", "Eau de Parfum"], ["forte", "Marcante", "Parfum, Intense, Elixir, Extrait"]] },
    { k: "orcamento", t: "Quanto quer investir?", d: "Pelo menor preço que conferimos no Mercado Livre.", two: true, opts: [
      ["0-250", "Até R$ 250", ""], ["0-350", "Até R$ 350", ""], ["0-500", "Até R$ 500", ""], ["0-600", "Até R$ 600", ""], ["0-99999", "Sem limite", ""]] },
    { k: "refs", multi: 4, optional: true, t: "Gosta do cheiro de algum destes?", d: "Opcional. Marque só os que você gosta, e mostramos os parecidos.", two: true,
      opts: REFS.map(function (r) { return [r[0], r[1], r[2]]; }) }
  ];
  var ans = {}, i = 0, primeira = true;
  var g0 = new URLSearchParams(location.search).get("genero");  // veio da home com a 1ª resposta
  if (["masculino", "feminino", "todos"].indexOf(g0) > -1) { ans.genero = g0; i = 1; }
  var bar = root.querySelector(".q-progress i"), box = root.querySelector("#q-box");

  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }

  function render() {
    bar.style.width = (i / steps.length * 100) + "%";
    box.innerHTML = "";
    if (i >= steps.length) return result();
    var s = steps[i], wrap = el("div", "q-step");
    wrap.appendChild(el("p", "eyebrow", "Pergunta " + (i + 1) + " de " + steps.length));
    var h = el("h2", null, s.t); h.tabIndex = -1; wrap.appendChild(h);
    if (s.d) wrap.appendChild(el("p", "lead", s.d));
    var opts = el("div", "q-opts" + (s.two ? " two" : ""));
    var cur = ans[s.k] || (s.multi ? [] : "");
    var lista = s.k === "refs" ? s.opts.filter(function (o) {  // só referências que tenham perfume para o gênero escolhido
      return P.some(function (p) { return p.refs.indexOf(o[0]) > -1 && okGenero(p); });
    }) : s.opts;
    lista.forEach(function (o) {
      var b = el("button", "q-opt"); b.type = "button";
      b.appendChild(el("strong", null, o[1])); if (o[2]) b.appendChild(el("span", null, o[2]));
      var on = s.multi ? cur.indexOf(o[0]) > -1 : cur === o[0];
      b.setAttribute("aria-pressed", String(on));
      b.addEventListener("click", function () {
        if (s.multi) {
          var a = ans[s.k] || [], j = a.indexOf(o[0]);
          if (j > -1) a.splice(j, 1); else if (a.length < s.multi) a.push(o[0]);
          ans[s.k] = a; render();
        } else { ans[s.k] = o[0]; i++; render(); }
      });
      opts.appendChild(b);
    });
    wrap.appendChild(opts);
    var nav = el("div", "q-nav");
    var back = el("button", "btn btn-ghost", "Voltar"); back.type = "button"; back.disabled = i === 0;
    back.addEventListener("click", function () { i = Math.max(0, i - 1); render(); });
    nav.appendChild(back);
    if (s.multi) {
      var n = (ans[s.k] || []).length;
      var go = el("button", "btn btn-ink", n || s.optional ? (n ? "Continuar" : "Pular") : "Escolha ao menos um");
      go.type = "button"; go.disabled = !n && !s.optional;
      go.addEventListener("click", function () { i++; render(); });
      nav.appendChild(go);
    }
    wrap.appendChild(nav);
    box.appendChild(wrap);
    if (!primeira) {
      h.focus({ preventScroll: true });
      root.scrollIntoView({ block: "start", behavior: "smooth" });
    }
    primeira = false;
  }

  function brl(v) { return "R$ " + v.toLocaleString("pt-BR", { minimumFractionDigits: v % 1 ? 2 : 0, maximumFractionDigits: 2 }); }

  function okGenero(p) {
    var g = ans.genero;
    return !g || g === "todos" || p.genero === g || p.genero === "compartilhavel" || p.unissex;
  }

  function score(p) {
    var s = 0, why = [];
    if (!okGenero(p)) return null;
    var r = (ans.orcamento || "0-99999").split("-"), lo = +r[0], hi = +r[1];
    if (p.preco && (p.preco > hi)) return null;
    if (p.preco && p.preco >= lo) { s += 1 + (hi < 99999 ? p.preco / hi * .5 : 0); if (hi < 99999) why.push("Cabe no orçamento: " + brl(p.preco) + " no Mercado Livre"); }
    if (!p.preco && hi < 99999) s -= 2;
    var fm = (ans.familias || []).filter(function (f) { return p.familias.indexOf(f) > -1; });
    if (fm.length) {
      s += 3 * fm.length + (fm.indexOf(p.familias[0]) > -1 ? 1 : 0);
      why.push("Família " + fm.map(function (f) { return FAM.filter(function (x) { return x[0] === f; })[0][1].toLowerCase(); }).join(" e ") + ": " + p.notas.toLowerCase());
    }
    var oc = (ans.ocasiao || []).filter(function (o) { return p.ocasioes.indexOf(o) > -1; });
    if (oc.length) { s += 2 * oc.length; why.push("Indicado para " + p.ocasiaoTxt.toLowerCase()); }
    if (ans.estilo && ans.estilo !== "todos") {
      var ok = ans.estilo === "parecido" ? !!p.lembra : p.cats.indexOf(ans.estilo) > -1;
      if (ok) s += 2.5; else s -= 1;
    }
    if (ans.clima) {
      if (ans.clima === "ano" || p.estacoes.indexOf(ans.clima) > -1) s += 1.5;
      else if (p.estacoes.length === 1 && p.estacoes[0] !== ans.clima) s -= 1.5;
    }
    if (ans.intensidade) {
      if (p.intensidade === ans.intensidade) { s += 1.5; why.push("Intensidade " + { leve: "leve", media: "equilibrada", forte: "marcante" }[p.intensidade] + " (" + p.tipo + ")"); }
      else if (Math.abs(["leve", "media", "forte"].indexOf(p.intensidade) - ["leve", "media", "forte"].indexOf(ans.intensidade)) === 2) s -= 1;
    }
    var rf = (ans.refs || []).filter(function (x) { return p.refs.indexOf(x) > -1; });
    if (rf.length) { s += 5; why.push(p.lembra || "Parecido com o que você gosta"); }
    if (p.pct >= 20) { s += .5; why.push(p.pct + "% OFF na última conferência"); }
    return { p: p, s: s, why: why.slice(0, 4) };
  }

  function result() {
    bar.style.width = "100%";
    var all = P.map(score).filter(Boolean).sort(function (a, b) { return b.s - a.s || b.p.pct - a.p.pct; });  // empate: maior desconto primeiro
    // não repete a mesma linha (ex.: três Asad) no topo; os repetidos vão para o fim
    var seen = {}, top = [], rest = [];
    all.forEach(function (r) { if (seen[r.p.linha]) rest.push(r); else { seen[r.p.linha] = 1; top.push(r); } });
    var list = top.concat(rest), shown = 5;  // só os 5 que mais combinam (Caio 05/12)
    var wrap = el("div", "q-step");
    wrap.appendChild(el("p", "eyebrow", "Sua seleção"));
    var h = el("h2", null, list.length ? "Perfumes que combinam com você" : "Nenhum perfume com esse filtro"); h.tabIndex = -1; wrap.appendChild(h);
    wrap.appendChild(el("p", "lead", list.length ? "Ordenados pelo que mais combina com as suas respostas. Os preços são da última conferência e podem mudar." :
      "Tente aumentar o orçamento ou escolher outra opção para quem é o perfume."));
    var grid = el("div", "grid"); grid.style.marginTop = "22px";
    function cardOf(r) {
      var p = r.p, c = el("article", "card");
      var a = el("a", "card-img"); a.href = p.url;
      var img = el("img"); img.src = p.img; img.alt = "Frasco do " + p.nome; img.width = 300; img.height = 360; img.loading = "lazy";
      a.appendChild(img); c.appendChild(a);
      var b = el("div", "card-body");
      b.appendChild(el("p", "card-brand", p.marca));
      var n = el("h3", "card-name"); var na = el("a", null, p.nome); na.href = p.url; n.appendChild(na); b.appendChild(n);
      if (p.preco) b.appendChild(el("p", "card-meta", "A partir de " + brl(p.preco)));
      var ul = el("ul", "reason"); r.why.forEach(function (w) { ul.appendChild(el("li", null, w)); }); b.appendChild(ul);
      var go = el("a", "btn btn-card", "Ver oferta"); go.href = p.of.u; go.target = "_blank"; go.rel = "sponsored noopener";
      var D = { oferta: "", perfume: p.nome, marca: p.marca, tamanho: p.of.t, loja: p.of.v, preco: p.of.r, desconto: p.of.pc, site: p.of.l, origem: "teste" };
      Object.keys(D).forEach(function (k) { go.dataset[k] = D[k]; }); b.appendChild(go);
      var acts = el("div", "card-act");
      acts.innerHTML = '<button class="fav" type="button" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg></button>';
      acts.firstChild.dataset.slug = p.slug; acts.firstChild.setAttribute("aria-label", "Salvar " + p.nome + " nos favoritos"); c.appendChild(acts);
      c.appendChild(b); return c;
    }
    list.slice(0, shown).forEach(function (r) { grid.appendChild(cardOf(r)); });
    wrap.appendChild(grid);
    if (window.CB) setTimeout(window.CB.paintFavs, 0);
    var nav = el("div", "q-nav");
    var again = el("button", "btn btn-ghost", "Refazer"); again.type = "button";
    again.addEventListener("click", function () { ans = {}; i = 0; render(); });
    nav.appendChild(again);
    var all = el("a", "btn btn-ink", "Ver todos os perfumes"); all.href = root.dataset.catalogo; nav.appendChild(all);
    wrap.appendChild(nav);
    var vip = el("div", "vip-box");
    var vt = el("div"); vt.appendChild(el("strong", null, "Quer saber quando um desses entrar em promoção?"));
    vt.appendChild(el("p", null, "Entre no canal de ofertas no WhatsApp. É grátis e ninguém vê o seu número."));
    vip.appendChild(vt);
    var va = el("a", "btn btn-gold", "Entrar no " + (root.dataset.zap || "canal")); va.href = root.dataset.wpp; va.target = "_blank"; va.rel = "noopener"; va.setAttribute("data-wpp", "quiz");
    vip.appendChild(va); wrap.appendChild(vip);
    box.appendChild(wrap);
    h.focus({ preventScroll: true });
    root.scrollIntoView({ block: "start", behavior: "smooth" });
    if (window.CB) window.CB.evento("quiz_concluido", { genero: ans.genero || "", orcamento: ans.orcamento || "" });
  }
  render();
})();
