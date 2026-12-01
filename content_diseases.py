from article import table, callout, steps, checks, cards, ev, chem_note
import sources as S

PATH = "/pomegranate-diseases/"
UPDATED = "1 December 2026"
KICKER = "Disease and pest clinic"
H1 = "Pomegranate Diseases and Pests: Identify the Problem Before You Spray"
TITLE = "Pomegranate Diseases and Pests: Symptoms and Management"
DESC = "A triage page for pomegranate problems: symptom table with look-alikes, the main diseases and pests, integrated management, and what to check before any chemical."
IMG = ("pomegranate-fruit-cluster-orchard-farm-photo", "Healthy pomegranate fruit cluster hanging in an orchard", "Healthy fruit in an orchard (Gujarat Bio Organics farm visit). Not a symptom reference.")
IMG_WH = (774, 1032)
QUICK = ("Identify the problem before you treat it. Four disease groups are described by ICAR-NRCP as causing the main losses: bacterial blight (telya), the wilt complex (mar rog), fungal fruit rots and leaf spots, and root-knot nematodes. "
         "Pests such as fruit borer, thrips, mealybugs and fruit-piercing moths add to them. Many problems look alike, and several are not diseases at all (splitting from moisture swings, sunburn, nutrient shortage, salty water). "
         "The sources favour prevention first: the right bahar, a proper rest, clean tools, certified plants, drainage and sanitation. "
         "This page gives no spray doses. Any pesticide must carry a current pomegranate label from the CIB&RC; older spray charts contain banned molecules, so do not copy them.")

