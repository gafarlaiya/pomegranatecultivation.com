from article import table, callout, steps, checks, cards

PATH = "/pomegranate-bahar/"
KICKER = "Crop timing guide"
H1 = "Pomegranate Bahar: Ambe, Mrig and Hasta Compared, With the Rest, Stress and Flowering Steps"
TITLE = "Pomegranate Bahar: Ambe, Mrig and Hasta Timing Guide"
DESC = "Which pomegranate bahar suits your district, how ICAR-NRCP does rest, water stress, defoliation and restart, and the mistakes that cause weak flowering and blight."
IMG = ("pomegranate-fruit-cluster-immunity-programme", "Cluster of ripe red pomegranate fruits on a branch", "Ripe fruit on the tree. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (512, 512)
QUICK = ("An irrigated pomegranate flowers almost all year, so growers force one crop a year, called a bahar: Ambe (flowering in January to February), Mrig (June to July) or Hasta (September to October). "
         "The choice depends on when the monsoon arrives, how much summer water you have and whether bacterial blight (telya) is in your orchard. "
         "In blight-affected belts of Maharashtra and Karnataka, ICAR-NRCP advises moving from Mrig to Hasta so that fruit develops in dry post-monsoon weather. "
         "The ICAR-NRCP programme is a rest of 60 to 90 days, then 30 to 60 days of water stress, ethephon defoliation, light pruning and a staged restart of irrigation. Take only one bahar a year and none before 18 to 24 months.")

SECTIONS = [
("what", "What a bahar is and why you choose one", """
<p>Bahar is the Hindi word for a flowering season. A pomegranate planted in a warm place with water will keep producing shoots, flowers and fruit through the year. That sounds good, but fruit at all stages on the same tree gives uneven picking, heavy pest and disease pressure, and a tired tree. ICAR-NRCP therefore tells farmers to take a single, synchronised crop a year and to give the tree a rest of three to four months after harvest.</p>
<p>The research file for this site treats the choice of bahar as the single biggest decision for protecting an orchard from bacterial blight. The reason is simple weather. If fruit is growing when the monsoon rains and humidity arrive, blight spreads in splashed water. If the fruit grows in a dry cool winter, it stays cleaner and colours better.</p>"""),
("table", "Ambe, Mrig and Hasta: timing, harvest and suitability", """
""" + table(["Bahar", "Flowering", "Harvest", "Suited to", "What to watch"], [
    ["Ambe (Ambia)", "January to February", "June to August", "Places with assured irrigation through hot April and May: western Maharashtra, Karnataka, Telangana, Andhra Pradesh, Tamil Nadu, Madhya Pradesh", "Fruit grows into the monsoon. High risk of bacterial blight and anthracnose if the monsoon comes early"],
    ["Mrig", "June to July (or July to August where the monsoon is late)", "November to January (November to February in Gujarat and arid zones)", "Limited-water orchards with a June monsoon start: Rajasthan, Kutch, Banaskantha, Bhavnagar, Surendranagar, Rajkot and dry pockets of Maharashtra and Karnataka", "Saves summer water and gives winter colour in dry belts. In high-rain, blight-prone Deccan belts, the monsoon meets flowering and early fruit: severe telya, fruit rot and fruit-piercing moth"],
    ["Hasta", "September to October", "February to April", "Where the monsoon withdraws by September and winter is mild: blight-affected Maharashtra orchards, Karnataka, Saurashtra and Kutch in Gujarat, Andhra Pradesh and Telangana", "Preferred in blight-endemic areas. Erratic September to October rain can disturb stress and defoliation; February to April heat raises sunburn and cracking"],
    ["Cold belt (Himachal Pradesh, Jammu and Kashmir)", "April to May, a natural spring flush after winter dormancy", "August to October", "Temperate and sub-temperate belts", "One natural crop. Spring frost and hail are the risks"],
]) + "<p>Prices change daily with grade, variety and arrivals, so check live mandi rates on Agmarknet and e-NAM before deciding a bahar on market timing alone. We do not print seasonal price averages.</p>"),
("choose", "How to choose your bahar", """
""" + checks([
    "<b>Blight history.</b> If telya has been in the orchard, Hasta is the safer bahar in blight belts of Maharashtra and Karnataka. ICAR-NRCP advises avoiding Mrig for two to three years there.",
    "<b>Monsoon calendar.</b> Count back from your normal monsoon withdrawal. Fruit should be filling in dry weather and being picked before the next rains.",
    "<b>Summer water.</b> Ambe fruit grows through April and May and needs reliable water. Mrig needs less summer water. Hasta can replace Ambe to save summer water.",
    "<b>Soil.</b> Deep black cotton soil needs a longer stress period than light sandy soil.",
    "<b>Market window.</b> Hasta fruit arrives from February to April, Mrig from November, Ambe from June. Check current mandi rates, not old averages.",
]) + "<p>Switching bahar is not an overnight job. It is done by timing the rest and the stress period one season ahead, and ICAR-NRCP suggests doing it gradually in orchards where blight is present. Talk to your KVK or the NRCP Solapur helpline before changing a large block.</p>"),
("steps", "The ICAR-NRCP programme step by step", """
<p>The steps below follow the ICAR-NRCP Integrated Disease and Insect Pest Management schedule (2023) and its Six-Step bacterial blight programme (2026). Day numbers are approximate and depend on soil and weather.</p>
""" + steps([
    ("Harvest and main pruning (90 to 60 days before stress)", "Right after harvest, remove dead, diseased, criss-cross and water-shoot branches. On twigs with blight, cut 5 to 10 cm below the canker and apply 10% Bordeaux paste to the cut. Dip secateurs in 1 to 2% sodium hypochlorite or 70% alcohol between every tree."),
    ("Rest period (60 to 90 days, up to 4 months where blight is present)", "Give light irrigation (about 30 to 40% of normal) and rest-period nutrition: farmyard manure and one third to one half of the annual NPK with micronutrients, so the tree rebuilds its reserves."),
    ("Water stress (30 to 60 days)", "Stop irrigation completely: 30 to 45 days on light sandy loam, 60 to 90 days on deep black soil, until leaves yellow and drop. Do not stress beyond the point where light soil roots begin to die."),
    ("Defoliation (day 0)", "When 70 to 80% of leaves have yellowed, ethephon is used to bring 100% leaf drop. ICAR-NRCP advises 2 to 2.5 ml per litre of water. Collect and burn fallen leaves outside the orchard. Check the current label and the pre-harvest interval before you spray."),
    ("Dry exposure of bare stems (15 to 20 days in blight orchards)", "Keep defoliated trees dry so sun and heat dry latent bark cankers. Restart light irrigation at once if 1 to 2 cm of twig tip begins to dry."),
    ("Light pruning and basin preparation (day 15 to 20)", "Tip shoots 8 to 10 inches, paste fresh cuts, and apply basal manure, the rest of the basal NPK and bioformulations such as Trichoderma, Penicillium pinophilum and Aspergillus niger AN27."),
    ("Irrigation restart (day 20 to 35)", "Give a first irrigation at about 25 to 30% of normal, then step up over 10 to 15 days to the normal drip schedule. Buds sprout in 10 to 15 days and flowering begins 30 to 40 days after the first irrigation. Never flood a stressed tree: it causes bud drop and bark splitting."),
]) + callout("tip", "Never start before the tree is ready", "ICAR-NRCP says not to force a bahar before 18 to 24 months from planting. Young trees need an uninterrupted frame-building phase. Forcing early stunts the canopy and shortens the productive life of the orchard.")),
("pgr", "Defoliation chemicals and flower boosters", """
<p>Many shops sell hormone cocktails that promise heavy flowering. The research file read the CIB&RC list of major pesticide uses for plant growth regulators dated 30 September 2026 and found only two names with a pomegranate label: ethephon (for defoliation) and paclobutrazol. Paclobutrazol is listed for regulatory status only, and the file does not recommend it because repeated soil drenching can stunt feeder roots. NAA, GA<sub>3</sub>, chlormequat, nitrobenzene, hydrogen cyanamide, forchlorfenuron and 6-BA had no pomegranate label in that reading. We could not re-check the live list from our systems, so look at the current CIB&RC list and the pack label before you buy.</p>
<p>Ethephon overdose (above 2.5 ml per litre) can cause twig dieback, bark splitting and heavy flower drop. Do not spray it on a tree whose bark is already shrivelled from stress in hot weather without first giving a light irrigation. For export orchards, residues matter: check the pre-harvest interval on the label and talk to your exporter.</p>
<p>ICAR-NRCP's FAQ mentions 2,4-D at 10 ppm to reduce drop of fertilised flowers and fruitlets. The research file flags that this use has no CIB&RC pomegranate label, so it is shown here as a published statement, not as advice to spray.</p>"""),
("flowers", "Why most early flowers drop, and what is not a problem", """
<p>Pomegranate carries three flower types. Hermaphrodite (vase-shaped) flowers set fruit and make up 25 to 60% of flowers. Male (bell-shaped) flowers, 20 to 47%, cannot set fruit and fall naturally, and in early flushes they can be up to 80% of the drop. Intermediate flowers, 14 to 24%, are mostly sterile. Seeing a carpet of fallen flowers is therefore normal. Do not respond with a hormone spray.</p>
<p>A weak rest period, too much nitrogen before flowering and water stress during bud formation raise the share of male flowers. Heat above 38 to 40 degrees with very dry air, and continuous rain that stops bees, reduce fertilisation. Boron and zinc shortage reduces pollen tube growth, and thrips scar flower parts. Avoid broad-spectrum insecticides, especially pyrethroids and neonicotinoids, during peak bloom, because honeybees improve fruit set and quality.</p>"""),
("load", "Crop load after fruit set", """
<p>ICAR-NRCP's FAQ (2018) gives 40 to 60 fruits per plant in year 3, 60 to 80 in year 4, 80 to 100 in year 5 and 100 to 150 from year 6. Its Bimonthly Advisory (Dec 2023 to Jan 2024) gives 50 to 70 for 2- to 4-year-old trees and 80 to 100 for trees of five years and above. The two documents differ, so treat these as a range and match the number to tree vigour and your market grade. An overloaded young tree gives small, poorly coloured fruit and a shorter life.</p>"""),
("risks", "Risks of getting bahar regulation wrong", """
""" + cards([
    ("Too long a stress", "Root death in light soils", "Withholding water beyond the point of leaf wilting in light soil kills roots. A sudden monsoon or irrigation restart then triggers a blight flare-up, and bare scaffolds can sunburn or split."),
    ("Too short a rest", "Weak flush, many male flowers", "Skipping the 60 to 90 day rest uses up reserves. The result is a weak flush, more than 75% male flowers, poor set and small fruit."),
    ("Wrong bahar for the weather", "Telya and fruit rot", "Fruit growing into heavy monsoon rain carries blight and fungal rot. Match the bahar to your rainfall, not to a neighbour's calendar."),
    ("Chemical shortcuts", "Residue and legal trouble", "Using unregistered hormones can mean rejection of export lots and an offence under the Insecticides Act. Check the label."),
])),
]

FAQ = [
    ("Which bahar is best for pomegranate in India?", "There is no single best bahar. In blight-endemic belts of Maharashtra and Karnataka, ICAR-NRCP prefers Hasta (flowering September to October). Mrig suits dry belts like Kutch and Rajasthan, and Ambe suits places with assured summer water and a late monsoon."),
    ("When is Mrig bahar taken?", "Flowering is in June to July, and harvest runs from about November to January, or to February in Gujarat and arid zones."),
    ("When is Hasta bahar taken?", "Flowering is in September to October and harvest from February to April, with export peak January to April."),
    ("How long should the rest period be?", "ICAR-NRCP gives 60 to 90 days, and up to four months in orchards with bacterial blight."),
    ("How do I stop water for bahar?", "Withhold irrigation completely for 30 to 45 days on light soil and 60 to 90 days on deep black soil, until leaves yellow and drop, then restart in stages."),
    ("Is ethephon registered for pomegranate?", "In the research file's reading of the CIB&RC list of 30 September 2026, ethephon is registered for defoliation. Check the current label for dose and pre-harvest interval."),
    ("At what age can I take the first bahar?", "Not before 18 to 24 months. ICAR-CIAH suggests starting commercial fruiting from the third year."),
    ("Why are my flowers falling?", "Mostly because male flowers fall naturally. If many hermaphrodite flowers fail, think of heat, rain, boron, thrips or a weak rest period. Fruit that falls after setting is a different problem."),
    ("Can I take two crops a year?", "ICAR-NRCP says take only one bahar a year and give a 3 to 4 month rest. Continuous cropping exhausts reserves and spreads blight across seasons."),
]
PAS = ["ambe bahar", "mrig bahar", "hasta bahar", "pomegranate bahar treatment", "bahar kaise le", "pomegranate flowering time", "pomegranate defoliation ethephon", "pomegranate rest period", "anar bahar niyojan"]
RELATED = [("/bacterial-blight/", "Bacterial blight (telya)", "Why bahar choice protects the orchard."), ("/pomegranate-irrigation/", "Irrigation guide", "Water by age and bahar."), ("/pomegranate-fertilizer/", "Fertilizer guide", "Basal dose at the end of rest.")]
SOURCES = [
    "ICAR-NRCP (2023). Integrated Disease and Insect Pest Management (IDIPM) Schedule, nrcpomegranate.in.",
    "ICAR-NRCP (2026). Six-Steps to Manage Bacterial Blight Disease in Pomegranate.",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018) and Bimonthly Advisory for Bearing Pomegranate Orchards (Dec 2023 to Jan 2024).",
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, pp. 31 to 33.",
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65.",
    "NHB. Pomegranate Model DPR, p. 7.",
    "Kumar et al. (2019). Fruits 74(4):151 to 160.",
    "CIB&RC. Major Uses of Pesticides: Plant Growth Regulators, as read for the research file on 30 September 2026. Check the live list before use.",
]
