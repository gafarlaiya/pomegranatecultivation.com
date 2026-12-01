from article import table, callout, steps, checks, cards, ev, chem_note
import sources as S

PATH = "/pomegranate-wilt/"
UPDATED = "1 December 2026"
KICKER = "Disease guide"
H1 = "Pomegranate Wilt (Mar Rog): Causes, Look-alikes and Safe Next Steps"
TITLE = "Pomegranate Wilt (Mar Rog): Symptoms and Management"
DESC = "Wilt is a complex, not one disease. How to tell Ceratocystis wilt from look-alikes, what to confirm before removing a tree, and how to reduce spread."
QUICK = ("Wilt, called mar rog, is not one disease. ICAR-NRCP describes a complex in which Ceratocystis fimbriata causes the true wilt, with other fungi, root-knot nematodes and shot-hole borers adding to the damage. "
         "Many things that make a tree yellow and droop are not wilt: waterlogging, salty water, a collar rot or a stem borer can look alike. "
         "So confirm the cause with your KVK or a plant pathologist before you remove a tree or start a treatment. "
         "The ICAR-NRCP wilt document gives two separate removal statements, both after the cause has been identified: plants with more than 25% dry branches, or completely dead plants, should be removed and burnt (management item 10); and plants with more than 25% canopy loss should preferably be uprooted and burnt (item 13). These are guidance for confirmed wilt, not a rule for every kind of yellowing or decline. "
         "This page publishes no pit-treatment chemical, dose or method: the drench and pit chemicals in institutional advisories had no pomegranate label in the list we read, and some are hazardous.")

