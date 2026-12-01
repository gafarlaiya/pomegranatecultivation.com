import sources as S
from article import table, callout, steps, checks, cards, ev, chem_note

PATH = "/pomegranate-fertilizer/"
UPDATED = "1 December 2026"
KICKER = "Fertilizer guide and calculator"
H1 = "Pomegranate Fertilizer: Dose per Plant, Schedule and Calculator"
TITLE = "Pomegranate Fertilizer Dose per Plant: NPK, FYM and Calculator"
DESC = "Pomegranate NPK and farmyard manure dose per plant by age from ICAR-NRCP, ICAR-CIAH and TNAU, with a calculator for urea, SSP, DAP and potash per acre."
IMG = ("pomegranate-fruit-on-tree-immunity-programme-1", "Large red pomegranate fruit hanging on a tree among green leaves", "Pomegranate fruit on the tree. Photo: Gujarat Bio Organics farm visit. Fruit size and colour vary with variety, soil, water and care.")
IMG_WH = (1280, 830)
SCRIPTS = True
QUICK = ("For a bearing tree of 5 years or more, ICAR-NRCP Solapur and ICAR-CIAH Bikaner both print <b>625 g nitrogen : 250 g P<sub>2</sub>O<sub>5</sub> : 250 g K<sub>2</sub>O per plant per year</b>, and TNAU Coimbatore prints <b>625 : 250 : 500</b> from year 4. "
         "Each source also gives its own farmyard manure (FYM) rate, shown separately in the table below because the rates differ. Younger plants get less, and part of the dose goes on as a basal dose at the end of the rest period. "
         "These are nutrient quantities per plant per year, not kilograms of fertilizer, and they are reference doses, not a prescription for your orchard. Use the calculator to convert one source's dose into kilograms of urea, SSP, DAP or potash, then confirm with a soil and leaf test. "
         "Gujarat Bio Organics, who run this site, also sell biostimulants. Their company schedule is kept in a separate, labelled section near the end and is not part of the institutional advice.")

FORM = """<form id="fz-form" class="calc" autocomplete="off">
<div class="calc-grid">
<label>Whose published dose?<select id="fz-preset"></select></label>
<label>Plant age<select id="fz-age"></select></label>
<label>Spacing (to estimate plants per acre)<select id="fz-spacing"></select></label>
<label>Living plants per acre (your real count)<input id="fz-plants" type="number" inputmode="decimal" min="1" max="999" step="0.1"></label>
<label>Fertilizers I will use<select id="fz-mode"><option value="straight">Urea + SSP + MOP</option><option value="dap_mop">DAP + Urea + MOP</option><option value="dap_sop">DAP + Urea + SOP (no chloride)</option></select></label>
</div>
<p class="small">The plant count starts at the figure worked out from the spacing. That figure is theoretical: it ignores roads, drains, headlands, dead or missing plants and uneven boundaries. Replace it with your real number of living plants.</p>
<noscript><p class="calc-msg">The calculator needs JavaScript. The tables on this page give the same doses per plant.</p></noscript>
</form>
<div id="fz-out" class="calc-out" aria-live="polite"></div>"""

