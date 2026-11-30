from article import table, callout, steps, checks, cards

PATH = "/pomegranate-wilt/"
KICKER = "Disease guide"
H1 = "Pomegranate Wilt (Mar Rog): Ceratocystis, Nematodes and What Farmers Can Do"
TITLE = "Pomegranate Wilt (Mar Rog): Symptoms and Management"
DESC = "How to recognise pomegranate wilt, why it is a soil-borne complex of Ceratocystis, nematodes and borers, when to uproot a tree, and how to replant safely."
IMG = ("pomegranate-single-fruit-on-tree", "Single red pomegranate fruit on a healthy tree", "A healthy tree with fruit. Wilt kills trees quickly, so early recognition matters.")
IMG_WH = (675, 900)
QUICK = ("Wilt, called mar rog, is not one disease but a complex. Ceratocystis fimbriata causes true wilt with a black starburst in the wood and an alcohol-like smell. Fusarium, collar-rot fungi, root-knot nematodes (Meloidogyne incognita) and shot-hole borers add to the damage. "
         "ICAR-NRCP advises that a tree with more than 25% of its canopy wilted cannot be saved: uproot it, burn it, and treat the pit with formalin. Dig isolation trenches 3 to 4 feet deep around patches, avoid waterlogging, and plant certified tissue-culture plants. "
         "Drench advice from institutions often names chemicals without a pomegranate label, so check the label and ask your KVK.")

SECTIONS = [
("what", "A complex, not a single disease", """
<p>Farmers use the word wilt for any tree that yellows, droops and dies. ICAR-NRCP and trial papers show several causes working together. The main one, Ceratocystis fimbriata, enters through wounds. Root-knot nematodes wound roots and give it entry. Shot-hole borer beetles, tiny insects about 1.5 to 2 mm long, bore pin-sized holes in the stem and carry the fungus. Collar and root rots, such as Rhizoctonia, Phytophthora, Sclerotium and Macrophomina, add to the loss. Fusarium wilt shows brown to reddish streaks in the wood but no alcohol smell.</p>
<p>Wilt-affected orchards in Maharashtra often decline after 8 to 10 years, although we could not verify an exact state-wide average age. The pathogens live in soil, so waterlogged, heavy clay soils and humid post-monsoon weather make things worse.</p>"""),
("identify", "How to recognise wilt", """
""" + checks([
    "Sudden yellowing, drooping and drying of leaves on one branch or a few branches, then the whole tree within weeks.",
    "Cut a root or stem: dark grey-brown to black starburst discolouration in the wood, with a fermented or alcohol-like smell, points to Ceratocystis.",
    "Brown to reddish streaks without that smell suggest Fusarium.",
    "Bark shredding at ground level, white fungal mats or tiny round sclerotia suggest collar rot.",
    "Galls or knots on feeder roots point to root-knot nematodes.",
    "Pin-sized holes in the stem with white powder noodles point to shot-hole borer.",
]) + callout("warn", "Do not confuse wilt with look-alikes", "Iron chlorosis in calcareous soil, salt injury from saline irrigation water and zinc or magnesium shortage cause yellowing and tip burn that are often mistaken for wilt. A water test, soil test and a split root or stem will tell them apart.")),
("spread", "How wilt spreads", """
<p>The fungus moves in irrigation water, on contaminated tillage tools, in infected planting material and through shot-hole borer activity. Never take basal suckers from bearing trees as planting material, because suckers carry nematodes and wilt from the parent roots. Air-layers and cuttings from infected mother blocks carry latent infection, and no variety in India is resistant. ICAR-NRCP therefore recommends bio-hardened tissue-culture plants from DBT NCS-TCP accredited facilities for new orchards, especially in new areas. Check the batch has a pathogen-free and genetic fidelity certificate and an NCS-TCP barcode, and verify the nursery on ncstcp.dbt.gov.in.</p>"""),
("manage", "What ICAR-NRCP advises", """
""" + steps([
    ("Triage", "A tree with more than 25% of its canopy wilting cannot be recovered. Uproot it completely, with lateral roots, and burn it outside the orchard. Do not leave stumps in place."),
    ("Treat the pit", "Drench the pit with 37 to 41% formalin, 0.5 litre in 10 litres of water, cover with polythene for a week, then aerate before replanting. Formalin is hazardous, so use protective gear and ask the department how to handle it."),
    ("Isolate", "Dig trenches 3 to 4 feet deep around the infected patch to cut root-to-root contact."),
    ("Protect neighbours", "Drench the affected tree zone and 4 to 6 surrounding healthy trees with the soil treatments advised for your area, followed by bioagents such as Aspergillus niger AN27, Purpureocillium lilacinum and Trichoderma. Take the chemical names and doses from your KVK, not from a shop."),
    ("Control borers and nematodes", "Remove and burn heavily bored trees, avoid waterlogging, and paste the lower stem up to 2 feet. For nematodes, ICAR-NRCP lists neem cake with Purpureocillium lilacinum, Trichoderma and A. niger."),
]) + """
<p>The soil-drench chemicals named by institutions are where care is needed. The research file notes that the propiconazole with chlorpyrifos drench in the ICAR-NRCP advisory had no CIB&RC pomegranate label as of 30 September 2026, and that chlorpyrifos has triggered EU residue rejections. In a University of Horticultural Sciences Bagalkot field trial (2020 to 2021), a module including neem cake, fluensulfone granules, tebuconazole, Trichoderma, propiconazole and tricyclazole halted new infection and gave 35.27 tonnes per hectare against 22.22 tonnes in the NRCP check. Of those, only fluensulfone 2% GR had a pomegranate label in the file, with a 91-day pre-harvest interval. That trial is a result for one place and year, not a package for you. We could not re-check the live CIB&RC list, so confirm any chemical on the label first.</p>"""),
("replant", "Replanting a wilt plot", """
<p>Never replant straight into an old wilt pit. ICAR-NRCP advises uprooting and burning infected trees, excavating the 1 m pit and exposing it to summer sun for 6 to 8 weeks (or solarising for 6 weeks under 50 to 100 micron transparent polythene), then refilling with fresh wilt-free topsoil, 20 kg of farmyard manure, 2 kg of neem cake and a Trichoderma and Paecilomyces bio-consortium. Use certified tissue-culture plants and keep the first irrigations gentle.</p>
<p>The sanitation steps are the same ones used against blight: dip tools in sodium hypochlorite (1 to 2%) or 70% alcohol between every tree, and seal cut ends larger than 2 cm with 10% Bordeaux or copper oxychloride paste.</p>"""),
("prevent", "Prevention before planting", """
<p>Pick a well-drained, shallow to medium sandy loam, loam, alluvial or light murrum soil at least 60 to 90 cm deep. Avoid poorly drained black soil. If you must use it, plant on raised beds, 2 feet wide on each side of the stem and 1 foot high, with drains. Keep drippers away from the trunk. See the <a href="/pomegranate-irrigation/">irrigation guide</a> and the <a href="/pomegranate-spacing/">spacing guide</a> for layout and the <a href="/pomegranate-varieties/">varieties guide</a> for planting material.</p>"""),
]

