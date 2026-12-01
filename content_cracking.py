from article import table, callout, steps, checks, cards, ev, chem_note
import sources as S

PATH = "/fruit-cracking/"
UPDATED = "1 December 2026"
KICKER = "Fruit quality guide"
H1 = "Pomegranate Fruit Cracking: Causes, Prevention and What Is Not Proven"
TITLE = "Pomegranate Fruit Cracking: Causes and Prevention"
DESC = "Why pomegranate fruit splits, how physiological cracking differs from blight, which causes have evidence, and what to manage first."
QUICK = ("ICAR-CIAH reports fruit cracking costing 25 to 60% of the crop in arid and semi-arid orchards. The main trigger described is irregular soil moisture: the soil dries, the rind hardens, then rain or heavy irrigation swells the arils and splits it. "
         "Temperature and humidity swings, boron and calcium shortage, sunburn or thrips scars and variety are also listed, with different strengths of evidence. "
         "Cracking without spots is physiological; splits that follow oily spots are bacterial blight, which is a different problem. "
         "Manage water first, then check nutrients by test, then protect the fruit. Once a rind has hardened and cracked, no spray reverses it, and unregistered growth regulators have no pomegranate label.")

SECTIONS = [
("which", "First: is it physiological cracking or blight?", """
""" + table(["Feature", "Physiological cracking", "Bacterial blight (telya) cracks"], [
    ["Rind before splitting", "Clean", "Raised dark oily spots first"],
    ["Shape of split", "Plain splits, often at the stem end or along the fruit", "L- or Y-shaped cracks through spotted areas"],
    ["Elsewhere on the tree", "Usually nothing", "Oily spots on leaves and cankers on twigs"],
    ["Link to weather", "Dry spell followed by rain or heavy irrigation; hot days and cool humid nights", "Warm humid weather with rain"],
    ["Where to read next", "This page", "<a href='/bacterial-blight/'>Bacterial blight guide</a>"],
]) + "<p>Hail and sunburn can open rind and mimic either. If you are unsure, photograph the fruit and ask your KVK.</p>"),
("why", "Causes and how strong the evidence is", """
""" + table(["Cause", "What the sources say", "Evidence we hold", "Limits"], [
    ["Irregular soil moisture", "Dry soil hardens the rind; sudden rain or heavy irrigation swells the arils and splits it (ICAR-CIAH 2018).", ev("official") + " One trial abstract recorded 21.3% cracked fruit with a 5-day interval on light soil (Marathe et al., abstract only).", "The trial figure is one result in one soil, not a rule."],
    ["Temperature and humidity swings", "Hot dry days above about 38 to 40 degrees with low humidity, then cool humid nights, are said to cause micro-fissures.", ev("official"), "No trial in our files tests this."],
    ["Low boron or calcium", "Boron and calcium are described as helping rind strength.", ev("official") + " A Pavhane et al. (2022) trial abstract is cited for calcium and boron.", "Abstract only; effect size not established; narrow margin for boron."],
    ["Sunburn, thrips scars, blight spots", "Injured rind patches are weak points where splitting starts.", ev("official"), "Plausible and consistent, but not quantified here."],
    ["Variety and rind", "Soft or thin rind types are said to crack more readily.", ev("official"), "Our sources conflict on Jalore Seedless (see below)."],
]) + callout("warn", "A conflict we have not resolved", "ICAR-CIAH (as recorded in our research) lists Jalore Seedless among the cultivars that crack more readily under irregular moisture in one place, and as showing the least cracking in the arid zone in another. We cannot tell which statement is right from the files we hold. Do not choose or avoid a variety on cracking evidence alone.")),
("order", "What to manage first", """
""" + steps([
    ("1. Water and soil moisture", "Even moisture during fruit growth is the first control in the sources. Check soil moisture in the root zone, use mulch, and keep drains open. See the <a href='/pomegranate-irrigation/'>irrigation guide</a> for how to set your own run time."),
    ("2. Test before adding boron or calcium", "Take leaf and soil tests and look at your irrigation water. Add boron or calcium only where a test or clear symptoms point to a shortage."),
    ("3. Protect the fruit", "ICAR-NRCP and ICAR-CIAH list bagging, windbreaks and shade net to buffer heat and wind. See the table below."),
    ("4. Nutrient sprays as a supporting measure", "Foliar calcium or boron is a supporting step, not a rescue. They cannot repair a rind that has already hardened and cracked."),
]) + """
<p><b>Soil gypsum and magnesium sulphate.</b> The ICAR-NRCP bimonthly advisory (Dec 2023 to Jan 2024) lists soil gypsum at 1.14 kg per tree with magnesium sulphate at 300 g per tree in its nutrient section (PDF p. 3). The advisory passage is a nutrient recommendation; our files do not show that it was written as a cracking treatment (""" + ev("official") + """). Calcium and magnesium need depends on your soil test and water, so treat the figures as the institution's reference, not your dose.</p>
<p><b>Boron.</b> One source in our research files records boric acid at 0.2%. The ICAR-NRCP advisory for Dec 2023 to Jan 2024 records 2.5 g per litre in its flowering and fruit-setting section and again in its fruit-enlargement section, together with zinc and manganese sulphates (PDF pp. 3 to 4). We have not established how the two figures relate: they may describe the same recommendation, different contexts or different protocols. The advisory passages do not give a spray count, interval or "before bud" timing, so none is given here. The 2.5 g per litre figure is an institutional source reference, not a prescription or a validated field recommendation for every product and condition. Boron has a narrow margin between enough and toxic, so test first and check the product label with your KVK.</p>"""),
("sun", "Sunburn, hail, wind and cold: protecting the rind", """
""" + table(["Stress", "What the sources say happens", "Protection listed in the sources"], [
    ["Sunburn", "Leathery brown-black patches on the sun-facing side, then secondary rot. Ambe fruit in April to May and Hasta fruit in March to April are exposed.", "Bagging after thinning; 30 to 50% shade net in extreme heat; kaolin particle-film sprays are listed in the ICAR-NRCP FAQ, but we do not give a strength or schedule because we have not verified them or their registration status."],
    ["Hail", "Bruises bark and fruit, and ICAR-NRCP links hail to telya outbreaks.", "Anti-hail nets in hail belts; a protective copper spray and Bordeaux paste on bark wounds per the ICAR-NRCP advisory. Use any spray according to the current label."],
    ["Hot dry wind", "Raises water loss, scars fruit on thorns and dries flowers.", "Two to three rows of tall windbreaks; keep several stems per tree (ICAR-CIAH)."],
    ["Cold and frost", "Temperatures below about 2 degrees Celsius damage tender shoots and can crack rinds in north India.", "Light evening irrigation before a frost night; smoke; avoid tender flush in frost districts (NRAA, ICAR-CIAH)."],
]) ),
("log", "Observation log: find your own pattern", """
<p>A simple record turns a general rule into one that fits your orchard. For each cracking event, note:</p>
""" + checks([
    "Date, variety, bahar and fruit age.",
    "Last irrigation, its length, and the last rain before the first split.",
    "Soil moisture at 15 to 20 cm if you checked it.",
    "Where on the fruit and the tree the splits are (sun side, top, inner canopy), and whether fruit were bagged.",
    "Whether the rind was clean before it split, or spotted, scarred or sunburnt.",
    "Maximum and minimum temperature and humidity in the week before.",
    "Share of fruit affected in a counted sample, for example 50 fruits from several trees.",
]) + "<p>Two seasons of this will show whether water, weather or rind injury is your main driver.</p>"),
("loss", "How serious is it?", """
<p>ICAR-CIAH reports 25 to 60% loss in arid and semi-arid belts (""" + ev("official") + """). Your own loss may be far lower or higher, which is why the observation log matters. A tonic costs money every season and does not repair a hardened rind. Where a product is sold on an anti-cracking promise, ask for an independent trial on pomegranate in India and a pomegranate label before paying.</p>
""" + chem_note("Growth regulators such as GA3 or NAA have no pomegranate label in the CIB&RC plant-growth-regulator list we read (30 September 2026). Do not use them to prevent cracking.")),
]

