from article import table, callout, steps, checks, cards

PATH = "/bacterial-blight/"
KICKER = "Disease guide"
H1 = "Bacterial Blight (Telya) of Pomegranate: Symptoms, Causes and the ICAR-NRCP Six-Step Programme"
TITLE = "Pomegranate Bacterial Blight (Telya): Symptoms and Control"
DESC = "How to recognise telya (oil spot), why bahar choice matters, and what ICAR-NRCP recommends: sanitation, rest, dry exposure, Bordeaux paste and registered sprays."
IMG = ("pomegranate-red-fruit-on-branch", "Healthy red pomegranate fruits on a leafy branch", "Healthy fruit on the branch. Telya spots, cankers and cracks look different from this clean rind.")
IMG_WH = (720, 960)
QUICK = ("Bacterial blight, called telya or oil spot, is caused by the bacterium Xanthomonas axonopodis pv. punicae. It causes oily spots on leaves, black cankers on twigs and L- or Y-shaped cracks on fruit. "
         "It spreads by rain splash, wind, dirty secateurs and infected plants. No commercial variety in India is resistant. ICAR-NRCP's Six-Step programme is mainly cultural: cut 5 to 10 cm below cankers and paste with Bordeaux, give a rest, withhold water until full leaf drop, expose bare stems to sun for 15 to 20 days, and use registered copper-based or kasugamycin-based sprays as per the current label. "
         "Do not use streptomycin with tetracycline. Choosing a bahar that keeps fruit out of the monsoon is the biggest single protection.")

SECTIONS = [
("what", "What bacterial blight is", """
<p>Telya is the most damaging disease of Indian pomegranate in many belts. The research file reports that unmanaged, the four main disease groups of pomegranate can cause 60 to 100% orchard loss, and blight is one of them. Severe epidemics hit Solapur, Nashik, Sangli, Ahmednagar, Bagalkot and Vijayapura in 2006 to 2011 and again in 2019 to 2021, years of monsoon and unseasonal rain. Those outbreaks pushed many growers to shift from Mrig to Hasta bahar and to adopt the ICAR-NRCP Six-Step programme.</p>
<p>The bacterium lives in infected bark, leaves and fruit. It thrives at 25 to 35 degrees Celsius and relative humidity above 80%, with rain or dew. Spread is by splashed water, wind-driven spray, unsterilised pruning tools and infected nursery plants or air-layers (gootee). Flowers are not directly infected, but fruit lesions and cankers are the damage farmers see.</p>"""),
("identify", "How to recognise telya", """
""" + cards([
    ("Leaf", "Oily, water-soaked spots", "Small translucent 'oily' spots of 2 to 5 mm that turn dark brown to black with a yellow halo. Joined spots cause early leaf fall."),
    ("Twig and stem", "Dark cankers at nodes", "Sunken brown-to-black cankers at the nodes that girdle the stem. Branches can snap under fruit load."),
    ("Fruit", "Raised spots, L or Y cracks", "Raised dark-brown to black oily spots that split into L-shaped or Y-shaped cracks, opening the arils to rots."),
    ("Weather", "Warm, humid and rainy", "Worst in 25 to 35 degrees with high humidity and intermittent rain. Severe in Mrig bahar in the Deccan."),
]) + """
<p>Fungal spots such as Cercospora, Alternaria and Colletotrichum on fruit lack the translucent oily margin and the typical L- or Y-shaped rind cracks. If you are unsure, photograph the spots and show them to your KVK or ICAR-NRCP Solapur. See the <a href="/pomegranate-diseases/">diseases overview</a> for the look-alikes.</p>"""),
("bahar", "Bahar choice: the biggest protection", """
<p>ICAR-NRCP says that in blight-endemic belts of Maharashtra and Karnataka, shifting from Mrig (June to July) to Hasta (September to October) avoids monsoon splash during the susceptible stages. Ambe fruit grows into the monsoon. Hasta fruit develops in dry post-monsoon winter. The trade-offs, such as heat in February to April, are in the <a href="/pomegranate-bahar/">bahar guide</a>.</p>"""),
("steps", "The ICAR-NRCP Six-Step programme in plain words", """
""" + steps([
    ("1. Clean cut and paste", "Right after harvest, prune out diseased, dead and crossing branches. Cut 5 to 10 cm (2 to 4 inches) below any canker and apply 10% Bordeaux paste, or red soil paste (4 kg red soil, 1 kg copper oxychloride 50% WP and 10 litres of water), to the cut."),
    ("2. Rest with nutrition (2 to 4 months)", "Rest the tree with light irrigation and rest-period nutrition so it recovers before the next crop."),
    ("3. Withhold water until 100% leaf drop", "Stop irrigation until leaves yellow and drop, using ethephon as per the current label to finish defoliation. Collect and burn fallen leaves outside the orchard."),
    ("4. Sun-dry the bare stems (15 to 20 days)", "Keep trees dry so sun dries latent cankers on bark. Stop and give light irrigation at once if 1 to 2 cm of twig tip dries."),
    ("5. Build resistance and soil health", "ICAR-NRCP lists four sprays of salicylic acid at 0.3 g per litre, soil sulphur at 20 to 30 g per plant, humic acid and bioformulations (Aspergillus niger AN27, Penicillium pinophilum and mycorrhiza)."),
    ("6. Spray only registered bactericides", "Use bactericides that carry a pomegranate label, as per the current label, and keep tools clean: dip secateurs in 1 to 2.5% sodium hypochlorite or 70% alcohol between every tree."),
]) + "<p>Restart irrigation in stages after step 4, as described in the bahar guide."),
("spray", "What to spray, and what not to", """
<p>The research file read the CIB&RC list of 30 September 2026 and found that copper sulphate pentahydrate 6% SC, kasugamycin 5% with copper oxychloride 45% WP, and copper sulphate with mancozeb were listed for bacterial blight on pomegranate. ICAR-NRCP also recommends Bordeaux mixture. We could not re-check the live list from our systems, so the doses and pre-harvest intervals are left off this page. Read the current CIB&RC list and the pack label, and ask your KVK. Count back from your planned picking date, because pre-harvest intervals are long for some copper products.</p>
<p><b>Streptomycin with tetracycline (often sold as Streptocycline-type mixtures):</b> do not use it. A draft government order of December 2021 proposed a complete ban on this combination in Indian agriculture from 1 January 2024. We could not verify that a final order was notified, so check the current position, but the older schedules that list it should not be followed. ICAR-NRCP's 2023 schedule names bronopol as a replacement, but bronopol did not appear in the CIB&RC fungicide list in the research file, so ask before buying.</p>"""),
("hygiene", "Hygiene that stops blight spreading", """
""" + checks([
    "Dip pruning tools in sodium hypochlorite (1 to 2.5%) or 70% alcohol between every tree.",
    "Buy certified tissue-culture plants (DBT NCS-TCP) or air-layers from a mother block free of blight, wilt and nematodes. Both blight and wilt travel on infected air-layers and cuttings.",
    "Burn pruned twigs and fallen leaves outside the orchard.",
    "Do not prune heavily in the rains.",
    "Avoid working in the orchard when leaves are wet.",
    "After hail, a protective copper spray and Bordeaux paste on bark wounds is advised in the ICAR-NRCP and PMFBY advisories.",
]) + "<p>Hail is the usual hidden cause of an outbreak: bruised rind and bark are open doors for the bacterium.</p>"),
("mistakes", "Common mistakes", """
<p>The most common mistake is waiting for fruit spots before acting. By then the bacterium is in the bark. Next come: pruning with dirty tools, pruning in wet weather, copying an old spray chart that includes banned or withdrawn chemicals, spraying a strong copper dose on young leaves that burns them, and planting new blocks with uncertified plants from a neighbour. Another is skipping the rest period, which weakens trees and shows up as a blight flare-up when irrigation restarts.</p>
<p>Older manuals still list carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph, which are banned in India, according to the CIB&RC list read in the research file. Never copy a spray chart from an old booklet.</p>"""),
]

