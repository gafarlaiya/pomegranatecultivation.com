from article import table, callout, steps, checks, cards

PATH = "/pomegranate-varieties/"
KICKER = "Planting guide"
H1 = "Pomegranate Varieties in India: Bhagwa, Ganesh, Arakta, Solapur Lal and More, Compared"
TITLE = "Pomegranate Varieties in India: Bhagwa, Ganesh, Arakta"
DESC = "Compare Indian pomegranate varieties by colour, seed hardness, maturity days, yield and region, and how to buy disease-free tissue-culture plants."
IMG = ("pomegranate-fruit-cluster-orchard-farm-photo-2", "Red pomegranate fruits hanging on an orchard tree", "Fruit in an orchard. Photo: Gujarat Bio Organics farm visit.")
IMG_WH = (774, 1032)
QUICK = ("Bhagwa, released by MPKV Rahuri in 2003-04, covers over 80% of India's pomegranate area because of its glossy saffron-red rind, dark red soft-seeded arils and export keeping quality, though it takes 170 to 180 days to mature and is susceptible to bacterial blight and wilt. "
         "Other choices include Phule Bhagwa Super, Ganesh, Phule Arakta, Mridula, Ruby, Solapur Lal, Jalore Seedless and Dholka. No commercial variety is resistant to blight or wilt, so the material you plant matters more than a variety claim. "
         "For new orchards, ICAR-NRCP recommends certified bio-hardened tissue-culture plants from a DBT NCS-TCP accredited facility rather than uncertified air-layers.")