FAQ = [
    ("What is mar rog in pomegranate?", "It is the wilt complex: Ceratocystis fimbriata wilt together with Fusarium, collar-rot fungi, root-knot nematodes and shot-hole borer."),
    ("How do I know it is Ceratocystis wilt?", "Cut the wood. A dark grey-brown to black starburst with a fermented or alcohol-like smell points to Ceratocystis."),
    ("Can a wilted pomegranate tree be saved?", "ICAR-NRCP says a tree with more than 25% of its canopy wilting cannot be saved. Uproot and burn it, and treat the pit."),
    ("What is the formalin dose for a wilt pit?", "ICAR-NRCP advises 0.5 litre of 37 to 41% formalin in 10 litres of water per pit, covered for one week. It is a hazardous chemical, so ask the department for safe handling."),
    ("Can I replant in the same pit?", "No. Burn the old tree, expose the pit to sun for 6 to 8 weeks or solarise it, replace the soil and use certified tissue-culture plants."),
    ("Does waterlogging cause wilt?", "It does not cause it alone, but it favours the soil pathogens. Raised beds and good drainage are advised on heavy soil."),
    ("Are tissue-culture plants safer?", "Yes. ICAR-NRCP recommends bio-hardened tissue-culture plants from DBT NCS-TCP facilities because they are tested free of blight, wilt and nematodes."),
    ("Which chemicals are registered for wilt?", "The research file found few drench chemicals with a pomegranate label. Only fluensulfone 2% GR for root-knot nematode was confirmed there. Check the current label."),
]
PAS = ["pomegranate wilt disease", "mar rog anar", "ceratocystis pomegranate", "pomegranate wilt treatment", "anar sukaro", "pomegranate nematode", "pomegranate tree drying", "shot hole borer pomegranate"]
RELATED = [("/bacterial-blight/", "Bacterial blight", "The other major disease."), ("/pomegranate-diseases/", "All diseases", "Rots, nematodes and pests."), ("/pomegranate-irrigation/", "Irrigation guide", "Drainage and drip placement.")]
SOURCES = [
    "ICAR-NRCP (2026). Pomegranate Wilt: Identification and Management, nrcpomegranate.in.",
    "Mesta et al. (2022). The Pharma Innovation Journal 11(5):2495 to 2499 (UHS Bagalkot wilt modules).",
    "Navyashree et al. (2022). The Pharma Innovation Journal 11(4).",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018).",
    "DBT. National Certification System for Tissue Culture Raised Plants (NCS-TCP), ncstcp.dbt.gov.in.",
    "CIB&RC. Major Uses of Pesticides lists, as read for the research file on 30 September 2026. Check the live lists.",
]
