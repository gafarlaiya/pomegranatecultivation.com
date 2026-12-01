/* Pomegranate calculators: pure functions, no DOM.
   Doses are g nutrient per plant per year exactly as printed by each institution (docs/research-run-a.md section 9a).
   Conversions use the GRADES table below. 1 acre = 4046.856 m2. Nutrient-equivalent arithmetic only, not a field prescription. */
(function (root) {
  "use strict";
  var M2_PER_ACRE = 4046.856;

  // Fertilizer grades assumed by the calculator (standard Indian grades). The bag label always overrides these.
  var GRADES = {
    urea: { name: "Urea", n: 0.46, p: 0, k: 0, text: "46% N" },
    ssp: { name: "Single super phosphate", n: 0, p: 0.16, k: 0, text: "16% P2O5" },
    dap: { name: "DAP", n: 0.18, p: 0.46, k: 0, text: "18% N and 46% P2O5" },
    mop: { name: "Muriate of potash", n: 0, p: 0, k: 0.60, text: "60% K2O" },
    sop: { name: "Sulphate of potash", n: 0, p: 0, k: 0.50, text: "50% K2O" }
  };

  // ages: year -> [N, P2O5, K2O] g/plant/year; "last" = that year onwards.
  // Only sources whose age-wise table was read in the research file (docs/research-run-a.md section 9a) are selectable.
  // MPKV Rahuri and the NHB model give a bearing-tree dose only, and the MPKV P and K figures are under verification, so they are not presets.
  var NRCP_AGES = { 1: [250, 125, 125], 2: [250, 125, 125], 3: [500, 125, 125], 4: [500, 125, 250], 5: [625, 250, 250] };
  var PRESETS = {
    nrcp: {
      label: "ICAR-NRCP Solapur (shallow and murrum soils, Maharashtra)", src: "MANAGE and ICAR-NRCP, 2022, Ch. 10 Table 2",
      ages: NRCP_AGES, last: 5,
      fym: { 1: "10 kg FYM per plant", 2: "20 kg FYM per plant", 3: "30 kg FYM per plant", 4: "40 kg FYM per plant", 5: "20 to 40 kg FYM per plant" },
      splits: "ICAR-NRCP: at the end of the rest period apply 1/3 of the N, 1/2 of the P2O5 and 1/3 of the K2O with FYM as the basal dose. The rest goes on through fertigation in splits during the crop. The splits printed in the same book do not add up to the annual dose (see the warning box on this page), so ask your agronomist for splits that do."
    },
    ciah: {
      label: "ICAR-CIAH Bikaner (arid sandy soils, Rajasthan)", src: "ICAR-CIAH, Technical Bulletin 65, 2018, Table 2",
      ages: NRCP_AGES, last: 5,
      fym: { 1: "10 kg FYM per plant", 2: "20 kg FYM per plant", 3: "30 kg FYM per plant", 4: "40 kg FYM per plant", 5: "40 kg FYM per plant" },
      splits: "ICAR-CIAH: one third of the dose before cropping (May for Mrig bahar) and two thirds during cropping."
    },
    tnau: {
      label: "TNAU Coimbatore (red and loam soils, Tamil Nadu)", src: "TNAU Agritech Portal, Horticulture Lecture 17",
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

  function isNum(x) { return typeof x === "number" && isFinite(x); }

  // Converts a nutrient target (g per plant per year) into fertilizer kg per plant and per acre.
  // Returns { error } for invalid input. "delivered" is what the chosen fertilizers actually supply, which can differ from the target (DAP nitrogen).
  function calculate(o) {
    if (!o || !isNum(o.N) || !isNum(o.P) || !isNum(o.K) || o.N < 0 || o.P < 0 || o.K < 0) return { error: "Nutrient targets must be numbers of zero or more." };
    if (!isNum(o.plants) || !(o.plants > 0) || o.plants >= 1000) return { error: "Plants per acre must be a number above 0 and below 1000." };
    if (["straight", "dap_mop", "dap_sop"].indexOf(o.mode) < 0) return { error: "Unknown fertilizer combination." };
    var N = o.N, P = o.P, K = o.K, perPlant = {}, warnings = [], oversupply = false;
    if (o.mode === "straight") {
      perPlant.urea = N / GRADES.urea.n / 1000; perPlant.ssp = P / GRADES.ssp.p / 1000; perPlant.mop = K / GRADES.mop.k / 1000;
    } else {
      var dap = P / GRADES.dap.p / 1000, nDap = GRADES.dap.n * dap * 1000, nLeft = N - nDap;
      perPlant.dap = dap;
      if (nLeft < 0) {
        oversupply = true;
        warnings.push("DAP alone gives " + Math.round(nDap) + " g of nitrogen per plant, which is " + Math.round(nDap - N) + " g more than the " + N + " g target. Urea is set to zero and the nitrogen target is exceeded. Use single super phosphate for the phosphorus instead, or accept the extra nitrogen knowingly.");
        nLeft = 0;
      }
      perPlant.urea = nLeft / GRADES.urea.n / 1000;
      if (o.mode === "dap_sop") perPlant.sop = K / GRADES.sop.k / 1000; else perPlant.mop = K / GRADES.mop.k / 1000;
    }
    var delivered = { N: 0, P: 0, K: 0 };
    Object.keys(perPlant).forEach(function (f) {
      var g = GRADES[f]; delivered.N += perPlant[f] * 1000 * g.n; delivered.P += perPlant[f] * 1000 * g.p; delivered.K += perPlant[f] * 1000 * g.k;
    });
    var perAcre = {};
    Object.keys(perPlant).forEach(function (k) { perAcre[k] = perPlant[k] * o.plants; });
    return { perPlant: perPlant, perAcre: perAcre, warnings: warnings, oversupply: oversupply, delivered: delivered, target: { N: N, P: P, K: K } };
  }

  // Drip run time. litres per tree needed / (emitters per tree x measured L/h per emitter) = hours. Assumes measured, uniform emitter discharge.
  function runtime(o) {
    if (!o || !isNum(o.litres) || !(o.litres > 0) || o.litres > 500) return { error: "Litres per tree per day must be above 0 and at most 500." };
    if (!isNum(o.emitters) || !(o.emitters >= 1) || o.emitters > 40 || Math.floor(o.emitters) !== o.emitters) return { error: "Emitters per tree must be a whole number from 1 to 40." };
    if (!isNum(o.lph) || !(o.lph > 0) || o.lph > 100) return { error: "Measured discharge per emitter must be above 0 and at most 100 litres per hour." };
    var perTree = o.emitters * o.lph, hours = o.litres / perTree;
    return { perTreeLph: perTree, hours: hours, minutes: hours * 60 };
  }

  var api = { runtime: runtime, GRADES: GRADES, PRESETS: PRESETS, SPACING: SPACING, plantsPerAcre: plantsPerAcre, plantsPerHa: plantsPerHa, doseFor: doseFor, calculate: calculate };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.PomCalc = api;
})(typeof self !== "undefined" ? self : this);