FAQ = [
    ("What is telya in pomegranate?", "Telya, or oil spot, is bacterial blight caused by Xanthomonas axonopodis pv. punicae. It causes oily leaf spots, black stem cankers and cracked, spotted fruit."),
    ("How do I recognise bacterial blight?", "Look for small translucent oily spots with a yellow halo on leaves, dark sunken cankers at nodes, and raised black spots that split into L or Y shaped cracks on fruit."),
    ("Which bahar is safe from telya?", "ICAR-NRCP prefers Hasta bahar in blight-endemic belts of Maharashtra and Karnataka, because fruit grows after the monsoon."),
    ("Can bacterial blight be cured with one spray?", "No. The ICAR-NRCP programme combines pruning, Bordeaux paste, a rest period, dry exposure of bare stems, resistance-building sprays and registered bactericides."),
    ("Is streptomycin with tetracycline allowed?", "Do not use it. A December 2021 draft order proposed a complete ban from 1 January 2024. We could not verify a final order, so check the current CIB&RC position."),
    ("Is Bordeaux paste useful?", "Yes. ICAR-NRCP advises 10% Bordeaux paste on cut ends after cutting 5 to 10 cm below the canker."),
    ("Does bacterial blight infect flowers?", "No. Flowers are not directly infected, but fruit lesions and cankers on twigs reduce yield and grade."),
    ("Can tissue-culture plants carry blight?", "Certified tissue-culture plants from DBT NCS-TCP accredited labs are tested free of blight, wilt and nematodes. Uncertified air-layers and cuttings can carry blight."),
    ("What weather favours telya?", "Warm 25 to 35 degree weather with humidity above 80% and rain or dew."),
]
PAS = ["telya disease of pomegranate", "pomegranate bacterial blight control", "anar telya upay", "oil spot pomegranate", "xanthomonas pomegranate", "pomegranate blight spray", "telya rog", "pomegranate black spots fruit"]
RELATED = [("/pomegranate-bahar/", "Bahar guide", "Choosing a blight-safe bahar."), ("/pomegranate-wilt/", "Wilt (mar rog)", "The soil-borne killer."), ("/pomegranate-diseases/", "All diseases", "Fungal rots, nematodes and pests.")]
SOURCES = [
    "ICAR-NRCP (2026). Six-Steps to Manage Bacterial Blight Disease in Pomegranate, nrcpomegranate.in.",
    "ICAR-NRCP (2023). Integrated Disease and Insect Pest Management (IDIPM) Schedule.",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018).",
    "Radhika et al. (2022). The Pharma Innovation Journal 11(12).",
    "CIB&RC. Fungicide Major Uses of Pesticides list, as read for the research file on 30 September 2026. Check the live list.",
    "Prohibition of Streptomycin + Tetracycline in agriculture Order, 2021 (draft), as cited in Rajya Sabha Unstarred Question 978, 10 Feb 2023.",
    "CIB&RC. List of pesticides banned, refused registration and restricted in use, 31 July 2026.",
]
