from article import table, callout, steps, checks, cards

PATH = "/pomegranate-diseases/"
KICKER = "Disease and pest clinic"
H1 = "Pomegranate Diseases and Pests: Identify the Problem Before You Spray"
TITLE = "Pomegranate Diseases and Pests: Symptoms and Management"
DESC = "Bacterial blight, wilt, fungal fruit rots, nematodes and the main pomegranate pests: symptoms, look-alikes, cultural control and what to check before any chemical."
IMG = ("pomegranate-fruit-cluster-orchard-farm-photo", "Pomegranate fruit cluster hanging in an orchard", "Fruit in an orchard. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (774, 1032)
QUICK = ("Four disease groups cause most losses in Indian pomegranate: bacterial blight (telya), the wilt complex (mar rog), fungal fruit rots and leaf spots, and root-knot nematodes. "
         "Most can be limited with the same habits: the right bahar, a proper rest, clean tools, certified plants, good drainage and bagging fruit. "
         "Chemicals are the last step and must carry a pomegranate label. The research behind this site found many older sprays banned, unregistered or linked to export rejections, so never copy an old spray chart. Use this page to identify the problem, then go to the full guide.")

SECTIONS = [
("map", "Find your problem", """
""" + table(["What you see", "Most likely cause", "Go to"], [
    ["Oily leaf spots, black twig cankers, L- or Y-shaped fruit cracks", "Bacterial blight (telya)", "<a href='/bacterial-blight/'>Bacterial blight guide</a>"],
    ["Branch or whole tree yellows and dries fast; black starburst in the wood", "Ceratocystis wilt and the wilt complex", "<a href='/pomegranate-wilt/'>Wilt guide</a>"],
    ["Fruit splits open without oily spots", "Moisture swings, low boron or calcium, heat", "<a href='/fruit-cracking/'>Fruit cracking guide</a>"],
    ["Sunken dark spots with pink spore masses, fruit rots in a week", "Anthracnose (Colletotrichum)", "Below"],
    ["Yellowing and tip burn, no wood discolouration", "Iron, zinc or magnesium shortage or salty water", "<a href='/pomegranate-fertilizer/'>Fertilizer guide</a>, <a href='/pomegranate-irrigation/'>irrigation guide</a>"],
    ["Galls on feeder roots, stunting", "Root-knot nematode", "Below"],
    ["Small holes in fruit, droppings at the calyx", "Fruit borer (anar butterfly)", "Below"],
]) + "<p>Photograph the problem on leaf, stem, fruit and root and show it to a KVK or ICAR-NRCP Solapur. Guessing from one symptom is the commonest cause of wasted spray.</p>"),
("fungal", "Fungal fruit rots and leaf spots", """
""" + cards([
    ("Fungus", "Anthracnose (Colletotrichum gloeosporioides)", "Sunken circular dark-brown to black spots on leaves and fruit, with pinkish spore masses in humid weather. Fruit can rot within a week. A Gujarat trial recorded up to 47.74% yield loss."),
    ("Fungus", "Alternaria leaf and fruit spot, heart rot", "Small circular to irregular brown spots with rings on leaves and fruit. Inside, arils can show black heart rot."),
    ("Fungus", "Cercospora spot", "Dark reddish-brown to blackish spots on leaves and rind, without the oily halo or L-shaped cracks of blight."),
    ("Fungus", "Scab (Sphaceloma or Elsinoe)", "Corky raised scabs on the rind that lower the market grade."),
    ("Fungus", "Phytophthora fruit rot", "Water-soaked brown-black soft rot on lower-canopy fruits in the monsoon."),
    ("Post-harvest", "Aspergillus, Penicillium, Phomopsis, Rhizopus", "Enter through micro-cracks, borer holes or the calyx. Clean harvest and cold storage reduce them."),
]) + """
<p>Managing these starts with the same cultural steps: sanitation, open canopy, avoiding wetting leaves late in the day, collecting and destroying cracked and rotted fruit, and bagging. In a JAU and SDAU Gujarat trial on Bhagwa in Mrig bahar, a tebuconazole with trifloxystrobin combination reduced leaf and fruit disease and raised yield from 8.23 to 15.75 kg per plant, but the research file notes that neither it nor the second-best combination was registered on pomegranate in the CIB&RC list it read. A trial result is not permission to spray. Registered single molecules and combinations for fruit spots exist, with pre-harvest intervals from 5 to 67 days depending on the product. Take the exact product, dose and interval from the current label.</p>"""),
("nematode", "Root-knot nematodes", """
<p>Meloidogyne incognita causes stunting, yellow leaves, small fruit and galls or knots on feeder roots, and its wounds let wilt fungi in. Reject any sapling that shows root galls. ICAR-NRCP lists neem cake at 100 to 500 g per plant with Purpureocillium lilacinum, Trichoderma and Aspergillus niger AN27. The research file found fluensulfone 2% GR registered for pomegranate at 40 g per plant (10 g per dripper) with a 91-day pre-harvest interval. Fluopyram 34.48% SC, which appears in an NRCP advisory, was registered only on tomato and cucumber in that file. Check the label and the interval before using either.</p>"""),
("pests", "The main pests at a glance", """
""" + table(["Pest", "Damage", "Non-chemical control in the sources"], [
    ["Fruit borer, anar butterfly (Deudorix isocrates)", "Larva bores into fruit, plugs the hole, fruit rots and drops. Flowering to maturity.", "Collect and destroy infested fruit; bag fruit after thinning; Trichogramma chilonis releases; neem or Bt"],
    ["Thrips (kokda)", "Curled leaves, silvery-brown corky scars on rind", "Blue or yellow sticky traps, 10 to 15 per acre; conserve predators; neem"],
    ["Aphids", "Sticky honeydew and sooty mould on tender shoots", "Conserve ladybirds and syrphid flies; lacewing grubs; marigold or maize border"],
    ["Ash whitefly", "Sooty mould on leaves", "Yellow sticky traps; avoid pyrethroids that flare whitefly"],
    ["Mealybugs and scales", "Cottony clusters at calyx; fruit drop; encrusted twigs", "Prune infested twigs; trunk grease band against ants; Cryptolaemus ladybird"],
    ["Fruit-piercing moths", "Pin-holes, fermentation and rot, August to October", "Remove the host weed Tinospora cordifolia; bag fruit; lights or smoke at night. Sprays do not work on adult moths"],
    ["Stem borer and shot-hole borer", "Sawdust at the trunk; pin-holes and white frass", "Probe tunnels with wire; clear webs; keep 3 to 5 stems; burn heavily bored trees"],
    ["Mites", "Bronzing of leaf underside and rind", "Avoid dust and pyrethroids; conserve predatory mites"],
    ["Termites", "Mud galleries on trunk in sandy arid soils", "Well-rotted FYM only; regular irrigation; scrape galleries; 3 to 5 stems"],
    ["Birds and bats", "Peck ripening fruit, which then rots", "Bird nets, bagging, reflective ribbon"],
]) + """
<p>Bagging fruit with white butter-paper or polypropylene non-woven bags, 60 to 75 days after set and after thinning, reduces sunburn, thrips, fruit borer and fruit-piercing moth, at roughly Rs 1 per fruit in material cost before labour (ICAR-NRCP).</p>"""),
("chem", "Before you use any chemical", """
""" + callout("warn", "Registered label first", "In India a pesticide must be registered for the crop and the pest. The research file counted only seven insecticides with a pomegranate label in the CIB&RC list of 30 September 2026 and very few acaricides or nematicides. We could not re-check the live lists from our systems. Read the current CIB&RC list and the pack label. If the product is not listed for pomegranate, do not use it.") + checks([
    "Many older manuals list banned chemicals: carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph are banned; dimethoate is banned on fruit eaten raw. Never copy an old spray chart.",
    "Do not spray broad-spectrum insecticides at peak bloom, because bees raise fruit set and quality.",
    "Respect the pre-harvest interval printed on the label, counting back from your planned picking date.",
    "For export, the whole fruit including peel is ground for residue testing. In German monitoring of pomegranates in 2022 to 2024, 25% of 117 samples exceeded EU limits, led by acetamiprid, flonicamid, sulfoxaflor, imazalil, buprofezin and chlorpyrifos.",
    "Keep a spray diary with date, product, dose and field, because exporters and APEDA ask for it.",
]) + "<p>If you plan to export, read the market and export guidance on APEDA's AnarNet system before choosing any spray.</p>"),
("ipm", "A simple yearly prevention routine", """
""" + steps([
    ("After harvest", "Prune, burn debris, paste cuts with 10% Bordeaux, disinfect tools between trees."),
    ("Rest and stress", "Rest 60 to 90 days, then stress until leaf drop. Keep bare stems in the sun for 15 to 20 days where blight is present."),
    ("Flower to fruit set", "Avoid sprays at peak bloom. Watch for thrips and borers. Keep irrigation steady after set."),
    ("Fruit growth", "Thin to the right load, bag fruit, collect and destroy cracked or rotted fruit, and keep drains open."),
    ("Harvest", "Pick clean, grade out damaged fruit and handle gently, because cracks and holes are doors for storage rots."),
]) ),
]

FAQ = [
    ("What are the main diseases of pomegranate in India?", "Bacterial blight (telya), the wilt complex (mar rog), fungal fruit rots and leaf spots such as anthracnose and Alternaria, and root-knot nematodes."),
    ("What is the difference between blight and wilt?", "Blight is a bacterial disease of leaves, twigs and fruit with oily spots and cankers. Wilt is a soil-borne complex that kills branches or whole trees and blackens the wood."),
    ("Why are my pomegranate fruits rotting?", "Common causes are anthracnose, Alternaria, Phytophthora in the monsoon, and entry through cracks and borer holes. Identify before you spray."),
    ("Which pesticides are banned for pomegranate in India?", "The CIB&RC list read for the research file bans carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph. Check the current list."),
    ("How do I protect fruit from the fruit borer?", "Collect and destroy infested fruit and bag fruit after thinning. Biological options include Trichogramma chilonis, neem and Bt."),
    ("Does fruit bagging work?", "ICAR-NRCP lists bagging against sunburn, thrips, fruit borer and fruit-piercing moth, at about Rs 1 per fruit in material."),
    ("What is kokda in pomegranate?", "Kokda is the farmer name for thrips damage and related leaf curl, with silvery-brown scarring on the rind."),
    ("Which sprays are safe for export fruit?", "Only those with a pomegranate label and a pre-harvest interval that you respect, checked against the importing country limits. Talk to your exporter and APEDA."),
]
PAS = ["pomegranate diseases list", "anar rog", "pomegranate fruit rot", "pomegranate pest control", "anthracnose pomegranate", "pomegranate fruit borer", "pomegranate thrips", "anar fal sadna"]
RELATED = [("/bacterial-blight/", "Bacterial blight", "Telya in detail."), ("/pomegranate-wilt/", "Wilt (mar rog)", "The soil-borne complex."), ("/fruit-cracking/", "Fruit cracking", "Splits that are not blight.")]
SOURCES = [
    "ICAR-NRCP (2023). Integrated Disease and Insect Pest Management (IDIPM) Schedule.",
    "DPPQ&S and NIPHM (2014). AESA IPM, Pomegranate, ppqs.gov.in.",
    "ICAR-NRCP (2021). Fruit piercing moth advisory; ICAR-NRCP (2026) Wilt and Six-Step guides.",
    "Golakiya et al. (2026). Indian J. Arid Hort. 8(1):56 to 60 (Gujarat anthracnose and fungicide trial).",
    "CIB&RC. Banned, refused and restricted list (31 July 2026) and Major Uses of Pesticides lists (30 September 2026), as read for the research file. Check the live lists.",
    "CVUA Stuttgart (2026). Pomegranates in Focus, update 2022 to 2024.",
    "APEDA (2017). Procedure for Export of Pomegranates.",
]
