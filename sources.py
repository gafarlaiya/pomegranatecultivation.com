"""Shared structured source entries. URLs are the ones listed in docs/research-run-*.md or in the owner's batch briefs.
Reachability could not be tested from the build workspace (outbound web is allow-listed); see BATCH1_QA_REPORT.md."""
FAQ = {"label": "ICAR-NRCP (2018). Frequently Asked Questions on Pomegranate", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/FAQ-English.pdf", "type": "official"}
MANAGE = {"label": "MANAGE and ICAR-NRCP (2022). High-tech Pomegranate Production Practices", "url": "https://www.manage.gov.in/publications/eBooks/Hightech%20Pomegranate%20Production%20Practices.pdf", "type": "official"}
IDIPM = {"label": "ICAR-NRCP (2023). Integrated Disease and Insect Pest Management (IDIPM) schedule", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/146.pdf", "type": "official"}
SIXSTEP = {"label": "ICAR-NRCP (2026). Six-Steps to Manage Bacterial Blight Disease in Pomegranate", "url": "https://nrcpomegranate.in/wp-content/uploads/2026/02/57.-Six-step-bacterial-blight-management.pdf", "type": "official", "note": "only for Mrig and late-Mrig orchards facing blight loss, taken up by the community"}
ADVISORY = {"label": "ICAR-NRCP. Bimonthly Advisory for Bearing Pomegranate Orchards, Dec 2023 to Jan 2024", "url": "https://nrcpomegranate.in/wp-content/uploads/2025/09/147.pdf", "type": "official"}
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
