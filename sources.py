"""Shared structured source entries. URLs are the ones listed in docs/research-run-*.md or in the owner's batch briefs.
Reachability could not be tested from the build workspace (outbound web is allow-listed); see BATCH1_QA_REPORT.md."""
FAQ = {"label": "ICAR-NRCP (2018). Frequently Asked Questions on Pomegranate", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/FAQ-English.pdf", "type": "official"}
MANAGE = {"label": "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices", "url": "https://www.manage.gov.in/publications/eBooks/Hightech%20Pomegranate%20Production%20Practices.pdf", "type": "official"}
IDIPM = {"label": "ICAR-NRCP (2023). Integrated Disease and Insect Pest Management (IDIPM) schedule", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/146.pdf", "type": "official"}
SIXSTEP = {"label": "ICAR-NRCP (2026). Six-Steps to Manage Bacterial Blight Disease in Pomegranate", "url": "https://nrcpomegranate.in/wp-content/uploads/2026/02/57.-Six-step-bacterial-blight-management.pdf", "type": "official", "note": "only for Mrig and late-Mrig orchards facing blight loss, taken up by the community"}
ADVISORY = {"label": "ICAR-NRCP. Bimonthly Advisory for Bearing Pomegranate Orchards, Dec 2023 to Jan 2024", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/147.pdf", "type": "official", "locator": "PDF pp. 3 to 4 (boric acid, sections II.B.I and II.B.II); PDF p. 3 (gypsum and magnesium sulphate); crop load as cited on the page", "note": "PDF page numbering from independent review"}
CIAH = {"label": "ICAR-CIAH Bikaner (2018). Production Technology of Pomegranate in Arid Region, Technical Bulletin 65", "url": "https://www.icar-ciah.org/include/pdf/technical_bulletin/2018/pomegranate.pdf", "type": "official"}
NHB_DPR = {"label": "NHB. Pomegranate model project report (DPR)", "url": "https://www.nhb.gov.in/NHBDPR/Pomegranate_DPR.pdf", "type": "extension", "locator": "p. 7"}
NHB_GUIDE = {"label": "NHB. Pomegranate crop guide", "url": "https://nhb.gov.in/report_files/pomegranate/POMEGRANATE.htm", "type": "extension"}
KUMAR = {"label": "Kumar et al. (2019). Flower regulation in pomegranate: a review. Fruits 74(4):151 to 160", "url": "https://revues.cirad.fr/index.php/fruits/article/download/37309/37299/44448", "type": "trial"}
FAO29 = {"label": "FAO (1985). Water Quality for Agriculture, Irrigation and Drainage Paper 29", "url": "https://www.fao.org/4/t0234e/t0234e01.htm", "type": "official", "locator": "Table 1"}
BIS = {"label": "BIS (2019). IS 11624:2019 Guidelines for quality of irrigation water (copy hosted by ICAR-CSSRI)", "url": "https://cssri.res.in/PSSU/Publications/AICRP/11.%20File%205-BIS%20Guidelines%2011624%20%202019.pdf", "type": "official", "locator": "Tables 1 to 5, 7 (as recorded in our research file)"}
MORWAL = {"label": "Morwal et al. (2020). J. Krishi Vigyan 9(1):270 to 276 (Barmer saline-water survey)", "url": "https://iskv.in/wp-content/themes/iskv/volume-pdfs/b6062e6798281b35fa28998b1a403e34pages_280-286.pdf", "type": "survey"}
MESHRAM = {"label": "Meshram et al. (2016). Indian J. Agric. Sci. 86(2):192 to 196 (mulch and drip scheduling, Solapur)", "url": "https://epubs.icar.org.in/index.php/IJAgS/article/download/55942/23504/138912", "type": "trial"}
MARATHE = {"label": "Marathe et al. (2018). Irrigation frequencies under light-textured soils (abstract only)", "url": "https://www.researchgate.net/publication/323641370_Nutrient_uptake_growth_and_yield_of_pomegranate_as_influenced_by_irrigation_frequencies_under_light_textured_soils", "type": "trial", "note": "abstract only"}
PPQS_PGR = {"label": "CIB&RC / PPQS. Major uses of pesticides: plant growth regulators, as on 30.09.2026 (as read in our research file)", "url": "https://ppqs.gov.in/sites/default/files/5.%20PGR%20MUP%20as%20on%2030.09.2026.pdf", "type": "unverified", "note": "dated list; current status must be re-checked"}
def with_locator(src, loc=None, **kw):
    d = dict(src)
    if loc:
        d["locator"] = loc
    d.update(kw)
    return d

# ---- Batch 2 additions (URLs from docs/research-run-b.md) ----
WILT = {"label": "ICAR-NRCP (2026). Wilt Disease Management", "url": "https://nrcpomegranate.in/wp-content/uploads/2026/02/59.-Wilt-Disease-Management.pdf", "type": "official", "locator": "PDF pp. 1 to 2 (differential diagnosis); PDF p. 6, item 10 (more than 25% dry branches or completely dead plants); PDF p. 7, item 13 (more than 25% canopy loss, preferably)", "note": "PDF page numbering (seven-page PDF). Item 10 is on PDF p. 6 and item 13 on PDF p. 7, corrected after the independent Round 3 review of 1 Dec 2026; items 6, 10 and 13 wording also confirmed by a text read that carries no page markers"}
MESTA = {"label": "Mesta et al. (2022). The Pharma Innovation Journal 11(5):2495 to 2499 (UHS Bagalkot wilt modules)", "url": "https://www.thepharmajournal.com/archives/2022/vol11issue5/PartAD/11-5-50-541.pdf", "type": "trial", "note": "one trial, one location, 2020 to 2021"}
NAVYASHREE = {"label": "Navyashree et al. (2022). The Pharma Innovation Journal 11(4)", "url": "https://www.thepharmajournal.com/archives/?year=2022&vol=11&issue=4&ArticleId=12314", "type": "trial"}
RADHIKA = {"label": "Radhika et al. (2022). The Pharma Innovation Journal 11(12)", "url": "https://www.thepharmajournal.com/archives/?year=2022&vol=11&issue=12&ArticleId=17769", "type": "trial"}
GOLAKIYA = {"label": "Golakiya et al. (2026). Indian J. Arid Hort. 8(1):56 to 60 (Gujarat anthracnose and fungicide trial)", "url": "https://epubs.icar.org.in/index.php/IJAH/article/download/180031/66537/533092", "type": "trial", "note": "one location, 2018 to 2020"}
PAVHANE = {"label": "Pavhane et al. (2022). The Pharma Innovation Journal 11(1):124 to 128", "url": "https://www.thepharmajournal.com/archives/?year=2022&vol=11&issue=1&ArticleId=11280", "type": "trial", "note": "abstract only"}
DPPQS = {"label": "DPPQ&S and NIPHM (2014). AESA IPM, Pomegranate", "url": "https://ppqs.gov.in/sites/default/files/pomegranate.pdf", "type": "official"}
PIERCING = {"label": "ICAR-NRCP (2021). Fruit piercing moth advisory, August 2021", "url": "https://nrcpomegranate.in/wp-content/uploads/2026/02/44.-Fruit-piercing-moth-Advisory-August-2021.pdf", "type": "official"}
CIBRC_FUNG = {"label": "CIB&RC / PPQS. Fungicides: major uses of pesticides, as on 30.09.2026 (as read in our research file)", "url": "https://ppqs.gov.in/sites/default/files/Fungicide%20MUP%20%20as%20on%2030.09.2026.pdf", "type": "unverified", "note": "dated list; current status must be re-checked"}
CIBRC_INSECT = {"label": "CIB&RC / PPQS. Insecticides: major uses of pesticides, as on 30.09.2026 (as read in our research file)", "url": "https://ppqs.gov.in/sites/default/files/MUP%20%28insecticide%29%20%2030.09.2026.pdf", "type": "unverified", "note": "dated list; current status must be re-checked"}
NRAA = {"label": "NRAA and PMFBY (2022). Compendium (hail and frost)", "url": "https://pmfby.gov.in/compendium/General/1_2_3_merged.pdf", "type": "official"}
CIBRC_BAN = {"label": "CIB&RC. List of pesticides banned, refused registration and restricted in use, 31 July 2026 (as read in our research file)", "type": "unverified", "note": "no link recorded; find the live list on the CIB&RC website"}
CVUA = {"label": "CVUA Stuttgart (2026). Pomegranates in Focus, update 2022 to 2024 (as read in our research file)", "type": "survey", "note": "German residue monitoring, not an Indian regulatory limit"}
