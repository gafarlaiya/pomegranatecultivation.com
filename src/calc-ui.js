/* Calculator form wiring. Uses textContent and DOM nodes only, so no user text is ever parsed as HTML. */
(function () {
  "use strict";
  var C = window.PomCalc;
  var $ = function (id) { return document.getElementById(id); };
  if (!C) return;
  function el(tag, text, cls) { var e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; }
  function fmt(n, d) { return n.toLocaleString("en-IN", { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function fill(sel, items, selected) {
    sel.textContent = "";
    items.forEach(function (it) { var o = el("option", it[1]); o.value = it[0]; if (it[0] === selected) o.selected = true; sel.appendChild(o); });
  }
  function table(head, rows) {
    var wrap = el("div", null, "tbl-wrap"), t = el("table", null, "tbl"), th = el("thead"), hr = el("tr");
    head.forEach(function (h) { hr.appendChild(el("th", h)); }); th.appendChild(hr); t.appendChild(th);
    var tb = el("tbody");
    rows.forEach(function (r) { var tr = el("tr"); r.forEach(function (c) { tr.appendChild(el("td", c)); }); tb.appendChild(tr); });
    t.appendChild(tb); wrap.appendChild(t); return wrap;
  }

  // ---- plants per acre ----
  var sf = $("sp-form");
  if (sf) {
    var render = function () {
      var out = $("sp-out"); out.textContent = "";
      var a = parseFloat($("sp-a").value), b = parseFloat($("sp-b").value);
      if (!(a >= 1 && a <= 12 && b >= 1 && b <= 12)) { out.appendChild(el("p", "Enter row and plant distances between 1 and 12 metres.", "calc-msg")); return; }
      var acre = C.plantsPerAcre(a, b), ha = C.plantsPerHa(a, b), land = parseFloat($("sp-land").value);
      out.appendChild(el("h3", "Your result"));
      var rows = [["Area per plant", fmt(a * b, 2) + " m²"], ["Plants per hectare (calculated)", fmt(ha, 1)], ["Plants per acre (calculated)", fmt(acre, 1)]];
      if (land > 0) rows.push(["Plants for " + fmt(land, 2) + " acre", fmt(acre * land, 0)]);
      out.appendChild(table(["Item", "Value"], rows));
      out.appendChild(el("p", "Calculated from the spacing (1 acre = 4,046.86 m²). It does not allow for roads, drains, bunds or gaps, so real counts are lower. Institutions print rounded values; see the table above.", "calc-warn"));
    };
    fill($("sp-preset"), [["", "Choose a published spacing"]].concat(Object.keys(C.SPACING).map(function (k) { return [k, C.SPACING[k].label]; })), "s45x30");
    $("sp-a").value = "4.5"; $("sp-b").value = "3";
    $("sp-preset").addEventListener("change", function () { var s = C.SPACING[$("sp-preset").value]; if (s) { $("sp-a").value = s.a; $("sp-b").value = s.b; } render(); });
    sf.addEventListener("input", render); sf.addEventListener("submit", function (e) { e.preventDefault(); render(); });
    render();
  }

  // ---- fertilizer ----
  var ff = $("fz-form");
  if (ff) {
    fill($("fz-preset"), Object.keys(C.PRESETS).map(function (k) { return [k, C.PRESETS[k].label]; }), "nrcp");
    var ages = []; for (var y = 1; y <= 5; y++) ages.push([String(y), y === 5 ? "5 years or more" : y + (y === 1 ? " year" : " years")]);
    fill($("fz-age"), ages, "5");
    fill($("fz-spacing"), Object.keys(C.SPACING).map(function (k) { return [k, C.SPACING[k].label]; }), "s45x30");
    $("fz-plants").value = C.SPACING.s45x30.acre.toFixed(1);
    $("fz-spacing").addEventListener("change", function () { $("fz-plants").value = C.SPACING[$("fz-spacing").value].acre.toFixed(1); render2(); });
    var render2 = function () {
      var out = $("fz-out"); out.textContent = "";
      var key = $("fz-preset").value, p = C.PRESETS[key], age = parseInt($("fz-age").value, 10);
      var plants = parseFloat($("fz-plants").value);
      if (!(plants > 0 && plants < 1000)) { out.appendChild(el("p", "Enter the number of plants per acre (1 to 999).", "calc-msg")); return; }
      var d = C.doseFor(key, age); if (!d) return;
      var mode = $("fz-mode").value;
      var r = C.calculate({ N: d.npk[0], P: d.npk[1], K: d.npk[2], plants: plants, mode: mode });
      out.appendChild(el("h3", "Your result"));
      out.appendChild(el("p", "Source: " + p.label + " (" + p.src + "). Published dose for year " + d.usedAge + (d.usedAge === p.last ? " onwards" : "") + ": N " + d.npk[0] + " : P₂O₅ " + d.npk[1] + " : K₂O " + d.npk[2] + " g per plant per year. Organic manure in the same source: " + d.fym + ".", "calc-src"));
      r.warnings.forEach(function (w) { out.appendChild(el("p", w, "calc-warn")); });
      var names = { urea: "Urea (46% N)", ssp: "Single super phosphate (16% P₂O₅)", dap: "DAP (18% N, 46% P₂O₅)", mop: "Muriate of potash (60% K₂O)", sop: "Sulphate of potash (50% K₂O)" };
      var order = mode === "straight" ? ["urea", "ssp", "mop"] : mode === "dap_mop" ? ["dap", "urea", "mop"] : ["dap", "urea", "sop"];
      out.appendChild(table(["Fertilizer", "kg per plant per year", "kg per acre per year (" + fmt(plants, 1) + " plants)"],
        order.map(function (k) { return [names[k], fmt(r.perPlant[k], 2), fmt(r.perAcre[k], 1)]; })));
      out.appendChild(el("p", "When to apply: " + p.splits, "calc-src"));
      out.appendChild(el("p", "This is the yearly total as printed by the source. It is not subtracted for organic manure or for what your soil already holds. Get a soil and leaf test before you finalise. Calculated from a published recommendation, not a prescription for your orchard.", "calc-warn"));
    };
    ff.addEventListener("input", render2); ff.addEventListener("change", render2); ff.addEventListener("submit", function (e) { e.preventDefault(); render2(); });
    render2();
  }
})();
