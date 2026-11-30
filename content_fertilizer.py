from article import table, callout, steps, checks, cards

PATH = "/pomegranate-fertilizer/"
KICKER = "Fertilizer guide and calculator"
H1 = "Pomegranate Fertilizer: Dose per Plant, Schedule, Calculator and the Immunity Programme"
TITLE = "Pomegranate Fertilizer Dose per Plant, Schedule, Calculator"
DESC = "Pomegranate fertilizer dose by plant age from ICAR-NRCP, ICAR-CIAH and TNAU, a calculator to urea, SSP, DAP and potash per acre, and the Immunity schedule."
IMG = ("pomegranate-fruit-on-tree-immunity-programme-1", "Large red pomegranate fruit hanging on a tree among green leaves", "Pomegranate fruit on the tree. Photo: Gujarat Bio Organics farm visit. Fruit size and colour vary with variety, soil, water and care.")
IMG_WH = (1280, 830)
SCRIPTS = True
QUICK = ("For a bearing orchard (year 5 onwards), ICAR-NRCP Solapur, ICAR-CIAH Bikaner and MPKV Rahuri print 625 g nitrogen, 250 g P2O5 and 250 g K2O per plant per year, with 20 to 45 kg farmyard manure. "
         "TNAU Coimbatore prints 625:250:500 g from year 4. Younger plants get less, and one third to one half of the dose goes on as a basal dose at the end of the rest period. "
         "Use the calculator below to turn any of these into kilograms of urea, SSP, DAP or potash per plant and per acre, then confirm with a soil and leaf test. "
         "The page also lists the Immunity biostimulant programme from Gujarat Bio Organics, shown separately because it is a company schedule and not an institutional recommendation.")

FORM = """<form id="fz-form" class="calc" autocomplete="off">
<div class="calc-grid">
<label>Whose recommendation?<select id="fz-preset"></select></label>
<label>Plant age<select id="fz-age"></select></label>
<label>Spacing<select id="fz-spacing"></select></label>
<label>Living plants per acre<input id="fz-plants" type="number" inputmode="decimal" min="1" max="999" step="0.1"></label>
<label>Fertilizers I will use<select id="fz-mode"><option value="straight">Urea + SSP + MOP</option><option value="dap_mop">DAP + Urea + MOP</option><option value="dap_sop">DAP + Urea + SOP (no chloride)</option></select></label>
</div>
<p class="small">The plant count starts at the figure worked out from the spacing. Replace it with your real number of living plants.</p>
<noscript><p class="calc-msg">The calculator needs JavaScript. The tables on this page give the same doses per plant.</p></noscript>
</form>
<div id="fz-out" class="calc-out" aria-live="polite"></div>"""