SECTIONS = [
("what", "A complex, not a single disease", """
<p>Farmers use "wilt" for any tree that yellows, droops and dies. The ICAR-NRCP wilt document and the trial papers describe several organisms working together (""" + ev("official") + """): Ceratocystis fimbriata (true wilt), Fusarium, collar and root-rot fungi, root-knot nematodes (Meloidogyne incognita) and shot-hole borer beetles. The fungus enters through wounds. Nematodes and borers make wounds. Waterlogged, heavy soils and humid post-monsoon weather are described as making things worse.</p>
<p>We have not found a verified figure for the age at which wilt orchards decline, so none is given here.</p>"""),
("identify", "Differential diagnosis: what else can look like wilt", """
""" + table(["Cause", "What the sources describe", "How it is told apart", "Confirm with"], [
    ["Ceratocystis wilt", "Branches or the whole tree yellow, droop and dry over weeks. Cut wood shows dark grey-brown to black starburst discolouration and an alcohol-like smell.", "The smell and starburst in the wood.", "Plant pathologist or lab culture"],
    ["Fusarium wilt", "Brown to reddish streaking in the wood without that smell.", "Streaks, no smell. Very similar to other wilts by eye.", "Lab culture"],
    ["Collar and root rots (Rhizoctonia, Phytophthora, Sclerotium, Macrophomina)", "Bark shredding at ground level; white fungal mats or tiny sclerotia; feeder-root decay.", "Look at the collar and roots, not only the canopy.", "Lab culture"],
    ["Root-knot nematode", "Stunting, yellowing and galls on feeder roots; it also wounds roots and lets wilt fungi in.", "Galls on roots.", "Nematode count from soil and roots"],
    ["Shot-hole borer or stem borer", "Pin-sized holes and white frass noodles (shot-hole); sawdust at the trunk base (stem borer).", "Holes and frass on the stem.", "Entomologist or KVK"],
    ["Waterlogging", "Yellowing and drooping after standing water; roots rot from lack of air.", "Check drainage and irrigation records. The cause can be water alone.", "Soil and drainage check"],
    ["Salinity or alkalinity", "Tip burn and yellowing with salty water.", "Water and soil tests.", "Lab tests; see the <a href='/pomegranate-irrigation/'>irrigation guide</a>"],
    ["Nutrient shortage such as iron or zinc", "Interveinal yellowing or small leaves; often in high-pH soils.", "No wood discolouration. Leaf and soil tests.", "Lab tests; see the <a href='/pomegranate-fertilizer/'>fertilizer guide</a>"],
    ["Bacterial blight cankers", "Dark cankers at nodes can girdle and kill a branch, and twigs die back.", "Oily leaf and fruit spots elsewhere on the tree.", "See the <a href='/bacterial-blight/'>blight guide</a>"],
]) + callout("tip", "A practical order of work", "Photograph the tree, the cut wood, the collar and the roots. Take a labelled sample to the nearest KVK, State Agriculture University or ICAR-NRCP Solapur. Mark and watch neighbouring trees. Do not spray, drench or uproot on a guess.")),
("spread", "How wilt spreads, according to the sources", """
<p>ICAR-NRCP lists irrigation water, contaminated tillage tools, infected planting material and shot-hole borer activity. For planting material, ICAR-NRCP recommends bio-hardened tissue-culture plants from DBT NCS-TCP accredited facilities; check the batch certificate and the nursery on the DBT site. Suckers from bearing trees and air-layers from unknown mother plants are listed as risks. The claim that no Indian variety is resistant appears in the ICAR-NRCP documents as recorded in our research file; we have not re-checked it.</p>"""),
("manage", "What the institutions advise, and how to use it", """
<p>The items below are paraphrased from the ICAR-NRCP wilt document (""" + ev("official") + """; page numbers are PDF page numbers). Treat each as guidance to discuss with your KVK, not as a protocol.</p>
""" + table(["Item", "What the document says", "Our caution"], [
    ["Removal guidance, statement 1 (PDF p. 5, item 10)", "Plants showing more than 25% dry branches, or completely dead plants, should be removed and burnt.", "A source statement about dry branches and dead plants. It is not a rule for yellowing or drooping from other causes."],
    ["Removal guidance, statement 2 (PDF p. 7, item 13)", "Plants with more than 25% canopy loss should preferably be uprooted and burnt for better wilt management.", "A different measure (canopy loss, not dry branches) and a softer action (preferably). Do not read it as the same rule as statement 1."],
    ["Cause first (PDF pp. 1 to 2; item 6)", "The document says to pinpoint the cause from symptoms before control measures, because nutrient deficiencies or toxicities and irrigation errors, including blocked drippers, can also cause yellowing or drying.", "Get the cause confirmed by a suitable SAU or ICAR laboratory when uncertain, before any irreversible removal."],
    ["Isolation trench", "Dig a trench 3 to 4 feet deep around an infected patch to cut root contact.", "Stated in the document; cost and soil suitability are your decision."],
    ["Pit solarisation or sun exposure", "Leave the pit exposed to sun for several weeks, or solarise under transparent polythene, then refill with fresh soil before replanting.", "Durations are in the original document and were not re-checked here."],
    ["Planting material", "Use certified tissue-culture plants; do not plant straight into the old pit.", "Certification reduces risk; it does not guarantee a plant free of disease."],
    ["Biological agents", "Trichoderma, Aspergillus niger AN27 and Purpureocillium lilacinum are named.", "These are institutional recommendations; product quality varies and none was shown on a pomegranate label in the lists we read."],
    ["Pit chemical treatment", "The document describes a chemical pit treatment.", "Not reproduced here. The chemical is hazardous and we have not verified a current label or safe method. Ask the department of agriculture."],
]) + chem_note("Soil-drench chemicals in the ICAR-NRCP advisory (a fungicide combined with an insecticide) had no CIB&RC pomegranate label in the list read on 30 September 2026, and one of the molecules has been a cause of export residue rejections. Do not apply them on the basis of this page. We publish no dose.") + """
<h3>One university trial, read with care</h3>
<p>A University of Horticultural Sciences Bagalkot field trial (2020 to 2021) compared several drench modules (""" + ev("trial") + """). Its best module halted new infection and gave 35.27 tonnes per hectare against 22.22 tonnes in the NRCP check, but it was one trial at one site over one period. Most of the chemicals in that module had no pomegranate label in the list we read, and only one nematicide did. We do not reproduce the module. It is a research result, not a package to copy.</p>"""),
("replant", "Replanting a wilt plot", """
<p>Do not replant into an old wilt pit without advice. The ICAR-NRCP document describes removing infected trees, exposing or solarising the pit, refilling with fresh soil and using certified planting material. Pit size, soil mix and bio-agent quantities in the original are not repeated here because we have not verified them. Keep the first irrigations gentle and avoid water standing near the stem.</p>
<p>Clean pruning and digging tools between trees. The disinfectant strength in the ICAR-NRCP documents has not been settled on our side; see the <a href="/bacterial-blight/">blight guide</a>.</p>"""),
("prevent", "Prevention before planting", """
<p>ICAR-NRCP recommends well-drained, medium-textured soil at least 60 to 90 cm deep and raised beds with drains on heavy soils. Keep drippers off the trunk. See the <a href="/pomegranate-irrigation/">irrigation guide</a> for layout, the <a href="/pomegranate-spacing/">spacing guide</a>, and the <a href="/pomegranate-varieties/">varieties guide</a> for planting material.</p>"""),
]

