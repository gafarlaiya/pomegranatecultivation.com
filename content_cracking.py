from article import table, callout, steps, checks, cards
import sources as S

PATH = "/fruit-cracking/"
KICKER = "Fruit quality guide"
H1 = "Pomegranate Fruit Cracking: Causes, Prevention and What Does Not Work"
TITLE = "Pomegranate Fruit Cracking: Causes and Prevention"
DESC = "Why pomegranate fruit splits, how even drip irrigation, boron, calcium, mulch and bagging reduce cracking, and why late anti-cracking tonics do not work."
IMG = ("pomegranate-single-fruit-on-tree", "Intact red pomegranate on a tree", "An intact fruit on the tree. Cracking is mostly a water and weather problem, so prevention starts before fruit sets.")
IMG_WH = (675, 900)
QUICK = ("Fruit cracking costs 25 to 60% of the crop in arid and semi-arid orchards. The main trigger is irregular soil moisture: soil dries, the rind hardens, then rain or heavy irrigation swells the arils and splits it. "
         "Hot dry days with cool humid nights, low boron and calcium, sunburn and thrips scars, and soft-rind varieties add to it. "
         "ICAR-CIAH and ICAR-NRCP point to even drip scheduling and mulch first, then calcium and boron nutrition, and fruit bags and windbreaks. "
         "Once the rind has hardened and micro-cracks have started, no spray reverses it, and unregistered growth regulators have no pomegranate label.")

SECTIONS = [
("why", "Why fruit cracks", """
""" + cards([
    ("Main cause", "Moisture swings", "When soil dries during fruit growth the rind loses elasticity. Sudden rain or a heavy irrigation makes the arils swell quickly and the rigid rind splits."),
    ("Weather", "Hot days, cool humid nights", "Days above 38 to 40 degrees with humidity below 30%, followed by cool humid nights, cause micro-fissures. It is worst in Mrig bahar in Rajasthan and Gujarat (November to January) and in Hasta bahar in Maharashtra (February to April)."),
    ("Nutrition", "Low boron or calcium", "Boron helps cell-wall pectin and sugar movement. Calcium strengthens the middle lamella of the rind. A shortage makes the rind brittle."),
    ("Injury", "Sunburn, thrips scars, blight spots", "Sunburnt, thrips-scarred or telya-spotted rind patches are weak points where splitting starts."),
    ("Variety", "Soft or thin rind types", "Jalore Seedless, Ganesh and Dholka crack more readily under irregular moisture. Bhagwa and Phule Bhagwa Super show moderate tolerance under uniform drip."),
]) + """
<p>Cracking from blight looks different. Telya fruit has raised dark oily spots with L- or Y-shaped cracks, while moisture cracks are plain splits in a clean rind. See the <a href="/bacterial-blight/">bacterial blight guide</a> if you see spots.</p>"""),
("prevent", "What works, with the evidence", """
""" + table(["Practice", "Evidence status", "Basis"], [
    ["Uniform drip scheduling that matches water use by plant age and bahar (about 2 to 70 litres per tree per day) and avoids dry-then-wet shocks", "Official recommendation; the main control", "ICAR-NRCP and MANAGE (2022); ICAR-CIAH (2018)"],
    ["Organic mulch (crop residue or straw) in the basin to buffer soil moisture and root temperature", "Official recommendation", "ICAR-CIAH (2018)"],
    ["Calcium and boron nutrition, only where a soil or leaf test shows need (see the fertilizer guide table)", "Institutional nutrient statements. We have not shown that they were written as cracking treatments", "ICAR-NRCP advisory (Dec 2023 to Jan 2024), PDF pp. 3 to 4"],
    ["Fruit bagging with butter-paper or polypropylene non-woven bags, and windbreaks", "Official recommendation; buffers surface temperature and humidity swings", "ICAR-NRCP FAQ (2018); ICAR-CIAH (2018)"],
    ["A single late spray of an unregistered growth regulator or a proprietary anti-cracking tonic after cracking has started", "Not verified, unproven. GA3 and NAA have no pomegranate label", "CIB&RC PGR list as read for the research file"],
]) + """
<p><b>Boron.</b> The ICAR-NRCP advisory for Dec 2023 to Jan 2024 records boric acid at 2.5 g per litre in its flowering and fruit-setting section and again in its fruit-enlargement section, together with zinc and manganese sulphates (PDF pp. 3 to 4). The advisory passages do not give a spray count, interval or "before bud" timing, so none is given here, and we have not shown that they were written as a cracking treatment. This is one institutional source statement, not a prescription or a validated field recommendation for every product and condition. Boron has a narrow margin between enough and toxic, so test first and check the product label with your KVK.</p>
<p><b>Soil gypsum and magnesium sulphate.</b> The same advisory lists soil gypsum at 1.14 kg per tree with magnesium sulphate at 300 g per tree in its nutrient section (PDF p. 3). It is a nutrient recommendation; our files do not show it was written as a cracking treatment. Your need depends on your soil test and water, so treat the figures as the institution's reference, not your dose.</p>"""),
("irrigation", "Irrigation after fruit set", """
<p>Water behaviour is the single most useful thing to fix. In an abstract cited by the research file, a 5-day irrigation interval on light soil gave 21.3% cracked fruit. Match drip to the daily table in the <a href="/pomegranate-irrigation/">irrigation guide</a>, check soil moisture by hand at 15 to 20 cm, and avoid long gaps. If rain is forecast after a dry spell, do not irrigate heavily just before it. On light soil, shorter and more frequent irrigations are safer than long gaps followed by a flood.</p>""" + callout("tip", "Keep records", "Note the date each time cracking appears, together with the last irrigation and the last rain. In two seasons you will see your own pattern, which is more useful than a general rule.")),
("sun", "Sunburn, hail, wind and cold: protecting the rind", """
""" + table(["Stress", "What happens", "Protection in the sources"], [
    ["Sunburn", "Leathery brown-black patches on the sun-facing cheek, then secondary rot. Ambe fruit in April to May and Hasta fruit in March to April are exposed.", "Bag fruit after thinning (60 to 75 days after set); kaolin spray at 5% (50 g per litre) at the start of summer heat, then 2.5%; 30 to 50% shade net in extreme heat belts"],
    ["Hail", "Bruises bark and fruit and triggers telya. Peak in March in the Deccan, Himachal and Rajasthan.", "Anti-hail nets in hail belts; a protective copper spray and Bordeaux paste on bark wounds afterwards"],
    ["Hot dry wind", "Raises transpiration, scars fruit on thorns, dries flowers", "Two to three rows of tall windbreaks such as casuarina, grevillea, subabul or sesbania; 3 to 4 stems on each tree"],
    ["Cold and frost", "Below 2 degrees Celsius freezes tender shoots and can crack rinds in north India", "Light evening drip before a frost night; smoke; avoid tender flush in December to January in frost districts"],
]) ),
("steps", "A prevention calendar", """
""" + steps([
    ("Before flowering", "Confirm any boron or calcium shortage with a soil or leaf test and a trained adviser before correcting it. Set up drip and mulch."),
    ("Fruit set to 60 days", "Keep irrigation even. Thin to the crop load for the tree's age. Control thrips, which scar the rind."),
    ("60 to 120 days", "Bag fruit, act on your test and adviser advice for calcium or boron, and watch weather forecasts."),
    ("Last 30 days", "Do not let soil dry out and then flood. Keep drains open. Pick on time and collect cracked fruit, which attracts fruit flies and rots."),
]) + "<p>Cracked fruit that is picked early can still be sold at a lower grade, but it is a door for post-harvest rots, so handle it separately from clean fruit.</p>"),
("loss", "How serious is it?", """
<p>The research file puts cracking losses at 25 to 60% in arid belts, which is why this page treats it as a water and weather problem before anything else. A tonic costs money every season and does not repair a hardened rind. A drip controller, mulch and a few days' attention to rain forecasts usually cost less and work earlier. Where a tonic is sold on a promise of anti-cracking, ask for an independent controlled trial on pomegranate in India and a pomegranate label before paying.</p>"""),
]