SECTIONS = [
("how", "How to choose a variety", """
<p>Pick the variety for three reasons: your market, your climate and your disease risk. An export-grade colour and soft seed matter if you sell to a pack-house. A short-duration variety may suit places with a short dry window. Dry heat and uneven moisture crack some types more than others. And because blight and wilt can reach any variety, buying clean plants and managing the orchard comes first.</p>
<p>Fruit development days below are counted from flowering or defoliation to harvest, following the MANAGE and ICAR-NRCP book (2022). NHB's general guideline is 120 to 130 days from fruit set.</p>"""),
("table", "Commercial and released varieties compared", """
""" + table(["Variety", "Released by", "Rind and aril", "Seed", "Days to harvest", "Yield and fruit weight", "Notes", "Suited regions"], [
    ["Bhagwa", "MPKV Rahuri, 2003-04", "Glossy saffron-red rind; dark red arils", "Soft", "170 to 180", "25 to 30 kg per tree (30 to 40 on drip); 250 to 350 g", "Export standard; susceptible to blight and wilt; less cracking than Ganesh", "MH, KA, GJ, RJ, AP, TS, MP, TN"],
    ["Phule Bhagwa Super", "MPKV Rahuri, 2013", "Bright saffron-red; dark red arils", "Soft", "165 to 170", "28 to 33 kg per tree", "About two weeks earlier than Bhagwa; susceptible to blight and wilt", "MH, KA, GJ"],
    ["Ganesh (GBG-1)", "MPKV Rahuri", "Yellowish with red tinge; light pink arils", "Soft", "150 to 155", "28 to 33 kg per tree; large", "Domestic; susceptible to blight and cracking; declining against Bhagwa", "MH, GJ, KA"],
    ["G-137", "MPKV Rahuri, 1984", "Yellowish-pink; deep pink arils", "Soft", "145 to 150", "25 to 30 kg; large", "Susceptible to blight", "MH, HP, North India"],
    ["Mridula", "MPKV Rahuri, 1994", "Dark red rind; blood-red arils", "Very soft", "135 to 140", "21 to 26 kg; about 250 g", "Moderate keeping quality; less cracking", "MH, KA, AP"],
    ["Phule Arakta", "MPKV Rahuri, 2003", "Deep red glossy; dark red arils", "Very soft", "135 to 140", "21 to 26 kg; medium", "Good keeping quality", "MH, KA, AP"],
    ["Ruby", "ICAR-IIHR Bengaluru, 1997", "Red rind; dark red arils", "Soft", "170 to 175", "23 to 28 kg; about 270 g", "Susceptible to blight", "KA, TN, AP, MH"],
    ["Solapur Lal", "ICAR-NRCP Solapur, 2017", "Red rind; dark red arils", "Medium-hard", "160 to 165", "30 to 36 kg (23 to 27 t/ha)", "Rich in iron, zinc and anthocyanin; not resistant to blight or wilt", "Semi-arid MH, KA, GJ, RJ"],
    ["Jalore Seedless", "ICAR-CAZRI Jodhpur", "Yellowish-red; light pink arils", "Medium-soft", "143 to 148", "24 to 28 kg; large", "Least fruit cracking in the arid zone (CIAH)", "Arid RJ, Kutch, North Gujarat"],
    ["Dholka", "Local selection, Gujarat", "Greenish-white with red blush; light pink arils", "Medium-soft", "150 to 160", "32 to 36 kg; large", "Tolerates arid heat; cracks under moisture swings", "GJ (Dholka, Kutch, Banaskantha)"],
    ["Jyoti (GKVK-1)", "UAS Bengaluru, 1985", "Yellowish-red; light pink arils", "Soft", "155 to 167", "30 to 35 kg", "Susceptible to blight", "KA, AP"],
    ["Co-1, Yercaud-1", "TNAU", "Purple-red (Co-1); pink arils (Yercaud-1)", "Soft (Co-1); sources conflict for Yercaud-1", "140 to 150 (Co-1); 130 to 140 (Yercaud-1)", "Yield not verified for Co-1; 26 to 32 kg for Yercaud-1", "Suited to Tamil Nadu dry tracts and mid-elevation hills", "TN"],
    ["Kandhari, Kabul", "Mid-hills selections, HP and J&K", "Deep red; blood-red or pink arils", "Hard (Kandhari)", "150 to 165", "about 20 to 25 kg", "Cold hardy; deciduous in the hills", "HP, J&K, UK"],
    ["Anardana types: Amlidana, Goma Khatta, Solapur Anardana, Phule Anardana", "IIHR, CIAH, NRCP, MPKV", "Sour processing types, acidity 4.8 to 7.3%", "Hard", "145 to 155 (Solapur Anardana)", "28 to 34 kg (Solapur Anardana)", "For dried anardana, not table fruit", "RJ, GJ, HP, J&K"],
]) + "<p>Yields are as printed by the institutions for good management and vary widely with soil, water and care. The Wonderful variety from the USA has hard seeds, high acidity, flowers poorly in hot arid India and is highly susceptible to bacterial blight, according to ICAR-NRCP.</p>"),
("material", "Tissue-culture plants, air-layers and cuttings", """
<p>Air-layers (gootee) and hardwood cuttings are cheap and traditional, but they carry a high risk of passing on latent bacterial blight, Ceratocystis wilt and root-knot nematodes from the mother orchard. ICAR-NRCP recommends bio-hardened tissue-culture plants for new orchards, especially in virgin areas, because they are indexed free of blight, wilt and nematodes and grow uniformly. The institution also refutes the myths that tissue-culture plants are more blight-prone, have a thinner rind or are rejected for export.</p>
<p>To check a nursery, buy only from a DBT-recognised tissue-culture production facility accredited under NCS-TCP, ask for the Accredited Test Laboratory virus and pathogen-free certificate and the barcode or QR label on the crate or tag, and verify the facility and batch on ncstcp.dbt.gov.in. Never use basal suckers from bearing trees as planting material.</p>"""),
("age", "Bearing age and orchard life", """
<p>Trees begin bearing at about 18 to 24 months, and a commercial bahar comes from year 2 to 3. ICAR-CIAH advises starting fruit from the third year. The economic life is 15 to 20 years when wilt is managed, and the NHB model uses 15 years. Fruit takes 120 to 180 days from set or defoliation to harvest depending on variety and place.</p>"""),
("climate", "Climate and soil fit", """
<p>Pomegranate grows best in semi-arid to arid climate up to about 500 m, with hot dry summers during fruit growth and cool winters. Optimum rainfall is 500 to 800 mm, and above 1,000 mm or a long humid monsoon brings severe blight and fruit spots. Optimum soil pH is 6.5 to 7.0 and plants tolerate up to pH 8.5. Dry air at maturity gives deeper colour and sugar. Cold-hardy types such as Kandhari tolerate -11 to -12 degrees Celsius when dormant. Dry hot wind (loo) in Rajasthan and Gujarat desiccates flowers, so windbreaks are advised. See the <a href="/pomegranate-irrigation/">irrigation guide</a> for salty water and the <a href="/fruit-cracking/">fruit cracking guide</a> for splitting-prone types.</p>"""),
("steps", "Before you order plants", """
""" + steps([
    ("Match the market", "Ask your buyer or pack-house which colour and size earn a premium in your area."),
    ("Match the weather", "Choose a bahar and a variety pair that put fruit growth in dry months. See the bahar guide."),
    ("Check the nursery", "Verify NCS-TCP accreditation, the pathogen-free certificate and the batch label."),
    ("Plan spacing and pits", "Decide spacing and pit size before ordering the number of plants. See the spacing guide."),
]) ),
]