FAQ = [
    ("Why do pomegranate fruits crack?", "ICAR-CIAH describes moisture swings as the main trigger: a dry spell hardens the rind and sudden rain or heavy irrigation swells the arils. Heat, low boron or calcium, sunburn and variety are also listed."),
    ("How do I tell cracking from bacterial blight?", "Physiological cracks split a clean rind. Blight cracks are L- or Y-shaped and follow raised, oily dark spots, with spots also on leaves and twigs."),
    ("How do I stop pomegranate fruit cracking?", "The sources list even irrigation, mulch, drainage, nutrient correction by test, bagging and windbreaks. Start with water."),
    ("Which spray prevents cracking?", "No spray reverses a hardened rind. Boron and calcium are supporting measures if a shortage is shown, and unregistered growth regulators should not be used."),
    ("Does boron reduce cracking?", "One source records 0.2% boric acid; the ICAR-NRCP Dec 2023 to Jan 2024 advisory records 2.5 g per litre at its flowering and fruit-setting and fruit-enlargement stages. How the two relate is not established, and no spray count or interval is supported, so we give none. Boron has a narrow safe margin, so test first."),
    ("Which varieties crack the most?", "Our sources conflict. Soft or thin rind types are said to crack more, but Jalore Seedless is listed both ways. Do not choose on this alone."),
    ("Is cracking worse in some bahars?", "ICAR-CIAH links risk to hot dry days with cool humid nights, which can fall in different bahars by region."),
    ("How much crop is lost to cracking?", "25 to 60% in arid and semi-arid belts, according to ICAR-CIAH. Your orchard may differ."),
    ("Does fruit bagging help?", "ICAR-NRCP and ICAR-CIAH list bagging and windbreaks to buffer temperature and humidity swings. We hold no controlled trial for bagging."),
]
PAS = ["pomegranate fruit cracking", "anar fal fatna", "pomegranate cracking remedy", "pomegranate boron spray", "pomegranate fruit splitting", "calcium for pomegranate", "pomegranate sunburn", "anar fal tadakna"]
RELATED = [("/pomegranate-irrigation/", "Irrigation guide", "The main control."), ("/bacterial-blight/", "Bacterial blight", "When cracks follow spots."), ("/pomegranate-varieties/", "Varieties", "Rind and cracking tendency.")]
SOURCES = [
    S.with_locator(S.CIAH, "pp. 12 and 25"),
    S.with_locator(S.MANAGE, "pp. 26 to 28, 36 to 37 (as recorded in our research file)"),
    S.ADVISORY,
    S.FAQ,
    S.PAVHANE,
    S.MARATHE,
    S.NRAA,
    S.PPQS_PGR,
]