SCHED = [
    ("Before flowering", [("1", "30 days before flowering", "Basal (soil)", "Immunity Granules", "24 kg per acre"), ("2", "8 to 10 days before flowering", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
    ("Flowering to fruit set", [("3", "15 days after flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre of water"), ("4", "30 days after flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                                ("5", "45 days after flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("6", "60 days after flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                                ("7", "At fruit setting", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
    ("Fruit growth", [("8", "80 days after starting the treatment", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("9", "95 days after flowering", "Spray", "Immunity Gold", "2 ml per litre"),
                      ("10", "110 days after flowering", "Spray", "Immunity Pomegranate Special", "2 ml per litre"), ("11", "When fruit is bigger than 50 mm", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre"),
                      ("12", "140 days after flowering", "Spray", "Immunity Gold", "2 ml per litre")]),
    ("Before harvest", [("13", "1 month before harvest", "Drip or channel", "Immunity Pomegranate Special", "1 litre per acre")]),
]


def sched_table():
    rows = ""
    for g, items in SCHED:
        rows += f'<tr class="grp"><td colspan="5">{g}</td></tr>'
        for r in items:
            rows += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return ('<div class="tbl-wrap"><table class="tbl sched"><thead><tr><th>Step</th><th>When</th><th>How</th><th>Product</th><th>Dose</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


SECTIONS = [
("doses", "Published NPK doses by plant age", """
<p>Four institutions give a clear table for Indian conditions. The numbers below are grams of nutrient per plant per year, written as N : P<sub>2</sub>O<sub>5</sub> : K<sub>2</sub>O. Phosphorus and potash in these tables are read as P<sub>2</sub>O<sub>5</sub> and K<sub>2</sub>O. Plant age counts from planting.</p>
""" + table(["Institution (area, soil)", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5 onwards", "Manure per plant"], [
    ["ICAR-NRCP Solapur (Maharashtra, shallow and murrum soils)", "250:125:125", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:250</b>", "10, 20, 30, 40 kg in years 1 to 4; 20 to 40 kg after"],
    ["ICAR-CIAH Bikaner (Rajasthan, arid sandy soils)", "250:125:125", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:250</b>", "10, 20, 30, 40 kg, then 40 kg"],
    ["MPKV Rahuri (Maharashtra, medium black and murrum)", "not given", "not given", "not given", "not given", "<b>625:250:250</b>", "40 to 50 kg"],
    ["TNAU Coimbatore (Tamil Nadu, red and loam)", "250:125:125", "500:125:125", "500:125:250", "<b>625:250:500</b>", "<b>625:250:500</b>", "20 kg FYM plus 10 kg pressmud"],
    ["NHB model (all India)", "not given", "not given", "not given", "not given", "600 to 700 : 200 to 250 : 200 to 250", "50 kg FYM plus 3.5 kg oil cake"],
]) + """
<p>The same bearing dose has been tried at higher levels in research. A trial at SKRAU Bikaner used 650:500:500 g per plant as an experimental treatment, which is a trial result and not a package of practices. We could not find an openly published Gujarat or Karnataka university table for pomegranate, so we do not print one. If your state university has its own table, follow it and use the calculator with the closest published dose only as a comparison.</p>"""),
("calc", "Fertilizer calculator", """
<p>Choose the source, the plant age, the spacing and the fertilizers you buy. The calculator turns the published nutrient dose into kilograms of fertilizer per plant and per acre. It uses urea 46% N, single super phosphate 16% P<sub>2</sub>O<sub>5</sub>, DAP 18% N and 46% P<sub>2</sub>O<sub>5</sub>, muriate of potash 60% K<sub>2</sub>O and sulphate of potash 50% K<sub>2</sub>O.</p>
""" + FORM + """
<p>Sulphate of potash is offered because ICAR-NRCP and the research file use it where chloride from muriate of potash is a worry, for example in saline sandy soils of Kutch. If your irrigation water or soil is salty, read the <a href="/pomegranate-irrigation/">irrigation guide</a> before choosing.</p>"""),
("when", "When to apply: basal dose, then splits", """
<p>Pomegranate is fed around the bahar cycle, not by the calendar. ICAR-NRCP advises that at the end of the rest period you apply one third of the nitrogen, half of the phosphorus and one third of the potash together with farmyard manure as the basal dose. The rest goes on during the crop, mostly through the drip line in many small doses between about day 50 and day 214 after defoliation. ICAR-CIAH uses a simpler pattern: one third of the dose before cropping (May for Mrig bahar) and two thirds during cropping.</p>
<p>The NHB model puts all the phosphorus and potash and half of the nitrogen at the first irrigation after the stress period, and the other half of the nitrogen three weeks later. MPKV Rahuri tested a four-stage split that gave 50% of N, 40% of P and 25% of K at the basal stage, then more at fruit set, fruit development and just before harvest.</p>""" + callout("warn", "A printed schedule that does not add up", "When we added up the fertigation splits printed in the MANAGE and ICAR-NRCP book (2022), they delivered about 400 kg N and 296 kg K<sub>2</sub>O per hectare, not the 462 kg N and 185 kg K<sub>2</sub>O that 625:250:250 g per plant works out to at 740 plants per hectare. We therefore do not copy that fertigation table. Use the annual dose and ask your agronomist for splits that add up to it.")),
("organic", "Farmyard manure, vermicompost and green manure", """
<p>For a bearing tree ICAR-NRCP advises 15 to 20 kg of farmyard manure per plant, or 10 to 15 kg of farmyard manure with 2 kg of vermicompost and 2 kg of neem cake per plant, at the time stress is released. Its general annual tables give 20 to 40 kg of farmyard manure. Where sunhemp (<i>Crotalaria juncea</i>) or dhaincha (<i>Sesbania</i>) is grown for 8 to 10 weeks and ploughed in at early flowering, the same institution counts it as a soil-building practice.</p>
<p>For a farmer who wants a mostly organic programme, the NRCP combination at 299.5 plants per acre works out to roughly 4,500 to 6,000 kg of farmyard manure per acre, or 3,000 to 4,500 kg plus about 600 kg each of vermicompost and neem cake. No institution in our sources gives a nitrogen credit for these, so the calculator does not subtract one.</p>"""),
("micro", "Calcium, magnesium, zinc, boron and iron", """
<p>The calculator covers N, P and K only. The same institutions give these secondary and micronutrient doses.</p>
""" + table(["Nutrient", "Soil dose printed", "Foliar dose printed", "Why it is listed"], [
    ["Calcium", "Gypsum 500 to 700 g per plant (ICAR-NRCP advisory 1.14 kg per tree)", "Calcium chloride 0.5 to 2% in trials", "Rind strength, colour and less cracking when irrigation is regular"],
    ["Magnesium", "Magnesium sulphate 300 g per tree", "0.5% in a trial", "Yellowing between the veins of older leaves"],
    ["Sulphur", "Elemental sulphur 20 to 30 g per plant in the root zone", "-", "Lowers pH around roots in calcareous soil"],
    ["Zinc", "Zinc sulphate 10 to 25 kg per hectare in trials", "Zinc sulphate 3 g per litre at leaf or bud initiation", "Fruit size and sugar in trials"],
    ["Manganese", "-", "Manganese sulphate 6 g per litre at leaf or bud initiation", "Fruit size and juice in trials"],
    ["Boron", "Borax only rarely, because the safe range is narrow", "Boric acid 2.5 g per litre, three sprays: before bud and twice at 30-day gaps after set", "ICAR-NRCP pairs foliar boron with soil gypsum to reduce young-fruit cracking"],
    ["Iron", "Iron sulphate with farmyard manure on calcareous soil", "Chelated iron in trials", "Pale new leaves in calcareous murrum and Kutch soils"],
]) + "<p>Zinc, manganese and boron are foliar sprays at low concentrations. A strong spray burns leaves, so measure carefully and do not mix products without checking the labels.</p>"),
("test", "Soil and leaf testing", """
<p>ICAR-NRCP gives leaf norms for orchards yielding 15.6 to 18.8 tonnes per hectare. Sample the 10th leaf pair counted from the tip of a growing shoot in February to March, or when leaves are fully mature before flowering. The optimum ranges are nitrogen 0.91 to 1.66%, phosphorus 0.12 to 0.18%, potassium 0.61 to 1.59%, calcium 0.77 to 2.02%, magnesium 0.16 to 0.42% and sulphur 0.16 to 0.26%. For micronutrients the ranges are iron 71 to 214 ppm, manganese 29 to 89 ppm, zinc 14 to 72 ppm and copper 29 to 72 ppm. A boron norm was not verified in our sources.</p>
<p>Most yellowing and tip burn in Indian pomegranate orchards comes from iron deficiency in high-pH, calcareous soil, from chloride and sodium in salty water, or from zinc and magnesium shortage. These are often mistaken for wilt. A soil test, a water test (EC and pH) and a leaf test tell them apart before you spend on a spray.</p>"""),
("immunity", "The Immunity pomegranate programme (Gujarat Bio Organics)", """
<div class="imm"><span class="pillar">Company schedule</span>
<p>Gujarat Bio Organics, who run this site, make <b>Immunity Pomegranate Special</b>, a crop-specific biostimulant and bio fertilizer for pomegranate, with <b>Immunity Gold</b> as an alternating spray and <b>Immunity Granules</b> as the basal soil dose. The 13-step programme below runs from 30 days before flowering to one month before harvest. Doses are per acre; sprays are 2 ml per litre of water.</p>
""" + sched_table() + """
<p class="small">This is the company's own schedule from its pomegranate leaflet. It is not an ICAR, NHB or university recommendation, and this page does not cite a controlled trial for it. It is used alongside, not instead of, balanced NPK, farmyard manure and a sound irrigation schedule. Read the pack label before use, and call the help line on WhatsApp at +91 99787 91167 for a schedule fitted to your orchard. Step 8 counts from the start of treatment while the other later steps count from flowering, exactly as the leaflet prints it. Results from any programme vary with soil, water, weather and care, and nothing here is a guarantee.</p></div>
<p>What biostimulants can and cannot do in pomegranate is covered in the next section so that you can judge any product on its evidence.</p>"""),
("evidence", "Biostimulants and biofertilizers: what the evidence supports", """
""" + table(["Input", "Evidence in our sources", "Status"], [
    ["Biofertilizers (Aspergillus niger AN27, mycorrhiza, Penicillium pinophilum, Trichoderma, Pseudomonas fluorescens, Paecilomyces lilacinus), mixed into farmyard manure for 10 days", "Recommended by ICAR-NRCP and MANAGE (2022); used in soil, not through drip", "Official recommendation"],
    ["Azotobacter with mycorrhiza", "Better establishment and nutrient uptake in Thar Desert trials", "Peer-reviewed trial"],
    ["Salicylic acid at 0.3 g per litre, four sprays a month apart", "In the ICAR-NRCP advisory to support resistance against bacterial blight", "Official recommendation"],
    ["Calcium and potassium sprays", "Support rind strength, sugar and less cracking in trials", "Peer-reviewed trial"],
    ["Humic acid and seaweed extract", "Helped drought tolerance and fruit quality under deficit irrigation in trials; they do not replace NPK, manure or drip scheduling", "Peer-reviewed trial"],
    ["Amino acids and silicon as a stand-alone yield replacement", "No controlled Indian pomegranate trial found", "Not verified"],
]) + "<p>A product can still be useful when the evidence is a trial and not a package of practices. The sensible approach is to keep the base programme right first, then trial any biostimulant on a few rows, record what you see, and compare with untreated rows.</p>"),
]

FAQ = [
    ("How much fertilizer does a pomegranate tree need per year?", "A bearing tree from year 5 gets 625 g nitrogen, 250 g P2O5 and 250 g K2O per year under ICAR-NRCP, ICAR-CIAH and MPKV Rahuri, and 625:250:500 g under TNAU, plus farmyard manure."),
    ("How many kg of urea is that per plant?", "625 g of nitrogen is about 1.36 kg of urea per plant per year when urea is the only nitrogen source. If DAP supplies some nitrogen, the urea falls, and the calculator shows both."),
    ("Which NPK fertilizer is best for pomegranate?", "The institutions give nutrient quantities, not a brand or grade. Choose straight fertilizers or a water-soluble grade that delivers the published N, P2O5 and K2O, and confirm with a soil and leaf test."),
    ("How much farmyard manure should I give a pomegranate plant?", "ICAR-NRCP gives 15 to 20 kg per bearing plant, or 10 to 15 kg with 2 kg vermicompost and 2 kg neem cake. Its annual tables give 20 to 40 kg."),
    ("What is the best fertilizer for pomegranate flowering and fruit set?", "The sources do not name a single product. For fruit set, the research file supports balanced nutrition with farmyard manure and biofertilizers (42.3% fruit set in one Bhagwa trial) and foliar boron where boron is short."),
    ("Does fertilizer prevent fruit cracking?", "Calcium and boron help rind strength when paired with even irrigation. Uniform drip scheduling is the main control. See the fruit cracking guide."),
    ("Should I use sulphate of potash or muriate of potash?", "Where chloride from salty water or soil is a concern, ICAR-NRCP worked examples use sulphate of potash. Muriate of potash is cheaper and is used in normal soils."),
    ("Is the Immunity programme an ICAR recommendation?", "No. It is the Gujarat Bio Organics schedule from its own leaflet, shown in a separate box. Read the pack label, and treat the institutional doses above as the base programme."),
    ("Can I use the calculator for a young orchard?", "Yes. Pick the plant age. Do not force flowering stress before 18 to 24 months, and keep young plants on the lower, age-specific doses."),
]
PAS = ["pomegranate fertilizer schedule", "pomegranate npk dose per plant", "anar khad dose", "pomegranate manure per tree", "pomegranate micronutrient spray", "pomegranate organic fertilizer", "fertilizer for pomegranate fruit size", "pomegranate fertigation", "pomegranate biostimulant"]
RELATED = [("/pomegranate-bahar/", "Bahar guide", "Timing the rest period, stress and flowering."), ("/pomegranate-irrigation/", "Irrigation guide", "Water by age and bahar."), ("/fruit-cracking/", "Fruit cracking", "Calcium, boron and even watering.")]
SOURCES = [
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, Ch. 10 Table 2 and Ch. 11. manage.gov.in.",
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65, Table 2.",
    "TNAU Agritech Portal. Horticulture, Lecture 17 (pomegranate), eagri.org.",
    "NHB. Pomegranate package, Section 5.5, nhb.gov.in.",
    "Nadkarni et al. (2018). Int. J. Chem. Stud. 6(6):762 to 764 (MPKV Rahuri split).",
    "Rawat et al. (2023). The Pharma Innovation Journal 12(10):1728 to 1731 (SKRAU trial).",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018) and Bimonthly Advisory for Bearing Orchards, Dec 2023 to Jan 2024.",
    "Marathe and Babu (2015). Indian J. Hortic. (leaf sampling); MANAGE and ICAR-NRCP (2022) Ch. 10 Table 1 (DRIS norms).",
    "Kumar et al. (2019). Fruits 74(4) (micronutrient trials); Aseri et al. (2008), cited in Kumari et al., J. Agric. Res. Tech. 49(1), 2024 (Azotobacter and mycorrhiza).",
    "Gujarat Bio Organics. Immunity Pomegranate Special handbill (company schedule).",
]
