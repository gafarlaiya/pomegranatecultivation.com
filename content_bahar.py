from article import table, callout, steps, checks, cards, ev, chem_note
import sources as S

PATH = "/pomegranate-bahar/"
UPDATED = "1 December 2026"
KICKER = "Crop timing guide"
H1 = "Pomegranate Bahar: Ambe, Mrig and Hasta Compared, With How to Choose and Regulate One"
TITLE = "Pomegranate Bahar: Ambe, Mrig and Hasta Timing Guide"
DESC = "Which pomegranate bahar suits your orchard, how ICAR-NRCP sources describe rest, water stress and restart, and a decision guide that avoids one-size answers."
IMG = ("pomegranate-fruit-cluster-immunity-programme", "Cluster of ripe red pomegranate fruits on a branch", "Ripe fruit on the tree. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (512, 512)
QUICK = ("An irrigated pomegranate flowers almost all year, so growers force one crop a year, called a bahar: Ambe (flowering January to February), Mrig (June to July) or Hasta (September to October). "
         "No bahar is best everywhere. The choice depends on your monsoon, summer water, soil, bacterial blight (telya) history and market window. "
         "ICAR-NRCP's FAQ prefers Hasta for orchards that have had blight or other diseases for two to three years, and Mrig where summer irrigation is not assured, and it notes trade-offs in quality, profit and market. "
         "Rest and water-stress lengths depend on soil and the tree, and the ICAR-NRCP documents give different figures for different purposes, so this page compares them side by side instead of giving one schedule. "
         "Water stress is not a fixed number of days: watch the tree and stop before roots or twigs die. Chemical defoliants must follow the current registered label.")

SECTIONS = [
("what", "What a bahar is and why you choose one", """
<p>Bahar is the Hindi word for a flowering season. A pomegranate planted in a warm place with water keeps producing shoots, flowers and fruit through the year. That gives uneven picking, heavy pest and disease pressure, and a tired tree. ICAR-NRCP therefore advises one synchronised crop a year, with a rest after harvest.</p>
<p>Bahar choice is also a disease decision. If fruit is growing when monsoon rain and humidity arrive, bacterial blight spreads in splashed water; if fruit grows in a dry post-monsoon winter, it stays cleaner. But a dry-weather bahar has its own risks (heat, cracking, sunburn) and its own market, so it is a trade-off, not a rule.</p>"""),
("table", "Ambe, Mrig and Hasta: timing, harvest and qualifications", """
<p>Windows below are typical, not fixed. They shift with district, monsoon onset and withdrawal, and the stress and rest you give. Treat the "suited to" column as places where the bahar has been described, not as a state-wide recommendation.</p>
""" + table(["Bahar", "Flowering", "Harvest", "Where sources describe it", "What to watch"], [
    ["Ambe (Ambia)", "January to February", "June to August", "Places with assured irrigation through hot April and May and a low-rain belt, for example parts of western Maharashtra, Karnataka, Telangana, Andhra Pradesh, Tamil Nadu and Madhya Pradesh " + ev("official", "(NHB DPR p. 7; ICAR-NRCP IDIPM 2023)"), "Fruit grows into the pre-monsoon and monsoon. Higher blight and anthracnose risk if the monsoon comes early. Needs reliable summer water."],
    ["Mrig", "June to July (July to August where the monsoon is late)", "November to January (to February in Gujarat and arid zones)", "Limited-water orchards where the monsoon starts in June: parts of Rajasthan, Kutch, Banaskantha, Bhavnagar, Surendranagar, Rajkot and dry pockets of Maharashtra and Karnataka " + ev("official", "(ICAR-CIAH 2018 p. 13)"), "Saves summer water and gives winter colour in dry belts. Where rainfall is high and blight is present, the monsoon meets flowering and early fruit, with blight, fruit rot and fruit-piercing moth risk."],
    ["Hasta", "September to October", "February to April (export peak January to April)", "Where the monsoon withdraws by September and winter is mild, with assured irrigation into early summer; described for blight-affected orchards in Maharashtra and Karnataka, parts of Gujarat and Andhra Pradesh and Telangana " + ev("official", "(ICAR-NRCP FAQ 2018; NHB DPR p. 7)"), "Erratic September to October rain can disturb stress and defoliation. February to April heat raises sunburn and cracking. Market price depends on arrivals in that window."],
    ["Cold belt (Himachal Pradesh, Jammu and Kashmir)", "April to May (natural spring flush after winter dormancy)", "August to October", "Temperate and sub-temperate belts " + ev("official", "(NHB DPR)"), "One natural crop; winter dormancy replaces artificial stress. Spring frost and hail are the risks."],
]) + "<p>Prices change daily with grade, variety and arrivals, so check live mandi rates on Agmarknet and e-NAM. We do not print seasonal price averages.</p>"),
("choose", "How to choose your bahar: questions to answer first", """
<p>There is no single best bahar for a state or a district. Work through these questions for your own orchard, and talk to your KVK or ICAR-NRCP before changing a large block.</p>
""" + table(["Question", "Why it matters", "Leaning (not a rule)"], [
    ["Where exactly is the orchard, and when does your monsoon arrive and withdraw?", "Fruit should fill in dry weather. Count back from your own normal withdrawal date, not a neighbouring district's.", "Late withdrawal pushes the safe fruit-filling window later."],
    ["Has bacterial blight (telya) been in the orchard, and how bad?", "ICAR-NRCP's FAQ says Hasta is preferred for orchards with blight or other diseases for at least 2 to 3 years. For Mrig and late-Mrig orchards that still face blight, a separate community protocol exists (below).", "Blight history points away from a bahar whose fruit grows in rain."],
    ["Is summer irrigation assured, and how good is the water?", "ICAR-NRCP's FAQ prefers Mrig where irrigation is not assured. Ambe fruit grows through April and May and needs water.", "Weak summer water points away from Ambe."],
    ["What is the soil texture and drainage?", "Light soils need a shorter stress and root death comes quickly; deep black soil holds water and needs longer. Poor drainage adds wilt and collar risk.", "Do not copy another farm's stress length."],
    ["What harvest window and market do you expect?", "The FAQ notes profitability and quality trade-offs and changing market conditions between bahars. Check current mandi rates, not old averages.", "Do not choose on one season's price."],
    ["How old and vigorous is the orchard?", "ICAR-NRCP says not to force a bahar before 18 to 24 months from planting. Weak or overloaded trees recover slowly after stress.", "Young or weak trees need a gentler programme."],
]) + "<p>Switching bahar is done by timing the rest and the stress one season ahead, not overnight. ICAR-NRCP suggests doing it carefully where blight is present.</p>"),
("timeline", "Rest and stress: what the sources say, side by side", """
<p>These are different documents written for different purposes. They are not merged into one schedule, and no average is offered. Where they differ, the difference is shown.</p>
""" + table(["Source and scope", "Rest after harvest", "Water stress", "Other points"], [
    ["ICAR-NRCP, Frequently Asked Questions (2018), Q18. General crop regulation " + ev("official"), "2 to 3 months", "About 1 month in light soil and 1.5 to 2 months in heavy or black soils", "Q18 is also the source for the chemical defoliation figures discussed below. (Q numbers are as given in the owner's brief; we have not re-opened the PDF.)"],
    ["ICAR-NRCP, IDIPM schedule (2023), as recorded in our research file. General programme " + ev("official"), "60 to 90 days; up to 4 months where blight is present", "30 to 45 days on light sandy loam; 60 to 90 days on deep black soil (and up to 3 to 4 months, as recorded)", "The research file attributes the stress figures to both the IDIPM and the FAQ, but they do not match FAQ Q18 above. We show both and do not decide between them. See BATCH1_SOURCE_CONFLICTS."],
    ["ICAR-NRCP, Six-Steps for bacterial blight (2026). <b>Special protocol</b> for Mrig and late-Mrig orchards facing blight losses, where farmers in the locality follow it together " + ev("official"), "Post-harvest pruning and rest-period nutrition and protection (see the source)", "Irrigation is stopped from mid or end March until complete natural defoliation, then bare stems are kept dry in sun for 15 to 20 days. If 1 to 2 cm of twig tip begins to dry, irrigation is restarted at once.", "Not a general bahar schedule. Scope is limited to those orchards and needs community-wide follow-through. Details on the <a href='/bacterial-blight/'>blight page</a>."],
    ["ICAR-CIAH, Technical Bulletin 65 (2018). Hot-arid regional practice, as recorded in our research file " + ev("extension"), "Prune dead and criss-cross shoots after harvest; keep 3 to 5 main stems", "Stress in May to June, about 50 to 60 days, to induce Mrig or late-Mrig flowering in August to September in arid sandy soils", "Regional technology for Bikaner-type conditions. We have not re-opened the bulletin to confirm the page."],
]) + callout("warn", "Water stress is not a fixed number of days", "Soil texture, tree condition, rainfall, water availability, variety, bahar and local advisory all change how long a tree can be stressed. Watch the response: leaf yellowing and drop is the aim, but root death or severe twig drying means you have gone too far. Restart irrigation in light steps. Never flood a stressed tree, which can cause bud drop and bark splitting.")),
("sixstep", "If you take Mrig and have blight: the separate Six-Steps pathway", """
<p>ICAR-NRCP's 2026 Six-Steps document is a special protocol for farmers who take Mrig or late-Mrig crops and are losing fruit to bacterial blight. It asks the farmers of a locality to follow it together. As described in our research file and the owner's brief, it covers post-harvest pruning, rest-period nutrition and protection, stopping irrigation until natural defoliation, 15 to 20 days of bare-stem exposure and a restart trigger of 1 to 2 cm of twig tip drying.</p>
<p>It is not a recipe for every orchard. If blight has been in your orchard for two to three years, the FAQ's advice is to consider Hasta instead. Read the full <a href="/bacterial-blight/">blight guide</a> and the original document before using any part of it, and take local expert advice for the pruning, pastes and sprays it names.</p>"""),
("pgr", "Defoliation chemicals, hormones and label safety", """
<p>Some orchards use a chemical (a plant growth regulator) to finish leaf drop at the end of stress. This is regulated: the product, crop, dose and pre-harvest interval must match the current registered label.</p>
""" + chem_note("No rate is published on this page. Institutional documents give different figures for the defoliant, for different formulations and stress conditions, and its current registration and intended use are unverified. Before any use, confirm the current registration for pomegranate, the intended use, dose and pre-harvest interval on the label, and take local KVK or university advice. If you cannot confirm all of that, do not use it.") + """
""" + table(["Source", "What it covers", "Status"], [
    ["ICAR-NRCP FAQ (2018), Q18 " + ev("official"), "A defoliant dose that depends on how much stress has been achieved and how many leaves have fallen.", "Historical institutional statement. Rate withheld."],
    ["ICAR-NRCP IDIPM (2023) " + ev("official"), "A different defoliant dose; a CIB&RC list read on 30 September 2026 showed a pomegranate entry with a long pre-harvest interval " + ev("unverified", "(current status not re-checked)") + ".", "Differs from the FAQ. Do not average them. Rate withheld."],
    ["ICAR-NRCP bimonthly advisory, Dec 2023 to Jan 2024 " + ev("official"), "Separate formulations and rates for different stress conditions, reported by the independent reviewer.", "Not summarised here. Not yet compared line by line."],
]) + """
<p>Because the three documents disagree and registration is unresolved, picking one figure would be a guess. The exact figures are kept in the internal remarks file for the reviewer, not on this public page.</p>
<p>Other growth regulators (NAA, GA<sub>3</sub>, chlormequat, nitrobenzene, hydrogen cyanamide, forchlorfenuron, 6-BA and similar) had no pomegranate label in the CIB&RC list as read in our research file. ICAR-NRCP's FAQ mentions 2,4-D for fruit drop. <b>A published mention is not permission to use a product.</b> Off-label use can be an offence under the Insecticides Act, 1968, and can lead to rejection of export lots. Paclobutrazol appears on the list for regulatory status only; the research file does not recommend it.</p>"""),
("flowers", "Flowers, flower drop and fruit drop are different problems", """
<p>Pomegranate carries three flower types (Kumar et al., 2019 """ + ev("trial") + """; ICAR-NRCP FAQ """ + ev("official") + """): hermaphrodite (vase-shaped) flowers that can set fruit, male (bell-shaped) flowers that cannot, and intermediate flowers that are mostly sterile. The reported shares vary by cultivar and flush (hermaphrodite about 25 to 60%, male about 20 to 47% and higher in early flushes, intermediate about 14 to 24%). Seeing many fallen flowers is therefore expected.</p>
""" + table(["What you see", "Likely meaning", "What to check", "What not to assume"], [
    ["Many bell-shaped flowers falling soon after opening", "Natural male-flower drop", "Share of vase-shaped flowers on the tree. A very high male share can follow a weak rest, heavy nitrogen before flowering or stress during bud formation (ICAR-NRCP and MANAGE 2022 " + ev("official") + ")", "Do not respond with a hormone spray."],
    ["Vase-shaped flowers open but no fruit forms", "Failure of fertilisation or early abortion", "Weather at flowering (heat with dry air, continuous rain), pollinator activity, thrips damage to flowers", "Specific temperature or humidity cut-offs are not established for your orchard; boron or zinc shortage is suggested by some trial abstracts but needs a leaf test."],
    ["Small fruitlets fall after set", "Fruitlet drop", "Moisture swings, heavy crop load, fruit borer or fungal or bacterial injury, nutrition", "Different from flower drop, so do not treat them with the same fix."],
]) + """
<p>Honeybees help fruit set, so avoid broad-spectrum insecticides during peak bloom. ICAR-NRCP's recommended pest programme is covered on the <a href="/pomegranate-diseases/">disease and pest guide</a>.</p>"""),
("load", "Crop load after fruit set: two sources, two answers", """
<p>These are two separate recommendations for different ages and are shown separately. They are not combined into one target.</p>
""" + table(["Source", "Tree age", "Fruits per tree"], [
    ["ICAR-NRCP FAQ (2018) " + ev("official"), "Year 3", "40 to 60"],
    ["ICAR-NRCP FAQ (2018)", "Year 4", "60 to 80"],
    ["ICAR-NRCP FAQ (2018)", "Year 5", "80 to 100"],
    ["ICAR-NRCP FAQ (2018)", "Year 6 onwards", "100 to 150"],
    ["ICAR-NRCP bimonthly advisory for bearing orchards (Dec 2023 to Jan 2024) " + ev("official"), "2 to 4 years", "50 to 70"],
    ["ICAR-NRCP bimonthly advisory (Dec 2023 to Jan 2024)", "5 years and above", "80 to 100"],
]) + "<p>Match the number to your tree vigour, variety and market grade. An overloaded young tree gives small, poorly coloured fruit and a shorter life.</p>"),
("calendar", "Operating calendar: from harvest to harvest", """
<p>This is a sequence of stages, not calendar dates, because dates change with district, bahar, soil and weather. Durations come from the sources above and move with the variables in the fourth column.</p>
""" + table(["Stage", "Action and purpose", "Source", "What changes the timing", "Do not"], [
    ["1. After harvest", "Remove dead, diseased and crossing branches so the tree opens and sanitation starts.", ev("official", "(IDIPM 2023)"), "Harvest date, disease history", "Prune and handle trees when wet, or move tools between trees without cleaning."],
    ["2. Rest", "Light irrigation and rest-period nutrition so the tree rebuilds reserves.", ev("official", "(FAQ 2018; IDIPM 2023)"), "Soil, tree vigour, blight presence", "Skip or shorten the rest to chase an early crop."],
    ["3. Water stress", "Stop irrigation until leaves yellow and drop.", ev("official", "(FAQ 2018; IDIPM 2023)"), "Soil texture, rain, temperature, water availability", "Stress for a fixed number of days without watching roots and twigs."],
    ["4. Defoliation", "Leaf drop, natural or finished by a registered chemical per its label.", ev("official") + " " + ev("unverified", "(label status)"), "Stress achieved, label", "Use an unregistered growth regulator."],
    ["5. Light pruning and basal nutrition", "Tip shoots, apply manure and the basal share of fertilizer and bioformulations.", ev("official", "(Six-Steps 2026; IDIPM 2023)"), "Bahar, disease history", "Overdo nitrogen before flowering."],
    ["6. Irrigation restart", "A light first irrigation, then step up over days to the normal schedule.", ev("official", "(FAQ 2018; IDIPM 2023)"), "Soil, weather, tree response", "Flood a stressed tree."],
    ["7. Bud emergence and flowering", "Buds sprout after restart; flowering follows after some weeks.", ev("official", "(IDIPM 2023)"), "Temperature, restart date", "Spray broad-spectrum insecticide at peak bloom."],
    ["8. Fruit set and thinning", "Check set, thin to the crop load for tree age.", ev("official", "(FAQ 2018; advisory 2023-24)"), "Variety, age, vigour", "Leave an overload on a young tree."],
    ["9. Fruit development", "Even moisture, balanced nutrition, protection.", ev("official"), "Rain, soil, cultivar", "Let soil dry out and then irrigate heavily (cracking)."],
    ["10. Harvest", "Pick at maturity for your market and handle gently.", ev("official"), "Bahar, variety, weather, market", "Leave over-mature fruit on the tree."],
]) + "<p>Harvest typically falls about 180 to 230 days after defoliation for Bhagwa in the ICAR-NRCP programme as recorded in our research file.</p>"),
("risks", "Risks of getting bahar regulation wrong", """
""" + cards([
    ("Too long a stress", "Root death in light soils", "Withholding water too long in light soil kills roots. A sudden monsoon or irrigation restart then triggers a blight flare-up, and bare scaffolds can sunburn or split."),
    ("Too short a rest", "Weak flush, many male flowers", "Skipping the rest uses up reserves. The result is a weak flush, a high male-flower share, poor set and small fruit."),
    ("Wrong bahar for the weather", "Telya and fruit rot", "Fruit growing into heavy monsoon rain carries blight and fungal rot. Match the bahar to your rainfall and disease history."),
    ("Chemical shortcuts", "Residue and legal trouble", "Using products without a pomegranate label can mean rejection of export lots and an offence under the Insecticides Act. Check the label."),
])),
]

FAQ = [
    ("Which bahar is best for pomegranate in India?", "There is no single best bahar. ICAR-NRCP's FAQ prefers Hasta for orchards that have had bacterial blight or other diseases for at least 2 to 3 years, and Mrig where irrigation is not assured, and it notes profit, quality and market trade-offs. Your monsoon, water, soil and blight history decide."),
    ("When is Mrig bahar taken?", "Flowering is in June to July, and harvest runs from about November to January, or to February in Gujarat and arid zones."),
    ("When is Hasta bahar taken?", "Flowering is in September to October and harvest from February to April, with the export peak January to April."),
    ("How long should the rest period be?", "The ICAR-NRCP FAQ (2018) gives 2 to 3 months. The 2023 IDIPM schedule, as recorded in our research file, gives 60 to 90 days and up to 4 months where blight is present. Soil and tree condition affect it."),
    ("How long do I stop water for bahar?", "There is no fixed number. The FAQ gives about 1 month on light soil and 1.5 to 2 months on heavy or black soil; other ICAR-NRCP material gives 30 to 45 days on light soil and 60 to 90 days on deep black soil. Watch leaf drop and roots, and stop before roots or twigs die."),
    ("Is ethephon registered for pomegranate?", "We cannot say for today. A CIB&RC list read on 30 September 2026 in our research file showed a pomegranate label for ethephon 39% SL, and ICAR-NRCP documents give different dose figures. Check the current label for dose and pre-harvest interval."),
    ("At what age can I take the first bahar?", "Not before 18 to 24 months from planting, according to ICAR-NRCP. ICAR-CIAH suggests starting commercial fruiting from the third year."),
    ("Why are my flowers falling?", "Mostly because male flowers fall naturally. If many vase-shaped flowers fail, think of weather at flowering, pollinators, thrips and the rest period. Fruit that falls after setting is a different problem."),
    ("Can I take two crops a year?", "ICAR-NRCP advises one bahar a year with a rest. Continuous cropping exhausts reserves and can carry blight across seasons."),
    ("What if I have blight in Mrig?", "ICAR-NRCP has a separate community protocol for Mrig and late-Mrig orchards facing blight loss, and its FAQ prefers Hasta where blight has persisted. See the blight guide and take local advice."),
]
PAS = ["ambe bahar", "mrig bahar", "hasta bahar", "pomegranate bahar treatment", "bahar kaise le", "pomegranate flowering time", "pomegranate defoliation", "pomegranate rest period", "anar bahar niyojan"]
RELATED = [("/bacterial-blight/", "Bacterial blight (telya)", "Why bahar choice protects the orchard."), ("/pomegranate-irrigation/", "Irrigation guide", "Water by age and bahar."), ("/pomegranate-fertilizer/", "Fertilizer guide", "Basal dose at the end of rest.")]
SOURCES = [
    S.with_locator(S.FAQ, "Q15 to Q19 (bahar, rest, stress, defoliation), as cited in the owner's brief"),
    S.with_locator(S.IDIPM, "pp. 1 to 2, as recorded in our research file"),
    S.SIXSTEP,
    S.with_locator(S.ADVISORY, "crop load"),
    S.with_locator(S.MANAGE, "pp. 31 to 33"),
    S.with_locator(S.CIAH, "p. 13"),
    S.NHB_DPR,
    S.with_locator(S.KUMAR, "pp. 151 to 154 (flower types)"),
    S.PPQS_PGR,
]