FAQ = [
    ("Which pomegranate variety is best in India?", "Bhagwa covers over 80% of the area for its colour, soft seeds and keeping quality, but it is susceptible to blight and wilt. Choose by market, climate and disease risk."),
    ("What is the difference between Bhagwa and Ganesh?", "Bhagwa has a saffron-red rind and dark red arils and takes 170 to 180 days. Ganesh has a yellowish rind with a red tinge and light pink arils and takes 150 to 155 days. Ganesh cracks and blights more easily."),
    ("Which variety has the least cracking?", "ICAR-CIAH reports Jalore Seedless has the least fruit cracking in the arid zone. Bhagwa has moderate tolerance under uniform drip."),
    ("Which variety suits Gujarat?", "Bhagwa, Dholka and Jalore Seedless are listed for Gujarat, with Solapur Lal for semi-arid parts. Check the local KVK for your district."),
    ("Are any pomegranate varieties resistant to blight or wilt?", "No commercial variety in India is resistant, according to ICAR-NRCP."),
    ("Which variety is used for anardana?", "Sour types such as Amlidana, Goma Khatta, Solapur Anardana and Phule Anardana."),
    ("How do I know a tissue-culture plant is genuine?", "Buy from a DBT NCS-TCP accredited facility, ask for the pathogen-free certificate and barcode label, and check the batch on ncstcp.dbt.gov.in."),
    ("At what age does pomegranate start bearing?", "Initial bearing is at 18 to 24 months, with commercial bahar from year 2 to 3."),
]
PAS = ["bhagwa pomegranate", "pomegranate varieties india", "anar ki kisme", "ganesh pomegranate", "phule arakta", "solapur lal pomegranate", "best pomegranate for gujarat", "tissue culture pomegranate plants"]
RELATED = [("/pomegranate-spacing/", "Spacing and plants per acre", "Layout and pit size."), ("/pomegranate-bahar/", "Bahar guide", "Matching variety and season."), ("/bacterial-blight/", "Bacterial blight", "The risk for every variety.")]
SOURCES = [
    "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices, Ch. 3 Tables 1 and 2, pp. 11 to 15.",
    "ICAR-CIAH Bikaner (2018). Pomegranate, Technical Bulletin No. 65, Table 1.",
    "TNAU Agritech Portal. Horticulture, Lecture 17.",
    "ICAR-NRCP. Frequently Asked Questions on Pomegranate (2018); ICAR-NRCP Annual Report 2024.",
    "NHB. Pomegranate package, Sections 5.1 and 5.12.",
    "DBT. About NCS-TCP, ncstcp.dbt.gov.in.",
    "Kumar et al. (2019). Fruits 74(4):151 to 160.",
]
