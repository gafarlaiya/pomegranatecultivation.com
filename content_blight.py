from article import table, callout, steps, checks, cards, ev, chem_note
import sources as S

PATH = "/bacterial-blight/"
UPDATED = "1 December 2026"
KICKER = "Disease guide"
H1 = "Bacterial Blight (Telya) of Pomegranate: Symptoms, Causes and the ICAR-NRCP Six-Step Programme"
TITLE = "Pomegranate Bacterial Blight (Telya): Symptoms and Control"
DESC = "How to recognise telya (oil spot), what the ICAR-NRCP Six-Step programme is and is not for, why bahar choice matters, and what to verify before any spray."
QUICK = ("Bacterial blight, called telya or oil spot, is caused by the bacterium Xanthomonas axonopodis pv. punicae (also written Xanthomonas citri pv. punicae). It shows as oily spots on leaves, dark cankers at the nodes of twigs, and raised spots and L- or Y-shaped cracks on fruit. "
         "It spreads by rain splash, wind, unclean pruning tools and infected planting material. ICAR-NRCP's Six-Step document is a mainly cultural programme written for Mrig and late-Mrig orchards that were losing fruit to blight; it is not a schedule for every orchard. "
         "No spray cures an established infection, and this page gives no spray doses: any bactericide must carry a current CIB&RC pomegranate label, so check the label and ask your KVK. "
         "The older streptomycin with tetracycline mixtures should not be used; a government order to ban them was proposed in 2021 and we could not confirm that a final order was issued.")

