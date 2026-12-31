(function () {
  "use strict";
  var p = document.getElementById("palco"), b = document.getElementById("abrir");
  if (!p || !b) return;
  b.addEventListener("click", function () {
    var v = p.classList.toggle("aberto");
    b.setAttribute("aria-expanded", v);
    b.textContent = v ? "Só o frasco" : "Ver por dentro";
    document.getElementById("notas-cena").setAttribute("aria-hidden", !v);
    if (v && window.cbEvento) window.cbEvento("ver_por_dentro", { perfume: p.dataset.perfume });
  });
})();
