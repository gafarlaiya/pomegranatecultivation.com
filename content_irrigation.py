from article import table, callout, steps, checks, cards

PATH = "/pomegranate-irrigation/"
KICKER = "Water and soil guide"
H1 = "Pomegranate Irrigation: Litres per Plant by Age and Bahar, Drip Layout and Water Quality"
TITLE = "Pomegranate Irrigation: Water per Plant, Drip, Salinity"
DESC = "How many litres of water a pomegranate plant needs by age and bahar, drip layout, mulching, stress and restart, and irrigation water quality limits from FAO and BIS."
IMG = ("pomegranate-orchard-fruit-immunity-programme", "Red pomegranate fruits on a young tree beside a path", "Pomegranate fruit in an orchard. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (512, 512)
QUICK = ("ICAR-NRCP and MANAGE give daily water for Bhagwa pomegranate on drip as 2 to 6 litres per plant in year 1, rising to 11 to 34 litres (Mrig bahar), 6 to 54 litres (Hasta bahar) or 6 to 70 litres (Ambe bahar) from year 5, delivered through 2 to 6 drippers per plant. "
         "Irrigation is withheld for 30 to 60 days to induce flowering, then restarted in light steps. Uneven watering during fruit growth is the main trigger of cracking. "
         "For drip, good water has pH below about 7, salinity (ECw) below 0.7 dS/m and low chloride and boron. Pomegranate is medium tolerant to salt, but yield falls sharply above about 8 dS/m in field surveys.")

SECTIONS = [
("need", "Daily water by age and bahar (ICAR-NRCP standard)", """
<p>The table gives litres per plant per day on drip, from the MANAGE and ICAR-NRCP book (2022). The wide ranges reflect the season within each bahar: the low figure is for the cool, low-demand stage and the high figure for peak fruit growth in hot weather. Use a soil moisture check and local weather as a guide, not just the table.</p>
""" + table(["Orchard age", "Mrig bahar (flowers June to July)", "Hasta bahar (September to October)", "Ambe bahar (January to February)", "Drip layout (ICAR-NRCP)"], [
    ["Year 1", "2 to 3", "2 to 6", "2 to 6", "1 lateral per row; 1 to 2 drippers of 4 L/h per plant"],
    ["Year 2", "5 to 9", "3 to 12", "3 to 20", "1 lateral per row; 2 drippers per plant"],
    ["Year 3", "6 to 18", "4 to 26", "3 to 36", "2 laterals per row; 4 drippers per plant"],
    ["Year 4", "8 to 27", "5 to 43", "5 to 56", "2 laterals per row; 4 drippers per plant"],
    ["Year 5 onwards", "11 to 34", "6 to 54", "6 to 70", "2 laterals per row; 6 drippers per plant"],
]) + """
<p>Other benchmarks agree in direction. NHB reports about 20 cm of annual water under drip, with 44% saving against surface irrigation and 64% saving when sugarcane trash mulch is added, along with a 30 to 35% yield gain. ICAR-CIAH reports 25 litres a day in winter to 50 litres in summer, with 50 to 55% water saving from drip.</p>"""),
("layout", "Drip layout, mulch and basin", """
<p>Place drippers 30 to 45 cm from the trunk in years 1 and 2 and 60 to 100 cm away on bearing trees, matching the zone where feeder roots work. Water sitting at the collar is a way to invite collar rot and wilt. On heavy soil, ICAR-NRCP says to plant on raised beds, 2 feet wide on each side of the stem and 1 foot high, with drainage channels.</p>
<p>Mulch buffers soil moisture and root temperature, and an ICAR-CIAH bulletin reports it reduces cracking in arid belts. In Solapur Hasta bahar trials, dry lawn or organic mulch, or black polythene mulch with hydrogel, at 0.30 to 0.40 times reference evapotranspiration gave the best water-use efficiency.</p>"""),
("stress", "Stopping and restarting water for bahar", """
""" + steps([
    ("Stress", "Stop irrigation for 30 days on sandy soil and 45 to 60 days on heavy soil before the flowering you want. Light soil is dried less because roots die quickly."),
    ("Restart", "After pruning and ethephon defoliation, apply basal manure and fertilizer and give a light first irrigation of about one third to one half of normal depth, then a second light irrigation three to four days later. Raise to the normal schedule as new shoots appear."),
    ("Avoid shock", "A sudden heavy flood after stress causes bud drop and bark splitting. This is a bigger risk than too little water at restart."),
]) + "<p>The full bahar programme, including rest period and dry exposure of bare stems, is in the <a href='/pomegranate-bahar/'>bahar guide</a>."),
("scheduling", "Even watering and fruit cracking", """
<p>After fruit sets, the aim changes from stress to evenness. In a trial abstract cited by the research file, a 5-day irrigation interval on light soils gave 21.3% cracked fruit. Pan evaporation scheduling at 70 to 80% of CPE, or 0.30 to 0.40 times ETr in years 3 and 4, kept leaf chlorophyll high, the canopy cool and nutrient uptake good without waterlogging. Whatever method you use, avoid dry spells followed by heavy irrigation. The <a href="/fruit-cracking/">fruit cracking guide</a> explains why.</p>"""),
("water", "Irrigation water quality: what to test", """
<p>Send a water sample to a laboratory before drilling more bores or planting. The table uses FAO Irrigation and Drainage Paper 29 (1985) and BIS IS 11624:2019.</p>
""" + table(["Test", "Unit", "Good", "Slight to moderate problem", "Severe problem"], [
    ["Salinity (ECw)", "dS/m", "below 0.7", "0.7 to 3.0", "above 3.0 (BIS allows up to about 6 to 8 for medium-tolerant crops on coarse soil)"],
    ["pH", "-", "6.5 to 8.4; below 7.0 for drip to avoid scaling", "outside 6.5 to 8.4", "above 8.5"],
    ["SAR", "-", "below 3 (FAO, woody crops) or below 10 (BIS)", "3 to 9", "above 9 (FAO) or above 10 (BIS)"],
    ["Residual sodium carbonate", "meq/L", "below 2.5", "2.5 to 4.0", "above 4.0; gypsum needed"],
    ["Chloride", "meq/L", "below 4", "4 to 10", "above 10"],
    ["Bicarbonate", "meq/L", "below 1.5 for overhead sprinklers", "1.5 to 8.5", "above 8.5 (emitter scaling)"],
    ["Boron", "mg/L", "below 0.7 (FAO) or 1.0 (BIS)", "0.7 to 3.0", "above 3.0"],
    ["Iron and manganese (clogging)", "mg/L", "iron below 0.15 to 0.20; manganese below 0.10", "iron 0.2 to 1.5", "iron or manganese above 1.5"],
]) + """
<p>Pomegranate is classed as medium tolerant of soil salinity (BIS), tolerating soil ECe up to about 6 dS/m and ESP up to 6.78%. Soil is sodic when pH is above 8.5 and ESP above 13%.</p>"""),
("saline", "Field experience with salty borewell water", """
<p>A survey of 45 Bhagwa orchards (5 to 7 years old) in Barmer, Rajasthan, used tube-well water from ECw 2.5 to 12 dS/m. Orchards at ECw below 4 gave 18.46 kg per tree, those at 4 to 8 gave 16.52 kg (10.5% lower), and those above 8 gave 11.70 kg (36.6% lower). Average fruit weight dropped from 259.6 g to 196.4 g. Sugar (TSS) rose slightly. This is one survey on coarse arid soil with drip, not a promise for your farm.</p>
<p>In Kutch and Banaskantha, ICAR-NRCP's FAQ points to drip with periodic leaching, gypsum, and sulphate of potash instead of muriate of potash to avoid adding chloride. To manage saline soil, leach salt below the root zone with frequent light drip pulses (a 15 to 20% leaching fraction), mulch the basin, and plant on the middle slant of a ridge, never on top. For sodic soil, gypsum at 50% of the laboratory gypsum requirement, with 20 to 40 kg farmyard manure per plant, followed by leaching.</p>"""),
("mistakes", "Common irrigation mistakes", """
""" + checks([
    "Watering by calendar instead of by plant age, bahar stage and soil moisture.",
    "Letting soil dry in fruit growth and then irrigating heavily, which splits fruit.",
    "Drippers placed against the trunk, wetting the collar.",
    "Heavy black soil planted flat, with no raised bed or drain.",
    "Using high-salt water without a leaching plan or without switching to sulphate of potash.",
    "Flooding a stressed tree at restart.",
]) + """
<p>Wilt is a soil-borne disease helped by waterlogging, so good drainage is part of disease control. See the <a href="/pomegranate-wilt/">wilt guide</a>.</p>"""),
]

FAQ = [
    ("How much water does a pomegranate plant need per day?", "ICAR-NRCP gives 2 to 6 litres a day in year 1, and from year 5 about 11 to 34 litres (Mrig bahar), 6 to 54 (Hasta bahar) or 6 to 70 litres (Ambe bahar) on drip."),
    ("How many drippers per plant?", "One to two drippers of 4 litres per hour in year 1 and 2, four in years 3 and 4, and up to six from year 5 onwards (ICAR-NRCP)."),
    ("How far from the trunk should drippers be?", "30 to 45 cm in years 1 and 2 and 60 to 100 cm for bearing trees."),
    ("How long to stop water for flowering?", "30 days on sandy soil and 45 to 60 days on heavy soil, until leaves yellow and drop."),
    ("How do I restart irrigation after stress?", "Start with a light irrigation of one third to one half of normal depth, repeat in three to four days, then step up to the normal schedule."),
    ("Can pomegranate grow with salty water?", "It is medium tolerant. In one Rajasthan survey yield fell by about 36.6% above 8 dS/m. Use drip, leaching, mulch and sulphate of potash, and test your water."),
    ("What pH should irrigation water have for drip?", "6.5 to 8.4 is the general range, and below 7.0 helps prevent scaling in drip lines."),
    ("Does irrigation affect fruit cracking?", "Yes. Uneven watering during fruit growth is the main trigger. A 5-day interval on light soil gave 21.3% cracking in one trial abstract."),
    ("Does mulching save water?", "NHB reports 64% water saving with sugarcane trash mulch under drip, and other trials show better water-use efficiency with organic mulch."),
]
PAS = ["pomegranate drip irrigation", "anar sinchai", "pomegranate water requirement", "pomegranate irrigation schedule", "drip layout for pomegranate", "saline water pomegranate", "pomegranate mulching", "anar ka paani"]
RELATED = [("/fruit-cracking/", "Fruit cracking", "Even watering and boron."), ("/pomegranate-bahar/", "Bahar guide", "Rest, stress and restart."), ("/pomegranate-spacing/", "Spacing and plants per acre", "Layout before drip design.")]
SOURCES = [
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, Ch. 9 Tables 1 to 3, pp. 45 to 46.",
    "NHB. Pomegranate package, Section 5.6.1, nhb.gov.in.",
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65, pp. 5, 14, 25.",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018).",
    "FAO (1985). Water quality for agriculture, Irrigation and Drainage Paper 29, Table 1.",
    "BIS (2019). IS 11624:2019, Guidelines for quality of irrigation water.",
    "Morwal et al. (2020). J. Krishi Vigyan 9(1):270 to 276 (Barmer saline-water survey).",
    "Meshram et al. (2016). Indian J. Agric. Sci. 86(2):192 to 196; Marathe et al. (2017) Indian J. Hortic. (scheduling).",
]
