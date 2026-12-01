const C = require("../src/calc.js"); const assert = require("assert");
const near = (a, b, t) => assert(Math.abs(a - b) <= (t || 0.01), a + " vs " + b);
// plants per acre: 4.5 x 3.0 m -> 299.77 per acre, 740.74 per ha
near(C.plantsPerAcre(4.5, 3), 299.77, 0.01); near(C.plantsPerHa(4.5, 3), 740.74, 0.01);
near(C.plantsPerAcre(4, 3), 337.24, 0.02); near(C.plantsPerAcre(5, 5), 161.87, 0.02); near(C.plantsPerAcre(5, 4), 202.34, 0.02);
// worked example: NRCP year 2 straight, per plant: urea 0.543, SSP 0.781, MOP 0.208
let d = C.doseFor("nrcp", 2); assert.deepStrictEqual(d.npk, [250, 125, 125]);
let r = C.calculate({ N: 250, P: 125, K: 125, plants: 299.5, mode: "straight" });
near(r.perPlant.urea, 0.543, 0.001); near(r.perPlant.ssp, 0.781, 0.001); near(r.perPlant.mop, 0.208, 0.001);
near(r.perAcre.urea, 162.76, 0.05); near(r.perAcre.ssp, 233.96, 0.05); near(r.perAcre.mop, 62.39, 0.05);
// year 5+ 625:250:250 straight
d = C.doseFor("nrcp", 9); assert.deepStrictEqual(d.npk, [625, 250, 250]);
r = C.calculate({ N: 625, P: 250, K: 250, plants: 299.5, mode: "straight" });
near(r.perPlant.urea, 1.359, 0.001); near(r.perPlant.ssp, 1.5625, 0.001); near(r.perPlant.mop, 0.417, 0.001);
// DAP + urea + SOP, Kutch example: DAP 0.543, urea 1.146, SOP 0.500
r = C.calculate({ N: 625, P: 250, K: 250, plants: 337.2, mode: "dap_sop" });
near(r.perPlant.dap, 0.543, 0.001); near(r.perPlant.urea, 1.146, 0.001); near(r.perPlant.sop, 0.5, 0.001);
near(r.perAcre.dap, 183.28, 0.2); near(r.perAcre.urea, 386.4, 0.3); near(r.perAcre.sop, 168.6, 0.1);
// TNAU year 4+ 625:250:500
d = C.doseFor("tnau", 7); assert.deepStrictEqual(d.npk, [625, 250, 500]);
// DAP covers more N than target -> warning, never negative
r = C.calculate({ N: 50, P: 250, K: 100, plants: 100, mode: "dap_mop" }); assert(r.warnings.length === 1 && r.perPlant.urea === 0);

// presets: every age row of every preset
const exp = { nrcp: [[250,125,125],[250,125,125],[500,125,125],[500,125,250],[625,250,250]], ciah: [[250,125,125],[250,125,125],[500,125,125],[500,125,250],[625,250,250]], tnau: [[250,125,125],[500,125,125],[500,125,250],[625,250,500]] };
Object.keys(exp).forEach(function (k) { exp[k].forEach(function (row, i) { assert.deepStrictEqual(C.doseFor(k, i + 1).npk, row, k + " year " + (i + 1)); }); });
assert.deepStrictEqual(Object.keys(C.PRESETS).sort(), ["ciah", "nrcp", "tnau"]); // no MPKV or NHB preset until verified
assert.deepStrictEqual(C.doseFor("tnau", 9).npk, [625, 250, 500]); assert.strictEqual(C.doseFor("tnau", 9).usedAge, 4);
assert.strictEqual(C.doseFor("nrcp", 0), null); assert.strictEqual(C.doseFor("nope", 3), null);
// FYM stays separate per source
assert.notStrictEqual(C.doseFor("nrcp", 5).fym, C.doseFor("ciah", 5).fym);
// DAP nitrogen contribution counts toward the N target
r = C.calculate({ N: 625, P: 250, K: 250, plants: 100, mode: "dap_mop" });
near(r.delivered.N, 625, 0.01); near(r.delivered.P, 250, 0.01); near(r.delivered.K, 250, 0.01); assert(!r.oversupply && r.warnings.length === 0);
near(r.perPlant.dap * 1000 * 0.18 + r.perPlant.urea * 1000 * 0.46, 625, 0.01);
// DAP oversupply: warned, urea zero, delivered N above target and reported honestly
r = C.calculate({ N: 50, P: 250, K: 100, plants: 100, mode: "dap_sop" });
assert(r.oversupply && r.warnings.length === 1 && r.perPlant.urea === 0); assert(r.delivered.N > r.target.N); near(r.delivered.N, 97.83, 0.01);
// per-acre multiplication and plant-count override
r = C.calculate({ N: 625, P: 250, K: 250, plants: 100, mode: "straight" }); near(r.perAcre.urea, r.perPlant.urea * 100, 1e-9);
const r2 = C.calculate({ N: 625, P: 250, K: 250, plants: 250, mode: "straight" }); near(r2.perAcre.ssp, r.perPlant.ssp * 250, 1e-9);
assert.strictEqual(C.calculate({ N: 0, P: 0, K: 0, plants: 10, mode: "straight" }).perAcre.urea, 0);
// SOP vs MOP conversion for the same K2O target
r = C.calculate({ N: 0, P: 0, K: 300, plants: 1, mode: "dap_mop" }); const rs = C.calculate({ N: 0, P: 0, K: 300, plants: 1, mode: "dap_sop" });
near(r.perPlant.mop, 0.5, 1e-9); near(rs.perPlant.sop, 0.6, 1e-9);
// grades table is exposed for the UI
assert.strictEqual(C.GRADES.sop.k, 0.5); assert.strictEqual(C.GRADES.mop.k, 0.6); assert.strictEqual(C.GRADES.dap.n, 0.18); assert.strictEqual(C.GRADES.dap.p, 0.46);
// invalid input never throws and returns an error
[ { N: NaN, P: 1, K: 1, plants: 10, mode: "straight" }, { N: -1, P: 1, K: 1, plants: 10, mode: "straight" }, { N: 1, P: 1, K: 1, plants: 0, mode: "straight" },
  { N: 1, P: 1, K: 1, plants: 1000, mode: "straight" }, { N: 1, P: 1, K: 1, plants: 10, mode: "bogus" }, { N: "100", P: 1, K: 1, plants: 10, mode: "straight" }, null, {} ]
  .forEach(function (bad) { assert(C.calculate(bad).error, "should reject " + JSON.stringify(bad)); });
// drip run time: 30 L per tree, 4 emitters of 4 L/h = 16 L/h per tree -> 1.875 h = 112.5 min
let rt = C.runtime({ litres: 30, emitters: 4, lph: 4 }); near(rt.perTreeLph, 16, 1e-9); near(rt.hours, 1.875, 1e-9); near(rt.minutes, 112.5, 1e-9);
rt = C.runtime({ litres: 6, emitters: 1, lph: 2 }); near(rt.minutes, 180, 1e-9);
[ null, {}, { litres: 0, emitters: 4, lph: 4 }, { litres: 30, emitters: 0, lph: 4 }, { litres: 30, emitters: 2.5, lph: 4 }, { litres: 30, emitters: 4, lph: 0 }, { litres: "30", emitters: 4, lph: 4 }, { litres: 30, emitters: 4, lph: 400 } ]
  .forEach(function (bad) { assert(C.runtime(bad).error, "runtime should reject " + JSON.stringify(bad)); });
console.log("calc tests passed");
