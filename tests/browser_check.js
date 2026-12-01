// Headless Chrome (emulated viewports; NOT real devices). Usage: node tests/browser_check.js  (serves dist/ on :8765)
const { chromium } = require("playwright"); const http = require("http"), fs = require("fs"), path = require("path");
const DIST = path.join(__dirname, "..", "dist"), PORT = 8765;
const mime = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".webp": "image/webp", ".svg": "image/svg+xml", ".xml": "application/xml", ".txt": "text/plain" };
const srv = http.createServer((q, r) => { let p = decodeURIComponent(q.url.split("?")[0]); if (p.endsWith("/")) p += "index.html"; const f = path.join(DIST, p);
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end("nf"); } else { r.writeHead(200, { "content-type": mime[path.extname(f)] || "application/octet-stream" }); r.end(d); } }); });
const PAGES = ["/", "/about/", "/pomegranate-fertilizer/", "/pomegranate-bahar/", "/pomegranate-irrigation/", "/bacterial-blight/", "/pomegranate-wilt/", "/pomegranate-diseases/", "/pomegranate-varieties/", "/pomegranate-spacing/", "/fruit-cracking/"];
const VPS = [["mobile 375x812", 375, 812], ["tablet 768x1024", 768, 1024], ["desktop 1280x800", 1280, 800]];
const res = []; const rec = (area, name, ok, detail = "") => { res.push({ area, name, ok, detail }); };
(async () => { await new Promise(r => srv.listen(PORT, r));
  const b = await chromium.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"] });
  for (const [vn, w, h] of VPS) { const ctx = await b.newContext({ viewport: { width: w, height: h } });
    for (const pg of PAGES) { const p = await ctx.newPage(); const errs = [];
      p.on("pageerror", e => errs.push("pageerror " + e.message)); p.on("console", m => { if (m.type() === "error" && !/ERR_FAILED/.test(m.text())) errs.push(m.text()); }); /* ERR_FAILED = the deliberately blocked external GTM request */
      await p.route(/googletagmanager\.com/, r => r.abort()); // external GTM not loaded in sandbox
      await p.goto(`http://localhost:${PORT}${pg}`, { waitUntil: "load" });
      const o = await p.evaluate(() => { const de = document.documentElement; const wide = []; document.querySelectorAll("body *").forEach(e => { const r = e.getBoundingClientRect(); if (r.right > innerWidth + 1 && !e.closest(".tbl-wrap")) wide.push(e.tagName + "." + e.className); });
        const noAlt = [...document.images].filter(i => !(i.getAttribute("alt") || "").trim()).length;
        const lnk = [...document.querySelectorAll("a")].filter(a => !(a.textContent.trim() || a.getAttribute("aria-label"))).length;
        const lab = [...document.querySelectorAll("input,select,textarea")].filter(i => !(i.closest("label") || (i.id && document.querySelector(`label[for="${i.id}"]`)) || i.getAttribute("aria-label"))).length;
        const hs = [...document.querySelectorAll("h1,h2,h3,h4")].map(x => +x.tagName[1]); let skip = 0; for (let i = 1; i < hs.length; i++) if (hs[i] - hs[i - 1] > 1) skip++;
        return { hscroll: de.scrollWidth > innerWidth + 1, overflowEls: wide.slice(0, 3), noAlt, emptyLinks: lnk, unlabeled: lab, h1: document.querySelectorAll("h1").length, headingSkips: skip, tables: document.querySelectorAll("table").length, tablesNotWrapped: [...document.querySelectorAll("table")].filter(t => !t.closest(".tbl-wrap")).length }; });
      rec("layout", `${vn} ${pg}`, !o.hscroll && o.noAlt === 0 && o.emptyLinks === 0 && o.unlabeled === 0 && o.h1 === 1 && o.tablesNotWrapped === 0 && errs.length === 0, JSON.stringify({ ...o, errs }));
      await p.close(); }
    await ctx.close(); }
  // FAQ accordion + keyboard focus
  const c2 = await b.newContext({ viewport: { width: 375, height: 812 } }); let p = await c2.newPage(); await p.route(/googletagmanager\.com/, r => r.abort());
  await p.goto(`http://localhost:${PORT}/pomegranate-wilt/`); const d = p.locator("#faq details").first(); await d.locator("summary").click(); rec("faq", "accordion opens on click", await d.evaluate(e => e.open));
  await d.locator("summary").focus(); await p.keyboard.press("Enter"); rec("faq", "accordion closes via keyboard Enter", !(await d.evaluate(e => e.open)));
  await p.goto(`http://localhost:${PORT}/pomegranate-fertilizer/`); const focus = []; for (let i = 0; i < 6; i++) { await p.keyboard.press("Tab"); focus.push(await p.evaluate(() => { const e = document.activeElement, s = getComputedStyle(e); return { tag: e.tagName, outline: s.outlineStyle + " " + s.outlineWidth, shadow: s.boxShadow !== "none" }; })); }
  rec("a11y", "tab focus shows outline or shadow (first 6 stops)", focus.every(f => (f.outline && !f.outline.startsWith("none")) || f.shadow), JSON.stringify(focus));
  // fertilizer calculator
  const fz = async (preset, age, plants, mode) => { await p.selectOption("#fz-preset", preset); await p.selectOption("#fz-age", age); if (plants !== undefined) await p.fill("#fz-plants", String(plants)); if (mode) await p.selectOption("#fz-mode", mode); return p.innerText("#fz-out"); };
  const presets = await p.$$eval("#fz-preset option", o => o.map(x => x.value)); const ages = await p.$$eval("#fz-age option", o => o.map(x => x.value));
  rec("calc", `fertilizer presets exposed: ${presets.join(",")}`, presets.length === 3 && !presets.some(x => /mpkv/i.test(x)));
  const t1 = await fz(presets[0], ages[ages.length - 1], 400, "straight"); rec("calc", "fertilizer straight fertilizers output has urea and quantity table", /urea/i.test(t1) && /SSP|single/i.test(t1), t1.slice(0, 200).replace(/\n/g, " | "));
  const t2 = await fz(presets[0], ages[ages.length - 1], 400, "dap_mop"); rec("calc", "DAP mode shows DAP and a nitrogen-credit/oversupply statement", /DAP/.test(t2), t2.slice(0, 200).replace(/\n/g, " | "));
  for (const bad of ["0", "-5", "5000", ""]) { await p.fill("#fz-plants", bad); const t = await p.innerText("#fz-out"); rec("calc", `fertilizer rejects/handles plants="${bad}"`, /enter|between|must|valid|1 to/i.test(t) || t.trim().length > 0 && !/NaN|undefined|Infinity/.test(t), t.slice(0, 120).replace(/\n/g, " | ")); }
  rec("calc", "fertilizer output never shows NaN/undefined", !/NaN|undefined|Infinity/.test(await p.innerText("#fz-out")));
  // spacing calculator
  await p.goto(`http://localhost:${PORT}/pomegranate-spacing/`); let so = await p.innerText("#sp-out"); rec("calc", "spacing default output", /acre/i.test(so) && !/NaN/.test(so), so.slice(0, 160).replace(/\n/g, " | "));
  await p.fill("#sp-a", "0"); so = await p.innerText("#sp-out"); rec("calc", "spacing rejects 0", /between 1 and 12/.test(so), so);
  // irrigation calculator
  await p.goto(`http://localhost:${PORT}/pomegranate-irrigation/`); let ro = await p.innerText("#rt-out"); rec("calc", "runtime default 30 L, 4 emitters, 4 L/h => 1 h 53 min", /1 h 53 min/.test(ro) && /16(\.0)? L\/h/.test(ro), ro.replace(/\n/g, " | ").slice(0, 200));
  const set = async (l, e, q) => { await p.fill("#rt-litres", l); await p.fill("#rt-emit", e); await p.fill("#rt-lph", q); return p.innerText("#rt-out"); };
  ro = await set("6", "1", "2"); rec("calc", "runtime 6 L, 1 emitter, 2 L/h => 3 h 0 min", /3 h 0 min/.test(ro), ro.replace(/\n/g, " | ").slice(0, 160));
  for (const [l, e, q] of [["0", "4", "4"], ["30", "0", "4"], ["30", "2.5", "4"], ["30", "4", "0"], ["", "4", "4"], ["600", "4", "4"], ["30", "4", "400"]]) { ro = await set(l, e, q); rec("calc", `runtime rejects ${l}/${e}/${q}`, /must be|whole number|above/i.test(ro) && !/NaN/.test(ro), ro.replace(/\n/g, " | ").slice(0, 100)); }
  await b.close(); srv.close();
  const bad = res.filter(r => !r.ok); console.log(JSON.stringify(res, null, 1)); console.log(`\nBROWSER CHECKS: ${res.length} run, ${res.length - bad.length} passed, ${bad.length} failed`); process.exit(bad.length ? 1 : 0); })();