SECTIONS = [
("triage", "Identify before treating", """
<p>A wrong diagnosis wastes money and can harm export eligibility, because every spray leaves a residue record. Before you treat anything:</p>
""" + steps([
    ("Look at the whole tree", "Note which part is affected: leaves, twigs, fruit, collar or roots. Note when it started and what the weather did before it."),
    ("Photograph it", "Take clear pictures of the symptom on leaf, twig, fruit and cut wood, with a coin or ruler for scale."),
    ("Cut and look inside", "Cut an affected fruit or twig and look inside. A split root or stem often tells more than the canopy."),
    ("Ask a person who can confirm", "Show the photographs and a sample to your KVK, a State Agriculture University or ICAR-NRCP Solapur. Look-alikes are common."),
    ("Check the label before any spray", "If treatment is advised, confirm the product is registered for pomegranate and the pest, and count back the pre-harvest interval."),
]) ),
("map", "Symptom table: what you see, what it may be, what else it may be", """
""" + table(["What you see", "Most likely cause in the sources", "Look-alikes", "Go to"], [
    ["Oily leaf spots, dark twig cankers, raised fruit spots with L or Y cracks", "Bacterial blight (telya)", "Alternaria, Cercospora, anthracnose spots; hail injury", "<a href='/bacterial-blight/'>Blight guide</a>"],
    ["Branch or whole tree yellows and dries; starburst in the wood", "Ceratocystis wilt or another wilt-complex fungus", "Waterlogging, collar rot, borer, nematodes, salty water", "<a href='/pomegranate-wilt/'>Wilt guide</a>"],
    ["Fruit splits open, clean rind, no spots", "Physiological cracking (moisture and weather)", "Telya cracks, which follow spots", "<a href='/fruit-cracking/'>Cracking guide</a>"],
    ["Sunken dark spots, pink spore masses, rot within days", "Anthracnose (Colletotrichum)", "Alternaria, Phytophthora rot", "Below"],
    ["Yellow leaves, tip burn, no wood discolouration", "Iron, zinc or magnesium shortage or salty water", "Early wilt, waterlogging", "<a href='/pomegranate-fertilizer/'>Fertilizer</a> and <a href='/pomegranate-irrigation/'>irrigation</a> guides"],
    ["Galls on feeder roots, stunting", "Root-knot nematode", "Nutrient shortage", "Below"],
    ["Small hole in fruit, droppings, rot", "Fruit borer (anar butterfly) or fruit-piercing moth", "Fruit fly in cracked fruit", "Below"],
    ["Silvery-brown scars on rind, curled leaves", "Thrips (kokda)", "Mites, sunburn", "Below"],
]) ),
("fungal", "Fungal fruit rots and leaf spots", """
""" + cards([
    ("Fungus", "Anthracnose (Colletotrichum gloeosporioides)", "Sunken dark spots on leaves and fruit, with pinkish spore masses in humid weather. A Gujarat trial reported up to 47.74% yield loss in untreated plots (one trial, one site)."),
    ("Fungus", "Alternaria spot and heart rot", "Small brown spots with rings on leaves and fruit; arils can show black heart rot inside."),
    ("Fungus", "Cercospora spot", "Dark reddish-brown spots on leaves and rind without the oily margin of blight."),
    ("Fungus", "Scab (Sphaceloma or Elsinoe)", "Corky raised scabs on the rind that lower the market grade."),
    ("Fungus", "Phytophthora fruit rot", "Water-soaked soft rot on lower-canopy fruit in the monsoon."),
    ("Post-harvest", "Aspergillus, Penicillium, Phomopsis, Rhizopus", "Enter through micro-cracks, borer holes or the calyx; clean harvest and cold storage reduce them."),
]) + """
<p>ICAR-NRCP's cultural measures are sanitation, an open canopy, avoiding leaf wetness late in the day, collecting cracked and rotted fruit, and bagging (""" + ev("official") + """).</p>
""" + chem_note("A Gujarat trial found a tebuconazole with trifloxystrobin combination reduced leaf and fruit disease and raised yield from 8.23 to 15.75 kg per plant in one site and period. Neither it nor the second-best combination was registered on pomegranate in the CIB&RC list we read. A trial result is not permission to spray.") + """
<p>The CIB&RC fungicide list we read (30 September 2026) did include some single and mixed products registered for pomegranate fruit spots, with a wide range of pre-harvest intervals. We do not copy names, doses or intervals here. Take them from the current list and the pack label.</p>"""),
("nematode", "Root-knot nematodes", """
<p>Meloidogyne incognita causes stunting, yellowing, small fruit and galls on feeder roots, and its wounds let wilt fungi in (""" + ev("official") + """). Reject any sapling that shows root galls. ICAR-NRCP lists neem cake with Purpureocillium lilacinum, Trichoderma and Aspergillus niger AN27 as biological options.</p>
""" + chem_note("In the CIB&RC list we read, one granular nematicide (fluensulfone 2% GR) had a pomegranate entry with a long pre-harvest interval. Fluopyram, which appears in an ICAR-NRCP advisory, was listed there only for other crops. No dose is given here; read the live list and the label before using anything.")),
("pests", "The main pests at a glance", """
<p>Non-chemical measures below are those listed in the official sources we hold (DPPQ&S AESA 2014, ICAR-NRCP IDIPM 2023 and advisories). They are institutional recommendations, not controlled-trial results for every farm.</p>
""" + table(["Pest", "Damage", "Non-chemical measures in the sources"], [
    ["Fruit borer, anar butterfly (Deudorix isocrates)", "Larva bores into fruit and plugs the hole; fruit rots and drops. Flowering to maturity.", "Collect and destroy infested fruit; bag fruit after thinning; Trichogramma chilonis; neem or Bt as listed"],
    ["Thrips (kokda)", "Curled leaves, silvery-brown corky scars on rind", "Blue or yellow sticky traps; conserve predators; neem as listed"],
    ["Aphids", "Honeydew and sooty mould on tender shoots", "Conserve ladybirds and syrphid flies; lacewing grubs; border plants"],
    ["Ash whitefly", "Sooty mould on leaves", "Yellow sticky traps; avoid pyrethroids that flare whitefly"],
    ["Mealybugs and scales", "Cottony clusters at calyx; fruit drop; encrusted twigs", "Prune infested twigs; trunk band against ants; Cryptolaemus ladybird"],
    ["Fruit-piercing moths", "Pin-holes, fermentation and rot, August to October in Mrig bahar", "Remove the host weed Tinospora cordifolia; bag fruit; night lights or smoke per the ICAR-NRCP advisory"],
    ["Stem borer and shot-hole borer", "Sawdust at the trunk; pin-holes with white frass", "Probe tunnels; clear webs; keep several stems; burn heavily bored trees"],
    ["Mites", "Bronzing of leaf underside and rind", "Avoid dust and pyrethroids; conserve predatory mites"],
    ["Termites", "Mud galleries on trunk in sandy arid soils", "Well-rotted FYM only; regular irrigation; scrape galleries"],
    ["Birds and bats", "Peck ripening fruit, which then rots", "Bird nets, bagging, reflective ribbon"],
]) + """
<h3>Fruit bagging: what is claimed and what is not shown</h3>
<p>ICAR-NRCP lists bagging with butter-paper or non-woven polypropylene bags after fruit set and thinning against sunburn, thrips, fruit borer and fruit-piercing moth (""" + ev("official") + """). We hold no controlled trial result on bagging for this page, so benefits are an institutional recommendation. Bag material, timing, cost and labour vary, and bagging does not replace field hygiene. Check timing and bag type with your KVK.</p>"""),
("chem", "Before you use any chemical", """
""" + callout("warn", "Registered label first", "In India a pesticide must be registered for the crop and the pest. Our research file counted only seven insecticides with a pomegranate entry in the CIB&RC list of 30 September 2026 and very few acaricides or nematicides. We could not re-check the live lists. Read the current CIB&RC list and the pack label. If the product is not listed for pomegranate, do not use it.") + checks([
    "Older manuals list banned molecules. According to the CIB&RC banned list as read for our research file (31 July 2026), these include carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph, and dimethoate is restricted on fruit eaten raw. Check the live list.",
    "Do not spray broad-spectrum insecticides at peak bloom; pollinators matter for fruit set (DPPQ&S, 2014).",
    "Count back the pre-harvest interval on the label from the planned picking date.",
    "Keep a spray diary with date, product, dose and plot. Exporters and APEDA ask for it.",
    "For export, check the importing country's limits before choosing any spray. A German state laboratory's monitoring report for 2022 to 2024 listed several insecticide and fungicide residues among exceedances in pomegranates; it is a monitoring survey, not an Indian rule, and we did not re-check its figures.",
]) ),
("ipm", "A yearly prevention routine, from the sources", """
""" + steps([
    ("After harvest", "Prune, burn debris, paste cuts as advised by ICAR-NRCP, and disinfect tools between trees."),
    ("Rest and stress", "Follow the rest and stress practice that suits your bahar and soil; the <a href='/pomegranate-bahar/'>bahar guide</a> compares the sources."),
    ("Flower to fruit set", "Avoid sprays at peak bloom. Watch for thrips and borers. Keep irrigation steady after set."),
    ("Fruit growth", "Thin to the right load, bag fruit if you choose to, collect and destroy cracked or rotted fruit, and keep drains open."),
    ("Harvest", "Pick clean, grade out damaged fruit and handle gently, because cracks and holes are doors for storage rots."),
]) ),
]

