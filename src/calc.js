/* Pomegranate calculators: pure functions, no DOM.
   Doses are g nutrient per plant per year exactly as printed by each institution (docs/research-run-a.md section 9a).
   Conversions: Urea 46% N, SSP 16% P2O5, DAP 18% N + 46% P2O5, MOP 60% K2O, SOP 50% K2O. 1 acre = 4046.856 m2. */
(function (root) {
  "use strict";
  var M2_PER_ACRE = 4046.856;

  // ages: year -> [N, P2O5, K2O] g/plant/year; "last" = that year onwards.
  var PRESETS = {
    nrcp: {
      label: "ICAR-NRCP Solapur / ICAR-CIAH Bikaner (same doses)", src: "MANAGE & ICAR-NRCP, 2022, Ch. 10 Table 2; ICAR-CIAH, 2018",
      ages: { 1: [250, 125, 125], 2: [250, 125, 125], 3: [500, 125, 125], 4: [500, 125, 250], 5: [625, 250, 250] }, last: 5,
      fym: { 1: "10 kg FYM per plant", 2: "20 kg FYM per plant", 3: "30 kg FYM per plant", 4: "40 kg FYM per plant", 5: "20 to 40 kg FYM per plant (ICAR-NRCP) or 40 kg (ICAR-CIAH)" },
      splits: "ICAR-NRCP: at the end of the rest period apply 1/3 of the N, 1/2 of the P2O5 and 1/3 of the K2O with FYM as basal dose. The remaining 2/3 N, 1/2 P2O5 and 2/3 K2O go through fertigation in splits during the crop. ICAR-CIAH: 1/3 of the dose before cropping and 2/3 during cropping. Ask your agronomist for the fertigation split for your orchard."
    },
    tnau: {
      label: "TNAU Coimbatore (Tamil Nadu)", src: "TNAU Agritech Portal, Horticulture Lecture 17",
      ages: { 1: [250, 125, 125], 2: [500, 125, 125], 3: [500, 125, 250], 4: [625, 250, 500] }, last: 4,
      fym: { 1: "20 kg FYM + 10 kg pressmud per plant", 2: "20 kg FYM + 10 kg pressmud per plant", 3: "20 kg FYM + 10 kg pressmud per plant", 4: "20 kg FYM + 10 kg pressmud per plant" },
      splits: "TNAU also gives 50 g phosphobacteria and 150 g VAM per plant. The dose is split across the flush, flowering and fruit-growth stages."
    }
  };

  // Spacing (m x m). Plants per acre from geometry; institutions print rounded values (shown in the page tables).
  var SPACING = {
    s45x30: { label: "4.5 x 3.0 m (ICAR-NRCP standard, Bhagwa)", a: 4.5, b: 3.0 },
    s40x30: { label: "4.0 x 3.0 m (ICAR-CIAH, arid)", a: 4.0, b: 3.0 },
    s45x25: { label: "4.5 x 2.5 m (NHB, high density)", a: 4.5, b: 2.5 },
    s45x20: { label: "4.5 x 2.0 m (ICAR-NRCP hedge-row, thin later)", a: 4.5, b: 2.0 },
    s50x40: { label: "5.0 x 4.0 m (ICAR-NRCP, spreading types)", a: 5.0, b: 4.0 },
    s50x50: { label: "5.0 x 5.0 m (traditional wide)", a: 5.0, b: 5.0 }
  };

  function plantsPerAcre(a, b) { return M2_PER_ACRE / (a * b); }
  function plantsPerHa(a, b) { return 10000 / (a * b); }
  Object.keys(SPACING).forEach(function (k) { var s = SPACING[k]; s.acre = plantsPerAcre(s.a, s.b); s.ha = plantsPerHa(s.a, s.b); });

  function doseFor(key, age) {
    var p = PRESETS[key]; var a = Math.floor(Number(age));
    if (!p || !(a >= 1)) return null;
    var use = Math.min(a, p.last);
    return { npk: p.ages[use].slice(), usedAge: use, fym: p.fym[use] };
  }

  function calculate(o) {
    var N = o.N, P = o.P, K = o.K, perPlant = {}, warnings = [];
    if (o.mode === "straight") {
      perPlant.urea = N / 0.46 / 1000; perPlant.ssp = P / 0.16 / 1000; perPlant.mop = K / 0.60 / 1000;
    } else {
      var dap = P / 0.46 / 1000, nDap = 0.18 * dap * 1000, nLeft = N - nDap;
      perPlant.dap = dap;
      if (nLeft < 0) { warnings.push("DAP alone gives more nitrogen (" + Math.round(nDap) + " g) than the " + N + " g target. Use single super phosphate instead."); nLeft = 0; }
      perPlant.urea = nLeft / 0.46 / 1000;
      if (o.mode === "dap_sop") perPlant.sop = K / 0.50 / 1000; else perPlant.mop = K / 0.60 / 1000;
    }
    var perAcre = {};
    Object.keys(perPlant).forEach(function (k) { perAcre[k] = perPlant[k] * o.plants; });
    return { perPlant: perPlant, perAcre: perAcre, warnings: warnings };
  }

  var api = { PRESETS: PRESETS, SPACING: SPACING, plantsPerAcre: plantsPerAcre, plantsPerHa: plantsPerHa, doseFor: doseFor, calculate: calculate };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.PomCalc = api;
})(typeof self !== "undefined" ? self : this);