FAQ = [
    ("Why do pomegranate fruits crack?", "Mostly because soil moisture swings: a dry spell hardens the rind and sudden rain or heavy irrigation swells the arils. Heat, low boron and calcium, sunburn and soft-rind varieties add to it."),
    ("How do I stop pomegranate fruit cracking?", "Keep drip irrigation even, mulch the basin, correct calcium and boron, bag fruit and use windbreaks. ICAR-CIAH and ICAR-NRCP list these."),
    ("Which spray prevents cracking?", "Even irrigation and mulch are the main controls. Boron and calcium matter only where a test shows a shortage. A late spray of an unregistered growth regulator or tonic after cracking starts is not verified and does not reverse it."),
    ("Does boron reduce cracking?", "The ICAR-NRCP Dec 2023 to Jan 2024 advisory records boric acid at 2.5 g per litre at its flowering and fruit-setting and fruit-enlargement stages. We have not shown that it was written as a cracking treatment, and no spray count or interval is supported, so we give none. Boron has a narrow safe margin, so test first."),
    ("Which varieties crack the most?", "Soft or thin-rind types like Ganesh, Dholka and Jalore Seedless under irregular moisture. Jalore Seedless showed the least cracking in the arid zone in an ICAR-CIAH report."),
    ("Is cracking worse in some bahars?", "Yes. Hot dry days with cool humid nights are risky in Mrig bahar (November to January) in Rajasthan and Gujarat and in Hasta bahar (February to April) in Maharashtra."),
    ("How much crop is lost to cracking?", "25 to 60% in arid and semi-arid belts, according to ICAR-CIAH."),
    ("Does fruit bagging help?", "ICAR-NRCP and ICAR-CIAH list bagging and windbreaks to buffer temperature and humidity swings, and bagging also reduces sunburn and thrips."),
]
PAS = ["pomegranate fruit cracking", "anar fal fatna", "pomegranate cracking remedy", "pomegranate boron spray", "pomegranate fruit splitting", "calcium for pomegranate", "pomegranate sunburn", "anar fal tadakna"]
RELATED = [("/pomegranate-irrigation/", "Irrigation guide", "The main control."), ("/pomegranate-fertilizer/", "Fertilizer guide", "Micronutrient reference table."), ("/pomegranate-varieties/", "Varieties", "Rind and cracking tendency.")]
SOURCES = [
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65, pp. 12 and 25.",
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, pp. 26 to 28, 36 to 37.",
    dict(S.ADVISORY, locator="PDF pp. 3 to 4 (boric acid, sections II.B.I and II.B.II); PDF p. 3 (gypsum, magnesium sulphate)"),
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018).",
    "Marathe et al. (2018). Irrigation frequency in light soils (abstract); Kumar et al. (2019) Fruits 74(4).",
    "NRAA and PMFBY (2022). Compendium, pp. 26 to 30 (hail and frost).",
    "CIB&RC. Major Uses of Pesticides: PGRs, as read for the research file. Check the live list.",
]
