/* C&B Parfums — favoritos, preços desejados e comparador (dados em assets/catalogo.json). */
(function () {
  "use strict";
  var CB = window.CB, LOJA = { ml: "Mercado Livre", amazon: "Amazon" };
  if (!CB) return;
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function dm(iso) { return iso.slice(8, 10) + "/" + iso.slice(5, 7); }
  function oferta(p, o, cls, txt, origem) {
    var a = el("a", cls, txt); a.href = o.u; a.target = "_blank"; a.rel = "sponsored noopener";
    var d = { oferta: "", perfume: p.n, marca: p.m, tamanho: o.t, loja: o.v, preco: o.r, desconto: o.pc, site: o.l, origem: origem };
    Object.keys(d).forEach(function (k) { a.dataset[k] = d[k]; });
    return a;
  }
  function melhor(p) { return p.o.filter(function (o) { return o.u === p.b; })[0] || p.o[0]; }
  function preco(o) {
    var x = el("p", "card-price");
    if (o.d) x.appendChild(el("s", null, CB.reais(o.d)));
    x.appendChild(el("strong", null, CB.reais(o.r)));
    return x;
  }
  function dados(box, ok) {
    fetch(box.dataset.json).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (a) {
      var by = {}; a.forEach(function (p) { by[p.s] = p; }); ok(a, by);
    }).catch(function () { box.appendChild(el("p", "empty", "Não foi possível carregar os perfumes. Verifique a internet e recarregue a página.")); });
  }

  /* ---------- favoritos ---------- */
  var F = document.getElementById("favs");
  if (F) dados(F, function (todos, by) {
    var HEART = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>';
    var q = new URLSearchParams(location.search).get("p");  // lista compartilhada: junta com a sua
    if (q) {
      var f0 = CB.favs(); q.split(",").forEach(function (s) { if (by[s] && f0.indexOf(s) < 0) f0.push(s); });
      CB.setFavs(f0); history.replaceState(null, "", location.pathname);
    }
    function card(p) {
      var c = el("article", "card"), a = el("a", "card-img"), o = melhor(p); a.href = F.dataset.base + p.s + "/";
      var im = el("img"); im.src = p.img; im.alt = "Frasco do " + p.n; im.width = 300; im.height = 360; im.loading = "lazy"; a.appendChild(im); c.appendChild(a);
      if (o.pc >= 20) c.appendChild(el("span", "badge", "-" + o.pc + "%"));
      var ac = el("div", "card-act"), h = el("button", "fav"); h.type = "button"; h.innerHTML = HEART; h.dataset.slug = p.s; h.setAttribute("aria-label", "Tirar " + p.n + " dos favoritos"); ac.appendChild(h); c.appendChild(ac);
      var b = el("div", "card-body"); b.appendChild(el("p", "card-brand", p.m));
      var n = el("h3", "card-name"), l = el("a", null, p.n); l.href = a.href; n.appendChild(l); b.appendChild(n);
      b.appendChild(preco(o)); b.appendChild(el("p", "card-store", o.s === "MercadoLíder" ? o.s : (o.s ? o.s + " · " : "") + LOJA[o.l]));
      b.appendChild(oferta(p, o, "btn btn-card", "Ver oferta", "favoritos")); c.appendChild(b); return c;
    }
    function alvo(p, v) {
      var bate = p.p <= v, o = p.o[0], r = el("div", "alvo-item" + (bate ? " ok" : ""));
      var im = el("img"); im.src = p.img; im.alt = ""; im.width = 60; im.height = 72; r.appendChild(im);
      var t = el("div"); var l = el("a", "alvo-n", p.n); l.href = F.dataset.base + p.s + "/#preco-desejado"; t.appendChild(l);
      t.appendChild(el("p", "note-small", "Você quer pagar " + CB.reais(v) + ". Agora está " + CB.reais(p.p) + "."));
      t.appendChild(el("p", "alvo-st", bate ? "Chegou no seu preço" : "Faltam " + CB.reais(Math.round((p.p - v) * 100) / 100))); r.appendChild(t);
      var ac = el("div", "alvo-ac");
      if (bate) ac.appendChild(oferta(p, o, "btn btn-gold", "Ver oferta", "preco_desejado"));
      var x = el("button", "linkish", "Remover"); x.type = "button"; x.setAttribute("aria-label", "Remover preço desejado do " + p.n);
      x.addEventListener("click", function () { var a = CB.alvos(); delete a[p.s]; CB.setAlvos(a); pinta(); }); ac.appendChild(x); r.appendChild(ac); return r;
    }
    function pinta() {
      var f = CB.favs().filter(function (s) { return by[s]; }), a = CB.alvos();
      var as = Object.keys(a).filter(function (s) { return by[s]; }).sort(function (x, y) { return by[x].p / a[x] - by[y].p / a[y]; });
      var g = document.getElementById("lista-fav"), h = document.getElementById("lista-alvo"); g.textContent = ""; h.textContent = "";
      f.forEach(function (s) { g.appendChild(card(by[s])); }); as.forEach(function (s) { h.appendChild(alvo(by[s], a[s])); });
      document.getElementById("sec-fav").hidden = !f.length; document.getElementById("sec-alvo").hidden = !as.length;
      document.getElementById("fav-vazio").hidden = f.length + as.length > 0; CB.paintFavs();
    }
    document.addEventListener("cb:favs", pinta);
    document.getElementById("fav-share").addEventListener("click", function () {
      var u = location.origin + location.pathname + "?p=" + CB.favs().join(",");
      if (navigator.share) navigator.share({ title: "Meus perfumes favoritos na C&B", url: u }).catch(function () {});
      else if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { CB.toast("Link copiado"); });
    });
    pinta();
  });

  /* ---------- comparador ---------- */
  var C = document.getElementById("comparador");
  if (C) dados(C, function (todos, by) {
    var q = new URLSearchParams(location.search).get("p"), sel;
    sel = (q ? q.split(",") : CB.cmp().map(function (x) { return x.s; })).filter(function (s, i, a) { return by[s] && a.indexOf(s) === i; }).slice(0, 3);
    var slots = C.querySelector(".cmp-slots"), out = C.querySelector(".cmp-out"), ops = document.getElementById("cmp-ops").innerHTML;
    function salva() {
      CB.setCmp(sel.map(function (s) { return { s: s, n: by[s].n }; })); CB.paintCmp();
      history.replaceState(null, "", location.pathname + (sel.length ? "?p=" + sel.join(",") : ""));
    }
    var LIN = [
      ["Preço", function (p) {
        var d = el("div", "cx-precos");
        p.o.slice(0, 5).forEach(function (o) { var l = el("div", "cx-p"); l.appendChild(el("span", null, (o.t || "Frasco") + (o.l === "amazon" ? " · Amazon" : ""))); l.appendChild(el("b", null, CB.reais(o.r))); d.appendChild(l); });
        return d; }],
      ["Preço por ml", function (p) { return p.ml ? CB.reais(p.ml[0]) + " (frasco de " + p.ml[1] + " ml)" : "Sem dado"; }],
      ["Menor já registrado", function (p) { return p.h ? CB.reais(p.h[0]) + (p.h[2] > 1 ? " em " + p.h[2] + " conferências" : " (1 conferência)") : "Sem dado"; }],
      ["Notas olfativas", function (p) { return p.nt; }],
      ["Família", function (p) { return p.f; }],
      ["Ocasião", function (p) { return p.oc; }],
      ["Clima", function (p) { return p.cl; }],
      ["Intensidade", function (p) { return p.i + " (" + p.t + ")"; }],
      ["Lembra", function (p) { return p.l || "Não se aplica"; }]
    ];
    function pinta() {
      slots.textContent = ""; out.textContent = "";
      for (var i = 0; i < 3; i++) (function (i) {
        var p = by[sel[i]], b = el("div", "cx-slot" + (p ? "" : " vazio"));
        if (p) {
          var a = el("a"); a.href = C.dataset.base + p.s + "/"; var im = el("img"); im.src = p.img; im.alt = "Frasco do " + p.n; im.width = 300; im.height = 360; a.appendChild(im); b.appendChild(a);
          b.appendChild(el("p", "card-brand", p.m)); b.appendChild(el("h2", "cx-n", p.n));
          var o = melhor(p); b.appendChild(preco(o)); b.appendChild(oferta(p, o, "btn btn-card", "Ver oferta", "comparador"));
          var x = el("button", "cx-x", "×"); x.type = "button"; x.setAttribute("aria-label", "Tirar " + p.n); x.addEventListener("click", function () { sel.splice(i, 1); salva(); pinta(); }); b.appendChild(x);
        } else if (i === sel.length || i < 2) {
          var l = el("label"); l.appendChild(el("span", null, i === sel.length ? "Escolha o " + (i + 1) + "º perfume" : "2º perfume"));
          var s = el("select"); s.innerHTML = '<option value="">Selecionar</option>' + ops; s.disabled = i !== sel.length;
          Array.prototype.forEach.call(s.options, function (o) { if (sel.indexOf(o.value) > -1) o.disabled = true; });
          s.addEventListener("change", function () { if (s.value) { sel.push(s.value); salva(); pinta(); if (sel.length > 1) CB.evento("comparou", { perfumes: sel.join(",") }); } });
          l.appendChild(s); b.appendChild(l);
        } else { b.appendChild(el("p", "note-small", "3º perfume (opcional)")); }
        slots.appendChild(b);
      })(i);
      slots.dataset.n = sel.length;
      if (sel.length < 2) { out.appendChild(el("p", "note-small", "Escolha pelo menos dois perfumes para ver a comparação.")); return; }
      var ps = sel.map(function (s) { return by[s]; }), t = el("div", "cx-tab"); t.dataset.n = ps.length; t.setAttribute("role", "table"); t.setAttribute("aria-label", "Comparação de perfumes");
      var hd = el("div", "cx-hd"); hd.setAttribute("role", "row"); var v0 = el("span", "sr-only", "Item"); v0.setAttribute("role", "columnheader"); hd.appendChild(v0);
      ps.forEach(function (p) { var h = el("span", null, p.n); h.setAttribute("role", "columnheader"); hd.appendChild(h); }); t.appendChild(hd);
      LIN.forEach(function (L) {
        var rw = el("div", "cx-row"); rw.setAttribute("role", "row"); var h = el("div", "cx-r", L[0]); h.setAttribute("role", "rowheader"); rw.appendChild(h);
        ps.forEach(function (p) { var c = el("div", "cx-c"), v = L[1](p); c.setAttribute("role", "cell"); if (typeof v === "string") c.textContent = v; else c.appendChild(v); rw.appendChild(c); });
        t.appendChild(rw);
      });
      var min = ps.reduce(function (a, b) { return b.p < a.p ? b : a; });
      out.appendChild(el("p", "cx-res", "Menor preço entre eles: " + min.n + ", por " + CB.reais(min.p) + "."));
      out.appendChild(t);
      out.appendChild(el("p", "note-small", "Preços conferidos em " + dm(ps.reduce(function (a, p) { return p.o[0].c < a ? p.o[0].c : a; }, "9999-12-31")) + ". Notas e ocasiões iguais às da página de cada perfume."));
    }
    if (q) salva();
    pinta();
  });
})();
