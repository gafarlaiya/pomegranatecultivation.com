from article import table, callout, steps, checks, cards

PATH = "/pomegranate-spacing/"
KICKER = "Planting guide and calculator"
H1 = "Pomegranate Spacing and Plants per Acre: 4.5 x 3 m, High Density, Pit Size and Planting Time"
TITLE = "Pomegranate Spacing and Plants per Acre Calculator"
DESC = "Plants per acre and per hectare for 4.5 x 3 m, 4 x 3 m, 5 x 5 m and high-density pomegranate spacing, pit size, planting season and training, with a calculator."
IMG = ("pomegranate-fruit-on-tree-immunity-programme-1", "Large red pomegranate on a tree among green leaves", "Fruit on a well-spaced tree. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (1280, 830)
SCRIPTS = True
QUICK = ("For Bhagwa, ICAR-NRCP Solapur recommends 4.5 x 3.0 m, which is 740 plants per hectare or 299.8 per acre worked out exactly (the FAQ prints about 296 per acre). ICAR-CIAH Bikaner recommends 4.0 x 3.0 m for arid regions, 833 per hectare or 337 per acre. "
         "Dig 1 x 1 x 1 m pits in shallow or rocky soil, or 0.75 m trenches in deep soil, solarise for about six weeks, and plant after the heavy rains. Close spacing gives more fruit early but raises humidity, blight and pest pressure, so ICAR-NRCP and TNAU advise removing alternate plants at year 5 to 8. "
         "Use the calculator for any spacing, and remember that real counts are lower than the theoretical number.")

FORM = """<form id="sp-form" class="calc" autocomplete="off">
<div class="calc-grid">
<label>Published spacing<select id="sp-preset"></select></label>
<label>Row distance (m)<input id="sp-a" type="number" inputmode="decimal" min="1" max="12" step="0.1"></label>
<label>Plant distance (m)<input id="sp-b" type="number" inputmode="decimal" min="1" max="12" step="0.1"></label>
<label>My land (acres, optional)<input id="sp-land" type="number" inputmode="decimal" min="0" step="0.1"></label>
</div>
<noscript><p class="calc-msg">The calculator needs JavaScript. The table above lists common spacings.</p></noscript>
</form>
<div id="sp-out" class="calc-out" aria-live="polite"></div>"""

SECTIONS = [
("table", "Published spacings compared", """
<p>The table shows what each institution prints and what the geometry gives. One acre is 4,046.86 square metres and one hectare is 2.471 acres. Small differences come from rounding.</p>
""" + table(["Institution", "System", "Spacing (m)", "Plants per ha: calculated", "Plants per ha: printed", "Plants per acre: calculated", "Note"], [
    ["ICAR-NRCP", "Standard (Bhagwa)", "4.5 x 3.0", "740.7", "740", "299.8", "The NRCP FAQ prints about 296 per acre"],
    ["ICAR-NRCP", "Hedge-row high density, thin alternate plants at year 8", "4.5 x 2.0", "1,111", "1,110", "449.7", "About 449 per acre"],
    ["ICAR-NRCP", "Spreading types (Ganesh)", "5.0 x 4.0", "500", "500", "202.3", ""],
    ["ICAR-NRCP, MPKV, NHB", "Wide, traditional", "5.0 x 5.0", "400", "400", "161.9", ""],
    ["ICAR-CIAH", "Arid Bhagwa", "4.0 x 3.0", "833.3", "833", "337.2", ""],
    ["ICAR-CIAH", "Arid spreading", "5.0 x 2.5", "800", "800", "323.8", ""],
    ["NHB", "Farmer-adopted high density", "4.5 x 2.5", "888.9", "889", "359.7", ""],
    ["TNAU", "Initial high density, thin at year 5", "4 x 2 or 5 x 2", "1,250 or 1,000", "1,250 or 1,000", "505.9 or 404.7", "Thin to 4 x 4 m (625 per ha) or 5 x 4 m (500 per ha)"],
    ["SKRAU Barmer survey (2020)", "Arid Rajasthan farms", "4.0 x 3.5", "714.3", "714", "289.1", "Survey of farms, not a recommendation"],
]) + "<p>These are theoretical counts. Roads, drains, bunds, water points, gaps and dead plants all reduce the number you really have. Use your living plant count in the <a href='/pomegranate-fertilizer/'>fertilizer calculator</a>."),
("calc", "Plants per acre calculator", """
<p>Choose a published spacing or type your own row and plant distances.</p>
""" + FORM),
("pit", "Pit size, filling and planting time", """
""" + table(["Source", "Pit", "When to use"], [
    ["ICAR-NRCP and ICAR-CIAH", "1.0 x 1.0 x 1.0 m pits", "Shallow, rocky or hardpan soil under 1 m deep, to break murrum or caliche layers"],
    ["ICAR-NRCP and ICAR-CIAH", "0.75 x 0.75 m continuous trench", "Deep soil of 1 m or more"],
    ["NHB and TNAU", "60 x 60 x 60 cm pits", "General planting"],
]) + """
<p>Expose pits to summer sun for 4 to 8 weeks, or solarise for 6 weeks under 50 to 100 micron transparent polythene. Refill with topsoil and either 20 kg farmyard manure with 1 kg SSP (NHB) or 10 to 20 kg farmyard manure with 500 g to 1 kg SSP, 2 kg neem cake and Trichoderma and phosphobacteria (NRCP and CIAH). Plant just after the heavy rains, in August to October in peninsular India or February to March in sub-tropical north India. Stake the sapling at once, irrigate lightly, remove rootstock and basal suckers, and withhold any bahar stress for 18 to 24 months.</p>
<p>On heavy soil use raised beds (2 feet wide each side of the stem, 1 foot high). Never plant in a spot where water stands.</p>"""),
("hdp", "High-density planting: gains and limits", """
<p>Closer spacing such as 4.5 x 2.0 m or 4.5 x 2.5 m raises early yields in years 2 to 5 by 1.5 to 2.5 times, according to NHB. The cost is humidity and shade after the canopy closes, which raises bacterial blight, fruit borer and thrips pressure. ICAR-NRCP and TNAU therefore make removing alternate plants at year 5 to 8 part of the plan, to return to 4.5 x 4.0 or 4.0 x 4.0 m. If you will not thin, do not plant at high density. Thinning is money lost on the day you cut a bearing tree, so decide the thinning year before you plant.</p>"""),
("train", "Training and pruning for the spacing you chose", """
<p>ICAR-NRCP recommends 3 to 4 main stems from about 3 feet height, started 3 to 6 months after planting, instead of a single stem, because a single stem can die entirely from a stem borer or shot-hole borer attack. Keep the lowest 30 to 60 cm of trunk free of side shoots to ease weeding and airflow. Bearing trees need two prunings a year: the main one just after harvest to open a vase-shaped canopy, and a light tipping of 10 to 15 cm of vigorous shoots at bahar regulation. Remove suckers all year and avoid heavy pruning in the rains. Dip secateurs in 1 to 2% sodium hypochlorite or 70% alcohol between every tree and paste cuts larger than 2 cm with 10% Bordeaux or copper oxychloride paste. A single stem is used in some Tamil Nadu plots to ease mowing, but it is not recommended where borers or wilt are present.</p>"""),
("cost", "What the money looks like at 4.5 x 3 m", """
<p>The NHB model project at 4.5 x 3 m (740 plants per hectare) puts the establishment cost in years 1 and 2 at Rs 4,15,980 per hectare, about Rs 1,68,345 per acre, and shows cumulative investment recovered only in year 4 at 15 tonnes per hectare (6.07 tonnes per acre). This is a published model, not a forecast for your farm. Costs, prices and yields differ by place and year. Pomegranate needs heavy money up front and patience in years 1 to 3.</p>"""),
]

FAQ = [
    ("How many pomegranate plants per acre at 4.5 x 3 m?", "Geometrically 299.8 per acre (740.7 per hectare). ICAR-NRCP prints 740 per hectare and its FAQ gives about 296 per acre."),
    ("How many plants per acre at 4 x 3 m?", "About 337 per acre, or 833 per hectare. ICAR-CIAH recommends this for arid regions."),
    ("How many plants per acre at 5 x 5 m?", "About 162 per acre, or 400 per hectare."),
    ("What is the best spacing for pomegranate?", "ICAR-NRCP gives 4.5 x 3.0 m for Bhagwa and 5.0 x 4.0 m for spreading types. ICAR-CIAH gives 4.0 x 3.0 m for arid regions. High density needs thinning at year 5 to 8."),
    ("What pit size for pomegranate?", "1 x 1 x 1 m pits in shallow soil, 0.75 m trenches in deep soil (ICAR-NRCP, ICAR-CIAH), or 60 cm pits (NHB, TNAU)."),
    ("When to plant pomegranate?", "Just after the heavy rains: August to October in peninsular India and February to March in sub-tropical north India."),
    ("Should I train pomegranate on one stem or several?", "ICAR-NRCP recommends 3 to 4 stems, so a borer attack does not kill the whole tree."),
    ("How many plants per hectare?", "740 for 4.5 x 3 m, 833 for 4 x 3 m, 1,110 for 4.5 x 2 m and 400 for 5 x 5 m, as printed by the institutions."),
]
PAS = ["pomegranate plants per acre", "anar spacing", "pomegranate planting distance", "pomegranate pit size", "pomegranate high density planting", "anar ke paudhe ek acre", "4.5 x 3 pomegranate", "pomegranate planting time"]
RELATED = [("/pomegranate-varieties/", "Varieties", "Choose plants before you plan rows."), ("/pomegranate-irrigation/", "Irrigation guide", "Drip layout by age."), ("/pomegranate-fertilizer/", "Fertilizer calculator", "Per acre from your plant count.")]
SOURCES = [
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, Ch. 2 p. 5 and Ch. 6 pp. 26 to 29.",
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65, p. 7.",
    "NHB. Pomegranate package, Sections 5.4.2 to 5.4.4 and 5.7.",
    "TNAU Agritech Portal. Horticulture, Lecture 17, p. 4.",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018).",
    "Morwal et al. (2020). J. Krishi Vigyan 9(1):270 to 276 (Barmer survey).",
    "NHB Model Detailed Project Report, Pomegranate, pp. 37 to 39.",
]