FAQ = [
    ("What are the main diseases of pomegranate in India?", "ICAR-NRCP and trial papers describe bacterial blight (telya), the wilt complex (mar rog), fungal fruit rots and leaf spots, and root-knot nematodes."),
    ("What is the difference between blight and wilt?", "Blight is a bacterial disease of leaves, twigs and fruit with oily spots and cankers. Wilt is a soil-borne complex that kills branches or whole trees. They can look alike at a distance, so confirm the cause."),
    ("Why are my pomegranate fruits rotting?", "Possible causes are anthracnose, Alternaria, Phytophthora in the monsoon, and entry through cracks and borer holes. Cut a fruit open and show it to your KVK before spraying."),
    ("Which pesticides are banned for pomegranate in India?", "The CIB&RC banned list as read for our research file includes carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph. Check the current list."),
    ("How do I protect fruit from the fruit borer?", "The sources list collecting and destroying infested fruit, bagging after thinning, and biological options. Any chemical must have a current pomegranate label."),
    ("Does fruit bagging work?", "ICAR-NRCP lists it against sunburn, thrips, fruit borer and piercing moth. We hold no controlled trial for it, so treat it as an institutional recommendation."),
    ("What is kokda in pomegranate?", "Kokda is the farmer name for thrips damage and related leaf curl, with silvery-brown scarring on the rind."),
    ("Which sprays are safe for export fruit?", "Only products with a pomegranate label and a pre-harvest interval that you respect, checked against the importing country's limits. Talk to your exporter and APEDA."),
]
PAS = ["pomegranate diseases list", "anar rog", "pomegranate fruit rot", "pomegranate pest control", "anthracnose pomegranate", "pomegranate fruit borer", "pomegranate thrips", "anar fal sadna"]
RELATED = [("/bacterial-blight/", "Bacterial blight", "Telya in detail."), ("/pomegranate-wilt/", "Wilt (mar rog)", "The soil-borne complex."), ("/fruit-cracking/", "Fruit cracking", "Splits that are not blight.")]
SOURCES = [
    S.IDIPM,
    S.DPPQS,
    S.PIERCING,
    S.WILT,
    S.GOLAKIYA,
    S.CIBRC_FUNG,
    S.CIBRC_INSECT,
    S.CIBRC_BAN,
    S.CVUA,
    {"label": "APEDA (2017). Procedure for Export of Pomegranates", "type": "official", "note": "internal inconsistencies noted in our research file; confirm with APEDA"},
]