# Company schedule. "anchor" says what each timing counts from, exactly as the leaflet prints it.
SCHED = [
    ("Before flowering", [("1", "30 days before flowering", "Flowering", "Basal (soil)", "Immunity Granules", "24 kg per acre"), ("2", "8 to 10 days before flowering", "Flowering", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
    ("Flowering to fruit set", [("3", "15 days after flowering", "Flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre of water"), ("4", "30 days after flowering", "Flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                                ("5", "45 days after flowering", "Flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("6", "60 days after flowering", "Flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                                ("7", "At fruit setting", "Crop stage", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
    ("Fruit growth", [("8", "80 days after starting the treatment", "<b>Unclear in the leaflet</b> (see note)", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("9", "95 days after flowering", "Flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                      ("10", "110 days after flowering", "Flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("11", "When fruit is bigger than 50 mm", "Fruit size", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre"),
                      ("12", "140 days after flowering", "Flowering", "Spray", "Immunity Gold", "2 ml per litre")]),
    ("Before harvest", [("13", "1 month before harvest", "Harvest date", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
]


def sched_table():
    rows = ""
    for g, items in SCHED:
        rows += f'<tr class="grp"><td colspan="6">{g}</td></tr>'
        for r in items:
            rows += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return ('<div class="tbl-wrap"><table class="tbl sched"><thead><tr><th>Step</th><th>When</th><th>Counted from</th><th>How</th><th>Product</th><th>Dose</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


SECTIONS = [
("doses", "Published NPK doses by plant age", """
<p>Five documents give a dose for pomegranate in India. They are not equal kinds of evidence, so the table keeps them in separate rows with their own farmyard manure (FYM) rate. Doses are <b>grams of nutrient per plant per year</b>, written N : P<sub>2</sub>O<sub>5</sub> : K<sub>2</sub>O. Phosphorus and potash are read as P<sub>2</sub>O<sub>5</sub> and K<sub>2</sub>O (the oxide forms on fertilizer bags), not as elemental P and K. Plant age counts from planting.</p>
""" + table(["Source (area, soil)", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5 onwards", "Its own FYM rate per plant", "Kind of source"], [
    ["ICAR-NRCP Solapur (Maharashtra; shallow and murrum soils)", "250:125:125", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:250</b>", "10, 20, 30, 40 kg in years 1 to 4; 20 to 40 kg after", ev("official", "(MANAGE and ICAR-NRCP 2022, Ch. 10 Table 2)")],
    ["ICAR-CIAH Bikaner (Rajasthan; arid sandy soils)", "250:125:125", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:250</b>", "10, 20, 30, 40 kg, then 40 kg", ev("official", "(Technical Bulletin 65, 2018, Table 2)")],
    ["TNAU Coimbatore (Tamil Nadu; red and loam soils)", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:500</b>", "<b>625:250:500</b>", "20 kg FYM plus 10 kg pressmud", ev("official", "(Agritech Portal, Lecture 17)")],
    ["MPKV Rahuri (Maharashtra; medium black and murrum)", "not given", "not given", "not given", "not given", "<b>Source verification pending</b>", "40 to 50 kg (as recorded in our research file)", ev("unverified", "(original table not re-checked)")],
    ["NHB model project (all India)", "not given", "not given", "not given", "not given", "600 to 700 : 200 to 250 : 200 to 250", "50 kg FYM plus 3.5 kg oil cake", ev("extension", "(model project report, not a package of practices)")],
]) + """
<p><b>Why MPKV is marked pending.</b> Our research file records 625:250:250 for MPKV Rahuri from a split-application paper (Nadkarni et al., 2018), but a separate review snippet suggests different phosphorus and potash figures (225 instead of 250). We have not inspected the original table, so we do not print an MPKV dose as settled and the calculator does not offer it. The NHB figure is a model project estimate, so it is also not in the calculator.</p>
<p><b>Where the sources disagree.</b> TNAU gives double the potash of ICAR-NRCP and ICAR-CIAH from year 4. TNAU also reaches the full dose a year earlier. FYM quantities differ by source and are not averaged here. We did not combine the five rows into one range.</p>
<p>A trial at SKRAU Bikaner used 650:500:500 g per plant as an experimental treatment (""" + ev("trial") + """). That is a trial result, not a package of practices. We could not find an openly published Gujarat or Karnataka university table for pomegranate, so we do not print one. If your state university has its own table, follow it.</p>"""),
("units", "How to read these numbers", """
""" + checks([
    "<b>Per plant, per year.</b> Every dose in the table is the yearly total for one plant, not one application.",
    "<b>Nutrient, not product.</b> 625 g of nitrogen is not 625 g of urea. Urea is 46% nitrogen, so 625 g N is about 1.36 kg of urea.",
    "<b>N, P<sub>2</sub>O<sub>5</sub>, K<sub>2</sub>O.</b> Fertilizer bags print phosphorus and potash as P<sub>2</sub>O<sub>5</sub> and K<sub>2</sub>O. A grade of 18:46:0 (DAP) means 18% N, 46% P<sub>2</sub>O<sub>5</sub> and 0% K<sub>2</sub>O.",
    "<b>Plant age starts at planting,</b> not at the first bahar.",
    "<b>Product weight = nutrient needed &divide; (grade % &divide; 100).</b> Example: 250 g P<sub>2</sub>O<sub>5</sub> from DAP is 250 &divide; 0.46 = 543 g of DAP, and that DAP also brings 98 g of nitrogen.",
    "<b>The bag label wins.</b> Grades vary between products. Always use the analysis printed on the bag you buy.",
])),
("calc", "Fertilizer calculator", """
<p>Choose the source, the plant age, the spacing and the fertilizers you buy. The calculator converts that source's published nutrient dose into kilograms of fertilizer per plant and per acre. Only sources whose age-wise table we have read are offered: ICAR-NRCP, ICAR-CIAH and TNAU. MPKV and NHB are not offered because they give a bearing-tree dose only and the MPKV figures are pending.</p>
""" + FORM + """
<p>Sulphate of potash is offered because ICAR-NRCP worked examples use it where chloride from muriate of potash is a worry, for example in saline sandy soils of Kutch. If your irrigation water or soil is salty, read the <a href="/pomegranate-irrigation/">irrigation guide</a> before choosing.</p>"""),
("when", "When and how to apply: basal, splits, fertigation and foliar", """
<p>Pomegranate is fed around the bahar cycle, not by the calendar. Each source below gives its own pattern. They are shown side by side and not merged.</p>
""" + table(["Source", "Pattern it prints", "Kind of source"], [
    ["ICAR-NRCP (MANAGE 2022)", "At the end of the rest period apply 1/3 of the N, 1/2 of the P<sub>2</sub>O<sub>5</sub> and 1/3 of the K<sub>2</sub>O with FYM as the basal dose. The rest goes on through the drip line in many small doses between about day 50 and day 214 after defoliation.", ev("official")],
    ["ICAR-CIAH", "One third of the dose before cropping (May for Mrig bahar) and two thirds during cropping.", ev("official")],
    ["NHB model", "All the phosphorus and potash and half of the nitrogen at the first irrigation after the stress period, and the other half of the nitrogen three weeks later.", ev("extension")],
    ["MPKV Rahuri split trial (Nadkarni et al., 2018)", "Four-stage split: more at the basal stage, then at fruit set, fruit development and just before harvest. Best treatment in one trial. The dose behind it is pending verification (see above).", ev("trial")],
]) + """
<h3>Soil application, fertigation and foliar feeding are different tools</h3>
""" + table(["Method", "What it is", "What the sources use it for"], [
    ["Soil (basal) application", "Fertilizer and FYM placed in the root zone and watered in.", "The basal dose at the end of the rest period (ICAR-NRCP, NHB)."],
    ["Fertigation", "Water-soluble fertilizer dissolved and delivered through the drip line in small, frequent doses.", "The crop-stage splits after the basal dose (ICAR-NRCP). Needs a working filter, injector and a schedule that adds up."],
    ["Foliar feeding", "A dilute spray on the leaves.", "Micronutrient correction, such as zinc, manganese and boron (see below). It does not replace the NPK dose."],
]) + """
<h3>Arithmetic check: a printed schedule that does not add up</h3>
<p>The MANAGE and ICAR-NRCP book (2022) states 625:250:250 g per plant for a bearing tree and also prints a fertigation table. We added the printed table back up in our research file, using 4.5 &times; 3.0 m spacing, which is 740 plants per hectare. The two do not agree:</p>
""" + table(["Per hectare", "Stated annual target (per-plant dose &times; 740)", "Sum of the printed schedule", "Difference"], [
    ["Nitrogen (N)", "625 g &times; 740 = 462.5 kg", "399.6 kg", "13.6% less than target"],
    ["Phosphate (P<sub>2</sub>O<sub>5</sub>)", "250 g &times; 740 = 185.0 kg", "190.3 kg", "2.8% more"],
    ["Potash (K<sub>2</sub>O)", "250 g &times; 740 = 185.0 kg", "295.6 kg", "59.8% more"],
]) + """
<p class="small">Source: MANAGE and ICAR-NRCP (2022), Ch. 10, Table 2 (page 51, target) and the fertigation tables on pages 55 to 57 (printed schedule), re-added in our research file. We have not re-opened the PDF for this release, so please check the page numbers against the original before quoting them.</p>""" + callout("warn", "What we do with this", "We do not copy that fertigation table, because following it would put on about 60% more potash and about 14% less nitrogen than the annual dose it sits under. Use the annual dose from one source, and ask your agronomist for fertigation splits that add up to it.")),
("organic", "Farmyard manure, vermicompost, green manure and biofertilizers", """
<p>Each source gives its own FYM rate (see the table above): ICAR-NRCP 20 to 40 kg for bearing trees in its annual table, ICAR-CIAH 40 kg, TNAU 20 kg plus 10 kg pressmud, and the NHB model 50 kg plus oil cake. A separate ICAR-NRCP advisory for bearing orchards (""" + ev("official") + """) gives 15 to 20 kg FYM per plant, or 10 to 15 kg FYM with 2 kg vermicompost and 2 kg neem cake, at the time stress is released. These figures are different advice for different conditions. We have not merged them into one range.</p>
<p>Where sunhemp (<i>Crotalaria juncea</i>) or dhaincha (<i>Sesbania</i>) is grown for 8 to 10 weeks and ploughed in at early flowering, ICAR-NRCP counts it as a soil-building practice.</p>
<p><b>No nutrient credit is taken for manure.</b> The amount of nitrogen, phosphorus and potash in FYM or compost depends on the source animal, the bedding, how it was composted and how wet it is, and no institution in our sources gives a credit for pomegranate. The calculator therefore neither adds nor subtracts manure nutrients. If you want to count them, have the manure analysed.</p>
<h3>Biofertilizers: what ICAR-NRCP describes</h3>
<p>MANAGE and ICAR-NRCP (2022, Ch. 11) describe mixing biofertilizers (<i>Aspergillus niger</i> AN27, mycorrhiza, <i>Penicillium pinophilum</i>, <i>Trichoderma</i>, <i>Pseudomonas fluorescens</i>, <i>Paecilomyces lilacinus</i>) into well-decomposed FYM, vermicompost or neem cake, and incubating the mixture for about 10 days under a polythene cover before it goes to the soil """ + ev("official") + """. That is a soil application. We have not seen the source describe putting these through the drip line, so do not inject them unless the product label or your agronomist says it is suitable. Our research file does not record how ICAR-NRCP asks you to separate biofertilizers from chemical fertilizers and sprays, so follow the product label and the original ICAR-NRCP text for that.</p>"""),
("micro", "Calcium, magnesium, sulphur, zinc, manganese, boron and iron", """
<p>The calculator covers N, P and K only. The table lists what institutions and trials print for the other nutrients. <b>Use any of these only where a soil, water or leaf test, or a trained adviser, has shown the need.</b> More is not better: boron in particular has a narrow gap between too little and too much, and a strong spray burns leaves. Check the pack label of the product you buy and do not mix products without checking compatibility.</p>
""" + table(["Nutrient", "Dose printed", "Source type", "Context"], [
    ["Calcium", "Gypsum 500 to 700 g per plant; ICAR-NRCP advisory 1.14 kg per tree; CaCl<sub>2</sub> 0.5 to 2% foliar in trials", ev("official") + " (gypsum) and " + ev("trial") + " (CaCl<sub>2</sub>)", "Rind strength and less cracking when irrigation is also even. The gypsum rates come from two ICAR-NRCP documents and are not the same."],
    ["Magnesium", "Magnesium sulphate 300 g per tree to soil; 0.5% foliar in a trial", ev("official") + " and " + ev("trial"), "Yellowing between the veins of older leaves is one possible sign, not proof."],
    ["Sulphur", "Elemental sulphur 20 to 30 g per plant in the root zone", ev("official"), "Used in calcareous soil to lower pH around roots."],
    ["Zinc", "Foliar zinc sulphate 3 g per litre at leaf or bud initiation (ICAR-NRCP advisory); soil zinc sulphate 10 to 25 kg per hectare in trials", ev("official") + " (foliar) and " + ev("trial") + " (soil)", "Fruit size and sugar in trials. Do not treat a trial rate as a general rate."],
    ["Manganese", "Foliar manganese sulphate 6 g per litre at leaf or bud initiation (ICAR-NRCP advisory)", ev("official"), "Fruit size and juice in trials."],
    ["Boron", "One source in our research files records boric acid at 0.2%. The ICAR-NRCP advisory for Dec 2023 to Jan 2024 records 2.5 g per litre in its flowering and fruit-setting section and again in its fruit-enlargement section, with zinc and manganese sulphates (PDF pp. 3 to 4). We have not established how the two figures relate. The advisory passages give no spray count, interval or \"before bud\" timing, so none is given here. Soil borax only rarely.", ev("official"), "An institutional source reference, not a prescription or a validated field recommendation for every product and condition. Narrow safe range. Spray only where need is confirmed by a test or a trained adviser, and check the product label."],
    ["Iron", "Iron sulphate with FYM to soil on calcareous soil; chelated iron foliar in trials", ev("trial"), "Pale new leaves in calcareous soils are one possible sign. Salinity and root damage cause similar signs."],
]) + "<p class=\"small\">Foliar concentrations above are as printed by the cited source. They are not a blanket recommendation for every orchard.</p>"),
("test", "Soil, water and leaf testing", """
<h3>Leaf analysis</h3>
<p>ICAR-NRCP reports leaf norms from the DRIS method (""" + ev("official") + """), taken from orchards that yielded 15.6 to 18.8 tonnes per hectare. Sample the 10th leaf pair counted from the tip of a growing shoot in February to March, or when leaves are fully mature before flowering (this sampling advice comes from an abstract we could read in full only partly; """ + ev("trial") + """). The ranges are nitrogen 0.91 to 1.66%, phosphorus 0.12 to 0.18%, potassium 0.61 to 1.59%, calcium 0.77 to 2.02%, magnesium 0.16 to 0.42% and sulphur 0.16 to 0.26%. For micronutrients: iron 71 to 214 ppm, manganese 29 to 89 ppm, zinc 14 to 72 ppm and copper 29 to 72 ppm. A boron norm was not verified in our sources.</p>
<p><b>How to use these ranges.</b> They describe what leaves looked like in a defined, high-yielding group of orchards. They are reference ranges, not universal critical limits. A leaf value outside the range is a reason to look closer, not proof of deficiency, and a value inside the range does not guarantee the tree is fed correctly for your variety, bahar and soil.</p>
<p><b>Sampling in practice.</b> Sample each uniform block (same variety, age, soil and bahar) separately, take the same leaf position every time, and ask your laboratory for its own sampling instructions and for the method it uses. A sample from one odd tree is not representative of the orchard. Soil and irrigation-water tests (EC, pH and, for sodic or salty water, sodium and chloride) belong alongside leaf tests.</p>
<h3>Look-alikes: do not diagnose from yellow leaves alone</h3>
<p>ICAR-NRCP notes that much yellowing and tip burn in Indian pomegranate orchards is not a simple shortage. These problems look alike, so confirm with tests before spending on a spray.</p>
""" + table(["What you see", "Nutrient reason it could be", "Other reasons that look the same", "What separates them"], [
    ["Pale new leaves, green veins", "Iron shortage on high-pH calcareous soil", "Waterlogging or root damage; salt injury", "Soil pH and drainage, water EC, leaf iron"],
    ["Burnt leaf edges on older leaves", "Potassium shortage", "Chloride or sodium injury from salty water or muriate of potash", "Water EC and chloride, leaf analysis"],
    ["Yellowing between veins on older leaves", "Magnesium shortage", "Mite or thrips damage", "Leaf magnesium, inspect leaf underside"],
    ["Small narrow curled young leaves", "Zinc shortage", "Viral or other disorders", "Leaf zinc; ask your KVK"],
    ["Whole-branch or whole-tree yellowing and wilting", "Rarely only a nutrient problem", "Wilt, root-knot nematode, collar rot, waterlogging", "See the <a href='/pomegranate-wilt/'>wilt guide</a> and test the soil and roots"],
]) + "<p>Salty water or sodic soil can damage roots and imitate several of these. Read the <a href=\"/pomegranate-irrigation/\">irrigation guide</a> before adding more fertilizer to a yellow, stunted orchard.</p>"),
("immunity", "Company programme: Immunity (Gujarat Bio Organics)", """
<div class="imm"><span class="pillar">Company programme</span> """ + ev("company") + """
<p><b>Disclosure.</b> Gujarat Bio Organics Pvt. Ltd. runs this site and manufactures the products below. This section is the company's own schedule and is not an ICAR, NHB or university recommendation. Everything above this section is independent of it.</p>
<p>The company makes <b>Immunity Pomegranate Special</b>, a crop-specific biostimulant and biofertilizer, with <b>Immunity Gold</b> as an alternating spray and <b>Immunity Granules</b> as the basal soil dose. The 13-step programme below runs from 30 days before flowering to one month before harvest. Doses are per acre as printed by the company. Sprays are 2 ml per litre of water. The "Counted from" column says what each timing is measured from.</p>
""" + sched_table() + """
<p class="small"><b>Step 8.</b> The leaflet says "80 days after starting the treatment" while every other later step counts from flowering, and it does not say what "starting the treatment" means. The step sits between steps 7 and 9 in the leaflet's order, but we print it exactly as the company printed it and have flagged it for the company's technical team to clarify. Until that is done, ask the company which date step 8 counts from before using it.</p>
<p class="small">This page does not cite any controlled comparison of this programme with untreated or institution-only orchards. Follow the current pack label and the label's compatibility instructions. Use it alongside, not instead of, balanced NPK, manure and sound irrigation. Nothing here guarantees yield, fruit size or quality, and results vary with soil, water, weather and care. For a schedule fitted to your orchard, message +91 99787 91167 on WhatsApp.</p></div>"""),
("evidence", "Biostimulants and biofertilizers: what the evidence supports", """
""" + table(["Input", "Evidence in our sources", "Label"], [
    ["Biofertilizers mixed into well-decomposed FYM (see above)", "Described by ICAR-NRCP and MANAGE (2022) as a soil application", ev("official")],
    ["Azotobacter with mycorrhiza", "Better establishment and nutrient uptake in Thar Desert trials", ev("trial")],
    ["Salicylic acid sprays", "Appear in an ICAR-NRCP bacterial blight advisory. Dose, timing and label status are not given here; see the <a href='/bacterial-blight/'>blight guide</a>", ev("official") + " " + ev("unverified", "(label status)")],
    ["Calcium and potassium sprays", "Support rind strength, sugar and less cracking in trials", ev("trial")],
    ["Humic acid and seaweed extract", "Helped drought tolerance and fruit quality under deficit irrigation in trials. They do not replace NPK, manure or drip scheduling", ev("trial")],
    ["Amino acids and silicon as a stand-alone yield replacement", "No controlled Indian pomegranate trial found", ev("unverified")],
]) + "<p>A product can still be useful when the evidence is only a trial. The sensible approach is to get the base programme right first, then trial any biostimulant on a few rows, record what you see, and compare with untreated rows.</p>"),
]

FAQ = [
    ("How much fertilizer does a pomegranate tree need per year?", "For a bearing tree of 5 years or more, ICAR-NRCP and ICAR-CIAH print 625 g N, 250 g P2O5 and 250 g K2O per plant per year, and TNAU prints 625:250:500 g from year 4. These are nutrient quantities from one source each, not a prescription. Confirm with a soil and leaf test."),
    ("How many kg of urea is that per plant?", "625 g of nitrogen is about 1.36 kg of urea per plant per year when urea is the only nitrogen source. If DAP supplies some nitrogen, the urea falls, and the calculator shows both."),
    ("Which NPK fertilizer is best for pomegranate?", "The institutions give nutrient quantities, not a brand or grade. Choose straight fertilizers or a water-soluble grade that delivers the published N, P2O5 and K2O, and use the analysis printed on the bag."),
    ("How much farmyard manure should I give a pomegranate plant?", "It depends on the source. ICAR-NRCP gives 20 to 40 kg for bearing trees in its annual table, ICAR-CIAH 40 kg, TNAU 20 kg plus 10 kg pressmud, and the NHB model 50 kg plus oil cake. An ICAR-NRCP advisory gives 15 to 20 kg, or 10 to 15 kg with 2 kg vermicompost and 2 kg neem cake."),
    ("What is the best fertilizer for pomegranate flowering and fruit set?", "The sources do not name a single product. For fruit set, the research file supports balanced nutrition with farmyard manure and biofertilizers (42.3% fruit set in one Bhagwa trial) and foliar boron only where boron is short."),
    ("Does fertilizer prevent fruit cracking?", "Calcium and boron support rind strength when paired with even irrigation, but uniform drip scheduling is the main control. See the fruit cracking guide."),
    ("Should I use sulphate of potash or muriate of potash?", "Where chloride from salty water or soil is a concern, ICAR-NRCP worked examples use sulphate of potash. Muriate of potash is cheaper and is used in normal soils."),
    ("Is the Immunity programme an ICAR recommendation?", "No. It is the Gujarat Bio Organics company schedule from its own leaflet, shown in a separate labelled section. This page cites no controlled comparison for it. Follow the pack label."),
    ("Can I use the calculator for a young orchard?", "Yes. Pick the plant age. Do not force flowering stress before 18 to 24 months, and keep young plants on the lower, age-specific doses."),
    ("Does the calculator account for the nitrogen in DAP?", "Yes. DAP supplies both nitrogen and phosphate. If DAP alone gives more nitrogen than the target, the calculator sets urea to zero and warns that nitrogen is oversupplied."),
]
PAS = ["pomegranate fertilizer schedule", "pomegranate npk dose per plant", "anar khad dose", "pomegranate manure per tree", "pomegranate micronutrient spray", "pomegranate organic fertilizer", "fertilizer for pomegranate fruit size", "pomegranate fertigation", "pomegranate biostimulant"]
RELATED = [("/pomegranate-bahar/", "Bahar guide", "Timing the rest period, stress and flowering."), ("/pomegranate-irrigation/", "Irrigation guide", "Water by age and bahar."), ("/fruit-cracking/", "Fruit cracking", "Calcium, boron and even watering.")]
SOURCES = [
    {"label": "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices", "url": "https://www.manage.gov.in/publications/eBooks/Hightech%20Pomegranate%20Production%20Practices.pdf", "type": "official", "locator": "Ch. 10 Tables 1 and 2 (p. 48, p. 51); fertigation tables pp. 55 to 57; Ch. 11 p. 59 (biofertilizers)"},
    {"label": "ICAR-CIAH Bikaner (2018). Production Technology of Pomegranate in Arid Region, Technical Bulletin 65", "url": "https://www.icar-ciah.org/include/pdf/technical_bulletin/2018/pomegranate.pdf", "type": "official", "locator": "Table 2, p. 13"},
    {"label": "TNAU Agritech Portal. Horticulture, Lecture 17: Pomegranate", "url": "http://eagri.org/eagri50/HORT181/lec17.pdf", "type": "official", "locator": "p. 5"},
    {"label": "NHB. Pomegranate crop guide", "url": "https://nhb.gov.in/report_files/pomegranate/POMEGRANATE.htm", "type": "extension", "locator": "Section 5.5"},
    {"label": "Nadkarni et al. (2018). Split application of NPK in pomegranate. Int. J. Chem. Stud. 6(6):762 to 764", "url": "https://www.chemijournal.com/archives/2018/vol6issue6/PartN/6-6-7-413.pdf", "type": "trial", "note": "MPKV dose pending verification"},
    {"label": "Rawat et al. (2023). The Pharma Innovation Journal 12(10):1728 to 1731 (SKRAU Bikaner trial)", "url": "https://www.thepharmajournal.com/archives/2023/vol12issue10/PartU/12-10-109-935.pdf", "type": "trial"},
    dict(S.ADVISORY, locator="PDF pp. 3 to 4 (micronutrients including boric acid, sections II.B.I and II.B.II; FYM); PDF p. 3 (gypsum, magnesium sulphate)"),
    {"label": "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018)", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/FAQ-English.pdf", "type": "official", "locator": "gypsum, sulphur, boron, green manure answers"},
    {"label": "Kumar et al. (2019). Flower regulation in pomegranate: a review. Fruits 74(4)", "url": "https://revues.cirad.fr/index.php/fruits/article/download/37309/37299/44448", "type": "trial", "locator": "micronutrient trials, Table 5"},
    {"label": "Kumari et al. (2024). J. Agric. Res. Technol. 49(1), citing Aseri et al. (2008)", "url": "https://jart.co.in/uploads/168/15449_pdf.pdf", "type": "trial", "locator": "Azotobacter and mycorrhiza"},
    {"label": "Marathe and Babu (2015). Indian J. Hortic. (leaf sampling)", "type": "unverified", "note": "abstract only; no URL checked"},
    {"label": "Gujarat Bio Organics. Immunity Pomegranate Special handbill (company schedule)", "type": "company", "note": "company leaflet, not published online"},
]
