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
console.log("calc tests passed");