FAQ = [
    ("What is mar rog in pomegranate?", "It is the wilt complex: Ceratocystis fimbriata wilt together with Fusarium, collar-rot fungi, root-knot nematodes and shot-hole borer, according to ICAR-NRCP."),
    ("How do I know it is Ceratocystis wilt?", "ICAR-NRCP describes dark grey-brown to black starburst discolouration and an alcohol-like smell in cut wood. Because other causes look similar, get a lab or KVK to confirm."),
    ("When does ICAR-NRCP advise removing a wilting plant?", "Its wilt document has two separate statements: plants with more than 25% dry branches, or completely dead plants, should be removed and burnt (item 10), and plants with more than 25% canopy loss should preferably be uprooted and burnt (item 13). Drying can also come from nutrient problems, toxicities or irrigation errors, so confirm the cause first."),
    ("What chemical should I put in the pit?", "This page does not give one. The pit chemical in institutional advisories is hazardous and we have not verified a current label or safe method. Ask your department of agriculture."),
    ("Can I replant in the same pit?", "Not without advice. ICAR-NRCP describes sun exposure or solarisation, fresh soil and certified plants."),
    ("Does waterlogging cause wilt?", "Waterlogging can kill roots by itself, and it also favours soil pathogens. Good drainage and raised beds are advised on heavy soil."),
    ("Are tissue-culture plants safer?", "ICAR-NRCP recommends certified tissue-culture plants because they are tested under the DBT scheme. Certification lowers risk but cannot guarantee a disease-free orchard."),
    ("Which chemicals are registered for wilt?", "In the CIB&RC lists read for our research file, only one nematicide had a pomegranate label, and most drench chemicals named in advisories did not. Check the live lists."),
]
PAS = ["pomegranate wilt disease", "mar rog anar", "ceratocystis pomegranate", "pomegranate wilt treatment", "anar sukaro", "pomegranate nematode", "pomegranate tree drying", "shot hole borer pomegranate"]
RELATED = [("/bacterial-blight/", "Bacterial blight", "The other major disease."), ("/pomegranate-diseases/", "All diseases", "Identify before you spray."), ("/pomegranate-irrigation/", "Irrigation guide", "Drainage and drip placement.")]
SOURCES = [
    S.WILT,
    S.MESTA,
    S.NAVYASHREE,
    S.FAQ,
    {"label": "DBT. National Certification System for Tissue Culture Raised Plants (NCS-TCP)", "url": "https://ncstcp.dbt.gov.in", "type": "official"},
    S.CIBRC_FUNG,
    S.CIBRC_INSECT,
]