SECTIONS = [
("what", "What bacterial blight is", """
<p>Telya is one of the main bacterial diseases of Indian pomegranate. ICAR-NRCP and trial papers report that when four disease groups (blight, wilt, fungal rots and nematodes) are left unmanaged, orchard loss can reach 60 to 100% (""" + ev("official") + """). That is a reported upper range for unmanaged orchards, not a typical loss. Severe blight epidemics were recorded in Solapur, Nashik, Sangli, Ahmednagar, Bagalkot and Vijayapura in 2006 to 2011 and 2019 to 2021, years of heavy or unseasonal rain, and many growers moved from Mrig to Hasta bahar afterwards.</p>
<p>The bacterium survives in infected bark, leaves and fruit. ICAR-NRCP describes it as favoured by about 25 to 35 degrees Celsius, humidity above 80%, and rain or dew. It spreads by splashing water, wind-driven spray, unclean pruning tools and infected nursery plants or air-layers. Flowers are not described as directly infected; the damage farmers see is on leaves, twigs and fruit.</p>
<p><b>Names.</b> Papers and advisories use Xanthomonas axonopodis pv. punicae, Xanthomonas citri pv. punicae and older names for the same disease. The common names telya and oil spot are used across states.</p>"""),
("identify", "How to recognise telya, and what it can be confused with", """
""" + cards([
    ("Leaf", "Oily, water-soaked spots", "Small translucent oily spots of about 2 to 5 mm that turn dark brown to black with a yellow halo. Joined spots cause early leaf fall."),
    ("Twig and stem", "Dark cankers at nodes", "Sunken brown-to-black cankers at the nodes that can girdle the stem. Branches may snap under fruit load."),
    ("Fruit", "Raised spots, L or Y cracks", "Raised dark spots with an oily look that split into L-shaped or Y-shaped cracks, opening the fruit to rots."),
    ("Weather", "Warm, humid and rainy", "ICAR-NRCP links severe outbreaks to warm humid weather with rain, especially in Mrig bahar in the Deccan."),
]) + table(["If you see", "It may be", "How to tell, and who can confirm"], [
    ["Oily translucent spots with yellow halo; L or Y cracks on spotted fruit", "Bacterial blight", "The oily margin and the L or Y crack are the markers in the ICAR-NRCP descriptions. Confirmation needs a plant pathologist or a lab test; photographs help your KVK."],
    ["Brown spots with rings on leaf or rind; black rot inside the fruit", "Alternaria spot and heart rot", "No oily margin. Cut the fruit and look inside."],
    ["Sunken dark spots, pink spore masses in humid weather", "Anthracnose", "See the <a href='/pomegranate-diseases/'>diseases hub</a>."],
    ["Plain splits in a clean rind, no spots", "Physiological cracking", "See the <a href='/fruit-cracking/'>fruit cracking guide</a>. Telya cracks follow spots; moisture cracks do not."],
    ["Dark patches after hail or on sun-facing fruit", "Hail or sunburn injury, which also opens the way for blight", "Check dates against weather events."],
]) + "<p>Do not diagnose from one symptom or from a photograph alone. Hail wounds, sunburn and fungal spots can sit beside blight on the same tree.</p>"),
("bahar", "Bahar choice and timing", """
<p>ICAR-NRCP says that in blight-endemic belts of Maharashtra and Karnataka, moving from Mrig (June to July flowering) to Hasta (September to October) keeps the susceptible stages out of the monsoon (""" + ev("official") + """). Whether that suits your orchard depends on your climate and water; Hasta fruit meets heat in February to April. The <a href="/pomegranate-bahar/">bahar guide</a> sets out the timing sources side by side.</p>"""),
("steps", "The ICAR-NRCP Six-Step programme: what it is and is not", """
""" + callout("warn", "Scope", "The 2026 Six-Step document is described in our source record as written for Mrig and late-Mrig orchards facing blight loss, and as taken up by growers' community. It is not the ICAR-NRCP general schedule. The IDIPM schedule (2023) and the NRCP FAQ (2018) give different and broader guidance; read them together, and do not treat the Six Steps as a calendar for an orchard that has no blight history.") + """
<p>The steps below paraphrase the programme as recorded in our research file. We could not re-open the Six-Step PDF for this release, so every item should be read against the original before you act (""" + ev("official") + """).</p>
""" + steps([
    ("1. Clean cuts and paste", "After harvest, prune out diseased, dead and crossing branches. The document says to cut 2 to 4 inches (5 to 10 cm) below a canker and seal with Bordeaux paste or a red-soil copper paste. The paste strengths and the copper product are as printed in that document and are not verified here."),
    ("2. Rest with nutrition", "Rest the tree before the next crop. The Six-Step document gives about 2 to 4 months; IDIPM 2023 gives a different range and the bahar guide shows both."),
    ("3. Withhold water until leaf drop", "Stop irrigation until leaves yellow and drop. Defoliant chemicals are a regulatory question covered in the bahar guide; no rate is given here. Collect and burn fallen leaves away from the orchard."),
    ("4. Sun-dry the bare stems", "Keep the tree dry for the period the document gives, so sun can dry latent infection on bark. The document says to stop and irrigate lightly if the twig tip begins to dry."),
    ("5. Build resistance and soil health", "The document lists salicylic acid sprays, soil sulphur, humic acid and bioformulations. We do not publish a salicylic acid or sulphur dose: we have not verified them, and salicylic acid has no pomegranate registration entry in the files we read. Ask ICAR-NRCP or your KVK."),
    ("6. Use only registered bactericides and clean tools", "Disinfect pruning tools between trees and spray only products with a current pomegranate label."),
]) + """
<p>Tool disinfection strength is not settled on our side: our research file records sodium hypochlorite at 1 to 2.5% (or 70% alcohol) from the ICAR-NRCP documents, while another ICAR-NRCP document was recorded earlier as 1 to 2%. Confirm the strength with ICAR-NRCP before you rely on either figure.</p>"""),
("spray", "Sprays and regulatory checks", """
""" + chem_note("Not a current use recommendation. No doses or intervals are published on this page. The lists below were read on 30 September 2026 for our research file and may have changed. Check the live CIB&RC list and the pack label, and count back the pre-harvest interval from your picking date.") + table(["Product or group", "What our sources say", "What to do"], [
    ["Copper sulphate pentahydrate 6% SC", "Listed for bacterial blight on pomegranate in the CIB&RC fungicide list as read (30.09.2026).", "Read the current label for dose, interval and phytotoxicity warnings."],
    ["Kasugamycin 5% with copper oxychloride 45% WP", "Listed for bacterial blight on pomegranate in the same list.", "Read the current label."],
    ["Copper sulphate with mancozeb WDG", "Listed for bacterial blight on pomegranate in the same list; the interval was long.", "Read the current label; mancozeb has export implications, so check with your exporter."],
    ["Bordeaux mixture", "Recommended by ICAR-NRCP IDIPM (2023). It did not appear as a pomegranate entry in the list we read.", "Treat as an institutional recommendation, not a label claim."],
    ["Bronopol", "IDIPM 2023 suggests it as a replacement for streptomycin with tetracycline. It was not found in the CIB&RC fungicide list we read.", "Check registration before buying. Do not use on the strength of the schedule alone."],
    ["Streptomycin with tetracycline mixtures", "Older schedules include it. A draft order dated December 2021 proposed a complete ban from 1 January 2024. We could not confirm that a final order was notified.", "Do not use, and ask the CIB&RC or your agriculture department what the current position is."],
]) + """
<p>Older manuals list several molecules that are banned in India according to the CIB&RC banned list as read for our research file (31 July 2026): carbaryl, benomyl, dichlorvos, dicofol, dinocap, endosulfan, methomyl, methyl parathion, phorate, phosphamidon, triazophos and tridemorph. Do not copy a spray chart from an old booklet.</p>"""),
("hygiene", "Hygiene and planting material", """
""" + checks([
    "Disinfect pruning tools between every tree (strength: see above, confirm with ICAR-NRCP).",
    "Buy plants from nurseries certified under the DBT NCS-TCP scheme where possible, and ask for the test certificate. Certification lowers the risk; it does not remove the need to inspect the plant.",
    "Burn pruned twigs and fallen leaves away from the orchard.",
    "Avoid heavy pruning in the rains and avoid working in the orchard when leaves are wet.",
    "After hail, bark wounds are entry points. ICAR-NRCP and PMFBY advisories describe a protective copper spray and Bordeaux paste on wounds; follow the current label for any spray.",
]) ),
("mistakes", "Common mistakes", """
<p>Waiting for fruit spots before acting, pruning with dirty tools or in wet weather, copying an old spray chart, treating the Six-Step document as a schedule for every orchard, skipping the rest period, and planting uncertified material from a neighbour. A strong copper dose on tender leaves can also burn them, which is why the label matters.</p>"""),
]

