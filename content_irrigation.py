from article import table, callout, steps, checks, cards, ev
import sources as S

PATH = "/pomegranate-irrigation/"
UPDATED = "1 December 2026"
SCRIPTS = True
KICKER = "Water and soil guide"
H1 = "Pomegranate Irrigation: Litres per Plant, Drip Run Time, Stages and Water Quality"
TITLE = "Pomegranate Irrigation: Water per Plant, Drip, Salinity"
DESC = "Reference litres per plant by age and bahar, how to set your own drip run time, stage-wise irrigation, and irrigation water quality from FAO and BIS compared side by side."
IMG = ("pomegranate-orchard-fruit-immunity-programme", "Red pomegranate fruits on a young tree beside a path", "Pomegranate fruit in an orchard. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (512, 512)
QUICK = ("ICAR-NRCP and MANAGE give reference water figures for Bhagwa on drip of about 2 to 6 litres per plant per day in year 1, rising to 11 to 34 (Mrig bahar), 6 to 54 (Hasta bahar) or 6 to 70 litres (Ambe bahar) from year 5. "
         "These are reference values, not your orchard's requirement: ICAR-NRCP says needs can range from 2 to 70 litres a day and advises setting irrigation for your own orchard by applying a known run time, checking soil moisture at 15 to 20 cm after 24 hours, and adjusting. "
         "The run time is the litres you want per tree divided by the measured litres per hour that tree's emitters deliver, and this page has a calculator for it. "
         "Controlled water stress for bahar is deliberate and watched; harmful drought is not. During fruit growth, even moisture matters more than the exact amount, because swings are linked to cracking. "
         "Test your irrigation water: salinity, sodium, chloride, boron and alkalinity each matter, and FAO and BIS give different guidance that this page compares instead of merging.")

RTFORM = """<form id="rt-form" class="calc" autocomplete="off"><div class="calc-grid">
<label>Litres you want per tree per day<input id="rt-litres" type="number" inputmode="decimal" min="0.1" max="500" step="0.1" value="30"></label>
<label>Emitters (drippers) per tree<input id="rt-emit" type="number" inputmode="numeric" min="1" max="40" step="1" value="4"></label>
<label>Measured discharge of one emitter (litres per hour)<input id="rt-lph" type="number" inputmode="decimal" min="0.1" max="100" step="0.1" value="4"></label>
</div><noscript><p class="calc-msg">The calculator needs JavaScript. The formula above gives the same answer by hand.</p></noscript></form>
<div id="rt-out" class="calc-out" aria-live="polite"></div>"""

SECTIONS = [
("need", "Reference litres per plant by age and bahar", """
<p>This table is a <b>reference from one institutional source</b> (MANAGE and ICAR-NRCP 2022, Ch. 9 Tables 1 to 3, pp. 45 to 46; """ + ev("official") + """). The ranges are wide because they cover the cooler to hotter stages inside each bahar. It is not the amount your orchard needs.</p>
""" + table(["Orchard age", "Mrig bahar (flowers June to July)", "Hasta bahar (September to October)", "Ambe bahar (January to February)", "Drip layout printed by ICAR-NRCP"], [
    ["Year 1", "2 to 3", "2 to 6", "2 to 6", "1 lateral per row; 1 to 2 drippers of 4 L/h per plant"],
    ["Year 2", "5 to 9", "3 to 12", "3 to 20", "1 lateral per row; 2 drippers per plant"],
    ["Year 3", "6 to 18", "4 to 26", "3 to 36", "2 laterals per row; 4 drippers per plant"],
    ["Year 4", "8 to 27", "5 to 43", "5 to 56", "2 laterals per row; 4 drippers per plant"],
    ["Year 5 onwards", "11 to 34", "6 to 54", "6 to 70", "2 laterals per row; 6 drippers per plant"],
]) + callout("warn", "Why these numbers are only a starting point", "Real need changes with soil texture, weather and evapotranspiration, canopy size, plant age, fruit load, stage, dripper discharge, wetted area and how efficiently the system delivers water. The same tree needs very different water in a cool week and a hot week. ICAR-NRCP's FAQ (Q70 and Q71) says need can range from 2 to 70 litres per plant a day, and advises standardising irrigation for your own orchard rather than relying on a table.") + """
<p>Other benchmarks point the same way but are different measures. NHB reports about 20 cm of annual water under drip, 44% saving against surface irrigation and 64% saving with sugarcane trash mulch, with a 30 to 35% yield gain (""" + ev("extension") + """). ICAR-CIAH reports about 25 litres a day in winter and 50 litres in summer, with 50 to 55% saving from drip (""" + ev("official") + """).</p>"""),
("calibrate", "Set the right amount for your own orchard", """
<p>This is the method ICAR-NRCP's FAQ (Q70 to Q71, as described in the owner's brief; """ + ev("official") + """) recommends in place of a fixed table:</p>
""" + steps([
    ("Pick a known run time", "Start with a duration you can repeat, for example the run time the calculator below gives for a first-guess figure."),
    ("Irrigate, then wait 24 hours", "Give that run time and leave the plot for a day."),
    ("Check soil moisture at 15 to 20 cm", "Dig or probe at the wetted zone, 15 to 20 cm down, after 24 hours. Is the soil moist but not waterlogged? Do this at a few trees, not one."),
    ("Adjust and repeat", "Lengthen the run time if the zone is dry, shorten it if it is soggy, and repeat. Re-check when the weather, stage or tree size changes."),
]) + "<p>Write the final run time down for each block and stage. It will change with season, so keep checking.</p>"),
("layout", "Drip layout and run time", """
<h3>How much water your emitters deliver</h3>
<ol>
<li><b>Count and measure.</b> Count the emitters (drippers) per tree and measure what a few of them really deliver in litres per hour with a container and a clock. Rated discharge on the label is not the same as measured discharge, especially when filters are dirty or pressure is uneven.</li>
<li><b>Delivery per tree per hour = emitters per tree &times; litres per hour per emitter.</b></li>
<li><b>Run time in hours = litres wanted per tree &divide; delivery per tree per hour.</b> Multiply by 60 for minutes.</li>
</ol>
<p><b>Illustrative example only:</b> if you want 30 litres per tree and each tree has 4 emitters measured at 4 L/h each, the tree gets 16 L/h, so the run time is 30 &divide; 16 = 1.875 hours, which is about 1 hour 53 minutes (112.5 minutes, rounded up by the calculator). The 30 litres is an example, not a recommendation.</p>
""" + RTFORM + """
<p>The calculation assumes every emitter delivers what you measured and the pressure is even. Unequal delivery along a lateral means some trees get less than the arithmetic says.</p>
<h3>Layout changes with tree size, not only age</h3>
<p>The table above prints 1 to 6 drippers and 1 to 2 laterals by age. In practice the number and position of emitters should follow the canopy and root spread of your trees, not just their age in years. The wetted area should cover the active root zone, and it should widen as the tree grows.</p>
<p>The MANAGE and ICAR-NRCP book (2022, Ch. 9; """ + ev("official") + """) places drippers 30 to 45 cm from the trunk in years 1 and 2 and 60 to 100 cm away on bearing trees, as recorded in our research file. We treat these as local design guidance for the conditions in that book, to be adjusted for your soil and spacing, and we have not re-opened the page to confirm the context. Keeping water off the trunk collar helps avoid collar rot. On heavy soil, ICAR-NRCP advises raised beds with drainage channels.</p>
<h3>Filters, flushing, pressure and clogging</h3>
<p>These checks are general drip-system practice (""" + ev("extension") + """), not taken from a pomegranate-specific text we hold. ICAR-NRCP's FAQ (Q72) covers emitter clogging, and we have not re-opened it for this release, so read it too.</p>
""" + checks([
    "Clean or flush filters on the maker's schedule, and more often after rain or when the water is muddy.",
    "Flush the ends of laterals so settled particles do not block emitters.",
    "Check pressure at the head and at the far end; large differences mean uneven watering.",
    "Re-measure a few emitters each season. A fall in discharge is an early sign of blocking.",
    "Test the water for iron, manganese and alkalinity. Blocked emitters are often a water-chemistry problem that needs a designed treatment, not a guess.",
]) + """
<h3>Mulch</h3>
<p>Mulch buffers soil moisture and root temperature. An ICAR-CIAH bulletin reports it reduces cracking in arid belts. In Solapur Hasta bahar trials, dry lawn or organic mulch, or black polythene mulch with hydrogel, at 0.30 to 0.40 times reference evapotranspiration gave the best water-use efficiency (""" + ev("trial") + """).</p>"""),
("stages", "Irrigation by stage", """
<p>Controlled water stress to bring on a bahar is a deliberate, watched practice. It is not the same as drought. The table says what the sources describe at each stage and where they differ. It does not replace the soil moisture check above.</p>
""" + table(["Stage", "What the sources describe", "Source type", "Care points"], [
    ["Establishment (non-bearing, years 1 to 2)", "Reference 2 to 6 L per plant per day on drip (year 1) with 1 to 2 drippers; raised beds on heavy soil.", ev("official"), "Do not stress a tree younger than 18 to 24 months to force a bahar."],
    ["Rest period after harvest", "Light irrigation, about 30 to 40% of normal, with rest-period nutrition (IDIPM 2023, as recorded in our research file).", ev("official"), "Rest is not zero water."],
    ["Stress to induce bahar", "Irrigation is stopped until leaves yellow and drop. Lengths differ by source and soil. See the <a href='/pomegranate-bahar/'>bahar guide</a> for the side-by-side table.", ev("official"), "No fixed number of days. Watch roots and twigs. A blight protocol for Mrig tells you to restart if 1 to 2 cm of twig tip begins to dry."],
    ["Restart", "FAQ: a light first irrigation of about one third to one half of normal depth, then a second light one three to four days later. IDIPM (as recorded): about 25 to 30% of normal first, stepping up over 10 to 15 days.", ev("official"), "The two documents differ. Do not average them. Never flood a stressed tree: sudden heavy irrigation causes bud drop and bark splitting."],
    ["Flowering and fruit set", "Moisture stress or sudden swings are linked to fruit drop (FAQ). No source we hold gives a flowering-stage amount.", ev("official"), "Keep moisture even; ask your KVK for local practice."],
    ["Fruit enlargement", "Aim for uniform moisture. Pan-evaporation scheduling at 70 to 80% of pan evaporation, or 0.30 to 0.40 &times; ETr in years 3 and 4, kept leaf chlorophyll high without waterlogging in Solapur trials.", ev("trial"), "A trial schedule, not a universal interval. Another trial abstract recorded 21.3% cracked fruit with a 5-day interval on light soil; that is one result in one soil."],
    ["Maturation and pre-harvest", "No source in our files sets a pre-harvest irrigation cut-off.", ev("unverified"), "Avoid large wet-dry swings, which are linked to cracking. See the <a href='/fruit-cracking/'>cracking guide</a>."],
]) + "<p>Mulch, drainage and even scheduling matter more for cracking than any one irrigation number. The <a href=\"/fruit-cracking/\">fruit cracking guide</a> explains why.</p>"),
("water", "Irrigation water quality: FAO and BIS compared, not merged", """
<p>Send a water sample to a laboratory before drilling more bores or planting. The table shows what each source says, and then what the evidence for pomegranate does and does not tell you. FAO Paper 29 and BIS IS 11624:2019 are general irrigation-water guidance for many crops, written for different purposes, and they do not give one threshold for pomegranate. Soil texture, drainage, leaching and the crop's tolerance all change the risk. Numbers below were read from our research file, and we have not re-opened the original tables.</p>
""" + table(["Test", "FAO general guidance (Paper 29, 1985)", "BIS guidance (IS 11624:2019)", "Pomegranate evidence and limits", "What to do"], [
    ["Salinity (ECw, dS/m)", "Below 0.7: no restriction. 0.7 to 3.0: slight to moderate. Above 3.0: severe.", "Crop- and soil-specific. Higher ECw is allowed for medium-tolerant crops on coarse soil (up to about 6 to 8).", "BIS classes pomegranate as medium tolerant of soil salinity. One Rajasthan survey (below) is the only field evidence in our file.", "Test the water and the soil. Higher ECw needs coarse soil, drip and leaching; do not read the BIS upper range as a safe level."],
    ["SAR and EC together", "Sodium risk to infiltration depends on SAR together with EC. Breakpoints near 3 and 9 are recorded in our file.", "SAR bands up to 10 for good, above 10 high.", "No pomegranate-specific SAR limit in our sources.", "Do not judge SAR alone. Ask the lab to read SAR with EC and soil type."],
    ["Residual sodium carbonate (RSC, meq/L)", "Not tabulated in our file.", "Below 2.5 good; 2.5 to 4.0 marginal; above 4.0 alkali.", "No pomegranate-specific limit.", "If RSC is high, gypsum need must be calculated by a lab from the water and soil analysis, not a blanket rate."],
    ["Chloride (meq/L)", "Below 4: no problem for surface irrigation; 4 to 10 slight to moderate; above 10 severe. Lower limits where leaves are wetted by sprinklers.", "Given in mg/L with its own bands.", "Sensitivity depends on crop and irrigation method. We found no single pomegranate threshold.", "Use sulphate of potash instead of muriate of potash where chloride is high (ICAR-NRCP worked examples). Keep leaves dry."],
    ["Bicarbonate and alkalinity (meq/L)", "Below 1.5 no problem for overhead sprinklers; 1.5 to 8.5 slight to moderate; above 8.5 severe.", "Clause on emitter scaling and foliar deposits.", "High bicarbonate affects emitter scaling and nutrient availability, which is a different issue from salinity.", "Design any treatment from a full analysis."],
    ["Boron (mg/L)", "Below 0.7 good; 0.7 to 3.0 slight to moderate; above 3.0 severe.", "Low below 1.0, medium 1 to 2, high above.", "Gap between enough and toxic is narrow.", "Test water boron before adding boron sprays."],
    ["pH", "Normal range 6.5 to 8.4.", "Normal range in the clauses.", "pH alone does not decide dripper scaling.", "Do not use pH as the only scaling test. Scaling depends on alkalinity or bicarbonate together with calcium, magnesium and pH, so treatment should be designed from analysis."],
    ["Iron and manganese (emitter clogging)", "Not tabulated in our file.", "Clogging risk parameters: low iron and manganese needed to avoid blocking.", "Relevant to drip systems in general, not pomegranate yield.", "Test for them if emitters block; treat on the basis of analysis."],
]) + "<p>Sodic soil (pH above 8.5 and exchangeable sodium above 13%, per BIS as recorded in our file) needs a laboratory gypsum requirement and leaching. Gypsum rate depends on measured gypsum requirement, soil properties and the water analysis.</p>"),
("saline", "A salinity case study, with its limits", """
<p>Morwal et al. (2020; """ + ev("survey") + """) surveyed 45 Bhagwa orchards, 5 to 7 years old, in Barmer, Rajasthan, on coarse arid soil under drip, using tube-well water from ECw 2.5 to 12 dS/m. Orchards at ECw below 4 gave 18.46 kg per tree, those at 4 to 8 gave 16.52 kg (about 10.5% lower) and those above 8 gave 11.70 kg (about 36.6% lower). Average fruit weight fell from 259.6 g to 196.4 g and sugar (TSS) rose slightly.</p>
""" + callout("warn", "How to read this", "This is an observational survey in one district, one cultivar, one soil type and one irrigation method. It is not a universal safe limit and it is not a recommendation to irrigate at ECw 4 to 8 dS/m. The drop in yield above 8 dS/m is a warning signal in that survey, and yield was already lower in the 4 to 8 group.") + """
<p>In Kutch and Banaskantha, ICAR-NRCP's FAQ points to drip with periodic leaching, gypsum and sulphate of potash instead of muriate of potash to avoid adding chloride. Our research file also records that the FAQ advises planting on the middle slant of a raised ridge, not on top, for saline soil. The exact question number in the FAQ was not confirmed, so check the original. We have not published a leaching percentage because we could not trace one to a specific table.</p>"""),
("mistakes", "Common irrigation mistakes", """
""" + checks([
    "Watering by calendar instead of by plant age, bahar stage and soil moisture.",
    "Relying on a table of litres instead of checking soil moisture at 15 to 20 cm.",
    "Letting soil dry in fruit growth and then irrigating heavily, which is linked to splitting fruit.",
    "Drippers placed against the trunk, wetting the collar.",
    "Heavy black soil planted flat, with no raised bed or drain.",
    "Using salty water without a leaching plan or without a water test.",
    "Flooding a stressed tree at restart.",
]) + """
<p>Wilt is a soil-borne disease helped by waterlogging, so good drainage is part of disease control. See the <a href="/pomegranate-wilt/">wilt guide</a>.</p>"""),
]

FAQ = [
    ("How much water does a pomegranate plant need per day?", "As a reference, ICAR-NRCP and MANAGE give 2 to 6 litres a day in year 1, and from year 5 about 11 to 34 (Mrig bahar), 6 to 54 (Hasta bahar) or 6 to 70 litres (Ambe bahar) on drip. Your orchard's need depends on soil, weather, canopy, stage and your system, so calibrate it by checking soil moisture at 15 to 20 cm after 24 hours."),
    ("How do I work out how long to run my drip?", "Divide the litres you want per tree by the litres per hour all of that tree's emitters deliver together, using measured discharge. For example, 30 litres with 4 emitters of 4 L/h each is 30 divided by 16, which is 1.875 hours or about 1 hour 53 minutes. That example is illustrative only."),
    ("How many drippers per plant?", "ICAR-NRCP prints 1 to 2 drippers of 4 litres per hour in years 1 and 2, four in years 3 and 4, and up to six from year 5. The right number follows the canopy and root spread of your trees, not only age."),
    ("How far from the trunk should drippers be?", "The MANAGE and ICAR-NRCP book gives 30 to 45 cm in years 1 and 2 and 60 to 100 cm for bearing trees. Treat these as design guidance to adjust for your soil and tree size."),
    ("How long to stop water for flowering?", "There is no fixed number. The documents give different lengths by soil, and stress should be watched, not timed. See the bahar guide."),
    ("How do I restart irrigation after stress?", "ICAR-NRCP's FAQ describes a light first irrigation of one third to one half of normal depth, repeated after three to four days, then stepped up. Another ICAR-NRCP schedule gives a smaller first irrigation. Do not flood a stressed tree."),
    ("Can pomegranate grow with salty water?", "BIS classes it as medium tolerant of soil salinity. In one Barmer survey on coarse soil with drip, yield fell by about 36.6% above 8 dS/m. That is a warning from one survey, not a safe limit. Test your water and soil."),
    ("Does keeping water pH low stop drip scaling?", "No source we hold supports a blanket rule. Scaling depends mainly on alkalinity or bicarbonate with calcium, magnesium and pH, so any water treatment should be designed from a full water analysis."),
    ("Does irrigation affect fruit cracking?", "Uneven watering during fruit growth is linked to cracking. One trial abstract recorded 21.3% cracking with a 5-day interval on light soil, which is one result in one soil, not a rule."),
    ("Does mulching save water?", "NHB reports 64% water saving with sugarcane trash mulch under drip, and trials show better water-use efficiency with organic mulch. Results depend on your soil and climate."),
]
PAS = ["pomegranate drip irrigation", "anar sinchai", "pomegranate water requirement", "pomegranate irrigation schedule", "drip layout for pomegranate", "saline water pomegranate", "pomegranate mulching", "anar ka paani"]
RELATED = [("/fruit-cracking/", "Fruit cracking", "Even watering and boron."), ("/pomegranate-bahar/", "Bahar guide", "Rest, stress and restart."), ("/pomegranate-spacing/", "Spacing and plants per acre", "Layout before drip design.")]
SOURCES = [
    S.with_locator(S.MANAGE, "Ch. 9 Tables 1 to 3, pp. 45 to 46"),
    S.with_locator(S.FAQ, "Q69 to Q72 (drip layout, water need, calibration, clogging) as cited in the owner's brief; ridge advice as recorded in our research file"),
    S.with_locator(S.CIAH, "pp. 5, 14, 25"),
    dict(S.NHB_GUIDE, locator="Section 5.6.1"),
    S.FAO29,
    S.BIS,
    S.MORWAL,
    S.MESHRAM,
    S.MARATHE,
    S.IDIPM,
]
