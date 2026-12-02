/* C&B Parfums — interações leves, sem bibliotecas. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Menu e busca do cabeçalho */
  function toggle(btnSel, panelSel, focusSel) {
    var b = $(btnSel), p = $(panelSel);
    if (!b || !p) return;
    b.addEventListener("click", function () {
      var open = p.hasAttribute("hidden");
      $$(".top [data-panel]").forEach(function (x) { x.setAttribute("hidden", ""); });
      $$(".top [aria-controls]").forEach(function (x) { x.setAttribute("aria-expanded", "false"); });
      if (open) {
        p.removeAttribute("hidden");
        b.setAttribute("aria-expanded", "true");
        if (focusSel) { var f = $(focusSel, p); if (f) f.focus(); }
      }
    });
  }
  toggle("#menu-btn", "#drawer");
  toggle("#search-btn", "#search-bar", "input");
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") $$(".top [data-panel]").forEach(function (x) { x.setAttribute("hidden", ""); });
  });

  /* Aviso curto */
  function toast(msg) {
    var t = document.createElement("div");
    t.className = "toast"; t.setAttribute("role", "status"); t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 2400);
  }

  /* Favoritos (ficam só neste navegador) */
  var KEY = "cb_favoritos";
  function getFavs() { try { return JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { return []; } }
  function setFavs(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  function paintFavs() {
    var f = getFavs();
    $$(".fav").forEach(function (b) { b.setAttribute("aria-pressed", f.indexOf(b.dataset.slug) > -1 ? "true" : "false"); });
    $$("[data-fav-count]").forEach(function (el) { el.textContent = f.length ? " (" + f.length + ")" : ""; });
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest(".fav");
    if (!b) return;
    e.preventDefault();
    var f = getFavs(), s = b.dataset.slug, i = f.indexOf(s);
    if (i > -1) { f.splice(i, 1); toast("Removido dos favoritos"); } else { f.push(s); toast("Salvo nos favoritos"); }
    setFavs(f); paintFavs();
    document.dispatchEvent(new CustomEvent("cb:favs"));
  });
  paintFavs();

  /* Compartilhar */
  $$("[data-share]").forEach(function (b) {
    b.addEventListener("click", function () {
      var data = { title: document.title, url: location.href.split("#")[0] };
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(data.url).then(function () { toast("Link copiado"); });
    });
  });

  /* Preço antigo: avisa quando a conferência tem mais de 7 dias */
  var hoje = Date.now();
  $$("[data-conferido]").forEach(function (el) {
    var d = Date.parse(el.dataset.conferido);
    if (d && hoje - d > 7 * 864e5) el.classList.add("stale");
  });

  /* Consentimento (LGPD): o Google Analytics só carrega depois do "Aceitar" */
  var CK = "cb_cookies";
  function lerCk() { try { return localStorage.getItem(CK); } catch (e) { return null; } }
  function gravarCk(v) { try { localStorage.setItem(CK, v); } catch (e) {} }
  function carregarGA() {
    if (!window.CB_GA || window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", window.CB_GA);
    var s = document.createElement("script");
    s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + window.CB_GA;
    document.head.appendChild(s);
  }
  function avisoCookies() {
    if (!window.CB_GA || $("#ck")) return;
    var d = document.createElement("div");
    d.id = "ck"; d.className = "ck"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Aviso de cookies");
    d.innerHTML = '<p>Usamos cookies de análise (Google Analytics) para saber quais ofertas e páginas ajudam mais. Só ativamos se você aceitar. <a href="' + (window.CB_BASE || "/") + 'privacidade/">Saiba mais</a></p>' +
      '<div><button class="btn btn-ghost" type="button" data-ck="nao">Recusar</button><button class="btn btn-gold" type="button" data-ck="sim">Aceitar</button></div>';
    document.body.appendChild(d);
    d.addEventListener("click", function (e) {
      var b = e.target.closest("[data-ck]"); if (!b) return;
      gravarCk(b.dataset.ck); d.remove();
      if (b.dataset.ck === "sim") carregarGA();
    });
  }
  if (lerCk() === "sim") carregarGA(); else if (lerCk() !== "nao") avisoCookies();
  $$("[data-cookies]").forEach(function (b) { b.addEventListener("click", function () { try { localStorage.removeItem(CK); } catch (e) {} avisoCookies(); }); });
  function evento(nome, dados) { if (typeof window.gtag === "function") window.gtag("event", nome, dados || {}); }

  /* Clube VIP: cliques de entrada (por origem) */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-wpp]");
    if (a) evento("entrada_clube_vip", { origem: a.dataset.wpp, pagina: location.pathname });
  });
  var bar = $("#vip-bar");
  if (bar) {
    var fechado = false; try { fechado = sessionStorage.getItem("cb_vip_fechado") === "1"; } catch (e) {}
    var mostrar = function () {
      if (fechado || window.innerWidth >= 980) return;
      if (window.scrollY > 500) { bar.hidden = false; document.body.classList.add("com-barra"); }
    };
    window.addEventListener("scroll", mostrar, { passive: true });
    $("#vip-fechar").addEventListener("click", function () {
      bar.hidden = true; fechado = true; document.body.classList.remove("com-barra");
      try { sessionStorage.setItem("cb_vip_fechado", "1"); } catch (e) {}
    });
  }

  /* Navegador interno do Instagram/TikTok: dica para comprar já logado */
  var ua = navigator.userAgent || "";
  var app = /Instagram/i.test(ua) ? "Instagram" : /musical_ly|Bytedance|TikTok/i.test(ua) ? "TikTok" : "";
  if (app) {
    document.documentElement.classList.add("in-app");
    var dica = false; try { dica = sessionStorage.getItem("cb_dica") === "1"; } catch (e) {}
    if (!dica) {
      var t = document.createElement("div");
      t.className = "inapp"; t.setAttribute("role", "note");
      t.innerHTML = "<p><b>Dica:</b> para comprar já logado no Mercado Livre, toque em <b>⋯</b> no canto da tela e escolha <b>Abrir no navegador</b>.</p><button type=\"button\" aria-label=\"Fechar dica\">×</button>";
      var main = $("#conteudo"); if (main) main.insertBefore(t, main.firstChild);
      t.querySelector("button").addEventListener("click", function () { t.remove(); try { sessionStorage.setItem("cb_dica", "1"); } catch (e) {} });
    }
  }

  /* Cliques em ofertas: evento para o Google Analytics 4, se ele estiver ativo */
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-oferta]");
    if (!a || typeof window.gtag !== "function") return;
    window.gtag("event", "clique_oferta", { navegador_app: app || "nao",
      perfume: a.dataset.perfume || "", tamanho: a.dataset.tamanho || "",
      loja: a.dataset.loja || "", preco: Number(a.dataset.preco || 0), origem: a.dataset.origem || ""
    });
  });

  /* Catálogo com filtros */
  var cat = $("#catalogo");
  if (!cat) return;
  var cards = $$(".card", cat);
  var st = { genero: "todos", cat: "", familia: "", preco: "", marca: "", ocasiao: "", ordem: cat.dataset.ordem || "destaque", q: "", fav: false, desc: "" };
  var qs = new URLSearchParams(location.search);
  Object.keys(st).forEach(function (k) { if (qs.has(k)) st[k] = k === "fav" ? qs.get(k) === "1" : qs.get(k); });
  if (cat.dataset.preset) { var p = JSON.parse(cat.dataset.preset); Object.keys(p).forEach(function (k) { if (!qs.has(k)) st[k] = p[k]; }); }

  function norm(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function apply() {
    var favs = getFavs(), q = norm(st.q), shown = [];
    cards.forEach(function (c) {
      var d = c.dataset, ok = true, preco = Number(d.preco || 0), pct = Number(d.pct || 0);
      if (st.genero !== "todos" && d.genero !== st.genero) ok = false;
      if (ok && st.cat && (" " + d.cats + " ").indexOf(" " + st.cat + " ") < 0) ok = false;
      if (ok && st.familia && (" " + d.familias + " ").indexOf(" " + st.familia + " ") < 0) ok = false;
      if (ok && st.preco) {
        var r = st.preco.split("-"), lo = Number(r[0] || 0), hi = Number(r[1] || 1e9);
        if (!preco || preco < lo || preco > hi) ok = false;
      }
      if (ok && st.desc && pct < Number(st.desc)) ok = false;
      if (ok && st.marca && d.marca !== st.marca) ok = false;
      if (ok && st.ocasiao && (" " + d.ocasioes + " ").indexOf(" " + st.ocasiao + " ") < 0) ok = false;
      if (ok && st.fav && favs.indexOf(d.slug) < 0) ok = false;
      if (ok && q && norm(d.busca).indexOf(q) < 0) ok = false;
      c.hidden = !ok;
      if (ok) shown.push(c);
    });
    var key = {
      destaque: function (c) { return Number(c.dataset.ordem); },
      desconto: function (c) { return -Number(c.dataset.pct || 0); },
      menor: function (c) { return Number(c.dataset.preco || 1e9); },
      maior: function (c) { return -Number(c.dataset.preco || 0); },
      nome: function (c) { return c.dataset.nome; }
    }[st.ordem] || function (c) { return Number(c.dataset.ordem); };
    shown.sort(function (a, b) { var x = key(a), y = key(b); return x < y ? -1 : x > y ? 1 : 0; });
    var grid = $(".grid", cat);
    shown.forEach(function (c) { grid.appendChild(c); });
    var n = shown.length;
    $("#count").textContent = n === 1 ? "1 perfume" : n + " perfumes";
    $("#vazio").hidden = n > 0;
    $$("[data-f]").forEach(function (b) {
      var k = b.dataset.f, v = b.dataset.v;
      b.setAttribute("aria-pressed", String(k === "fav" ? st.fav : st[k] === v));
    });
    $$("select[data-k], input[data-k]").forEach(function (el) { if (el.value !== String(st[el.dataset.k])) el.value = st[el.dataset.k]; });
    var u = new URLSearchParams();
    Object.keys(st).forEach(function (k) {
      if (k === "fav") { if (st.fav) u.set("fav", "1"); return; }
      var def = { genero: "todos", ordem: cat.dataset.ordem || "destaque" }[k] || "";
      if (st[k] && st[k] !== def) u.set(k, st[k]);
    });
    history.replaceState(null, "", location.pathname + (u.toString() ? "?" + u : ""));
  }
  $$("[data-f]").forEach(function (b) {
    b.addEventListener("click", function () {
      var k = b.dataset.f;
      if (k === "fav") st.fav = !st.fav;
      else st[k] = (st[k] === b.dataset.v && k !== "genero") ? "" : b.dataset.v;
      apply();
    });
  });
  $$("select[data-k]").forEach(function (s) { s.addEventListener("change", function () { st[s.dataset.k] = s.value; apply(); evento("filtro_usado", { filtro: s.dataset.k, valor: s.value }); }); });
  var qi = $("input[data-k=q]");
  if (qi) qi.addEventListener("input", function () { st.q = qi.value; apply(); });
  $("#limpar") && $("#limpar").addEventListener("click", function () {
    st = { genero: "todos", cat: "", familia: "", preco: "", marca: "", ocasiao: "", ordem: cat.dataset.ordem || "destaque", q: "", fav: false, desc: "" }; apply();
  });
  document.addEventListener("cb:favs", function () { if (st.fav) apply(); });
  apply();
})();