FAQ = [
    ("What is telya in pomegranate?", "Telya, or oil spot, is bacterial blight caused by Xanthomonas axonopodis pv. punicae. It causes oily leaf spots, dark stem cankers and spotted, cracked fruit."),
    ("How do I recognise bacterial blight?", "Look for small translucent oily spots with a yellow halo on leaves, dark sunken cankers at nodes, and raised dark spots that split into L- or Y-shaped cracks on fruit. Ask a KVK or plant pathologist to confirm."),
    ("Which bahar is safer from telya?", "ICAR-NRCP prefers Hasta bahar in blight-endemic belts of Maharashtra and Karnataka because fruit grows after the monsoon. The right choice depends on your climate and water."),
    ("Is the Six-Step programme for every orchard?", "No. It is described as written for Mrig and late-Mrig orchards facing blight loss. Read it with the IDIPM schedule and ICAR-NRCP's FAQ."),
    ("Can one spray cure bacterial blight?", "No source we hold says so. The ICAR-NRCP approach combines pruning, rest, dry exposure and, where a registered product exists, sprays used according to the current label."),
    ("Is streptomycin with tetracycline allowed?", "Do not use it. A December 2021 draft order proposed a ban from 1 January 2024, but we could not confirm a final order. Check the current position with the CIB&RC."),
    ("Is Bordeaux paste useful?", "ICAR-NRCP recommends it on cut ends. The paste strength is in the original document and is not verified on this page."),
    ("Does bacterial blight infect flowers?", "The ICAR-NRCP descriptions do not list flowers as directly infected. Twig and fruit lesions are what reduce yield and grade."),
    ("Can tissue-culture plants carry blight?", "Certified tissue-culture plants are tested for blight, wilt and nematodes under the DBT scheme. Uncertified air-layers and cuttings can carry them."),
    ("What weather favours telya?", "Warm, humid weather with rain or dew, according to ICAR-NRCP."),
]
PAS = ["telya disease of pomegranate", "pomegranate bacterial blight control", "anar telya upay", "oil spot pomegranate", "xanthomonas pomegranate", "pomegranate blight spray", "telya rog", "pomegranate black spots fruit"]
RELATED = [("/pomegranate-bahar/", "Bahar guide", "Choosing a blight-safer bahar."), ("/pomegranate-wilt/", "Wilt (mar rog)", "The soil-borne problem."), ("/pomegranate-diseases/", "All diseases", "Identify before you spray.")]
SOURCES = [
    S.SIXSTEP,
    S.with_locator(S.IDIPM, "pp. 1 to 3"),
    S.FAQ,
    S.RADHIKA,
    S.CIBRC_FUNG,
    S.CIBRC_BAN,
    {"label": "Prohibition of Streptomycin + Tetracycline in agriculture Order, 2021 (draft), as cited in Rajya Sabha Unstarred Question 978, 10 Feb 2023", "type": "unverified", "note": "final order not verified"},
    S.NRAA,
]
