#!/usr/bin/env python3
"""Generate research report from JSON results and fields.yaml."""
import json, yaml, glob, re
from pathlib import Path

RESULTS_DIR = Path(r"C:\Users\Arian\Downloads\ARCHY-votice-figurines\terracotta-votive-figurines-italy-migration-diffusion\results")
FIELDS_YAML = Path(r"C:\Users\Arian\Downloads\ARCHY-votice-figurines\terracotta-votive-figurines-italy-migration-diffusion\fields.yaml")
OUTLINE_YAML = Path(r"C:\Users\Arian\Downloads\ARCHY-votice-figurines\terracotta-votive-figurines-italy-migration-diffusion\outline.yaml")
OUTPUT_MD = Path(r"C:\Users\Arian\Downloads\ARCHY-votice-figurines\terracotta-votive-figurines-italy-migration-diffusion\report.md")

with open(FIELDS_YAML, 'r', encoding='utf-8') as f:
    fields_data = yaml.safe_load(f)
with open(OUTLINE_YAML, 'r', encoding='utf-8') as f:
    outline_data = yaml.safe_load(f)

category_fields = {}
for cat in fields_data.get('field_categories', []):
    category_fields[cat['name']] = [f['name'] for f in cat.get('fields', [])]

def norm(s):
    return re.sub(r'[^a-z0-9]+', '', s.lower())

# Load all results, keyed by normalized filename stem
results_by_file = {}
for jf in glob.glob(str(RESULTS_DIR / "*.json")):
    stem = Path(jf).stem
    with open(jf, 'r', encoding='utf-8') as f:
        results_by_file[norm(stem)] = json.load(f)

# Build explicit mapping: outline item name -> normalized file stem
ITEM_TO_FILE = {
    "Veii Portonaccio Sanctuary Votive Figurines": "Veii_Portonaccio_Sanctuary_Votive_Figurines",
    "Caere Sant'Antonio Sanctuary Votive Figurines": "Caere_Sant_Antonio_Sanctuary_Votive_Figurines",
    "Poggio Civitate (Murlo) Votive Deposits": "Poggio_Civitate_Murlo_Votive_Deposits",
    "Satricum (Lavinium) Sanctuary of Mater Matuta Votive Figurines": "Satricum_Lavinium_Mater_Matuta_Sanctuary_Votive_Figurines",
    "Francavilla Marittima Timpone della Motta Terracottas": "Francavilla_Marittima_Timpone_della_Motta_Terracottas",
    "Locri Epizephyrii Mannella and Persephone Sanctuaries Figurines": "Locri_Epizephyrii_Mannella_and_Persephone_Sanctuaries_Figurines",
    "Paestum (Poseidonia) Heraion and Athenaion Votive Terracottas": "Paestum_Poseidonia_Heraion_Athenaion_Votive_Terracottas",
    "Metaponto Sanctuary of Hera Figurines": "Metaponto_Sanctuary_of_Hera_Figurines",
    "Pontecagnano Etruscan-Campanian Sanctuary Votive Deposits": "Pontecagnano_Etruscan_Campanian_Sanctuary_Votive_Deposits",
    "Vetulonia Dupljaja and Other Deposits Terracottas": "Vetulonia_Dupljaja_and_Other_Deposits_Terracottas",
    "Falerii Veteres (Civita Castellana) Juno Curitis Sanctuary Figurines": "Falerii_Veteres_Civita_Castellana_Juno_Curitis_Sanctuary_Figurines",
    "Tarquinia Ara della Regina and Other Sanctuaries Votive Terracottas": "Tarquinia_Ara_della_Regina_and_Other_Sanctuaries_Votive_Terracottas",
    "Capua (Santa Maria Capua Vetere) Fondo Patturelli Votives": "Capua_Santa_Maria_Capua_Vetere_Fondo_Patturelli_Votives",
    "Roselle (Rusellae) Urban Sanctuary Votive Figurines": "Roselle_Rusellae_Urban_Sanctuary_Votive_Figurines",
    "Daunia Indigenous Sanctuaries (Monte Saraceno, Ordona) Terracottas": "Daunia_Indigenous_Sanctuaries_Monte_Saraceno_Ordona_Terracottas",
    "Himera Sanctuary of Athena Votive Terracottas": "Himera_Sanctuary_of_Athena_Votive_Terracottas",
    "Selinunte Malophoros Sanctuary Figurine Corpus": "Selinunte_Malophoros_Sanctuary_Figurine_Corpus",
    "Morgantina Sanctuaries of Demeter and Kore Votive Terracottas": "Morgantina_Sanctuaries_Demeter_Kore_Votive_Terracottas",
    "Corpus Vasorum Antiquorum (CVA) Italy Volumes - Figurines": "Corpus_Vasorum_Antiquorum_CVA_Italy_Volumes_Figurines",
    "LIMC Italia Supplements": "LIMC_Italia_Supplements",
    "M/OTHERING Database (Pedrucci, Fernandes & Cocozza 2025)": "Mothering_Database_Pedrucci_Fernandes_Cocozza_2025",
    "Hoffmann (2023) Between Deity and Dedicator": "Hoffmann_2023_Between_Deity_and_Dedicator",
    "Volsinii (Bolsena) Sanctuary of Turan Votive Figurines": "Volsinii_Bolsena_Sanctuary_Turan_Votive_Figurines",
    "Digital Corpus of Etruscan Votive Figurines (Pedrucci et al. 2024-2026)": "Digital_Corpus_Etruscan_Votive_Figurines_Pedrucci_etal_2024_2026",
    "Anatomical Votives in Central Italy Database (Martelli 2023)": "Anatomical_Votives_Central_Italy_Database_Martelli_2023",
    "Rider Figurines in Archaic Italy (Iozzo 2021)": "Rider_Figurines_Archaic_Italy_Iozzo_2021",
    "Kouros/Kore Figurines in Magna Graecia (Degrassi 2022)": "Kouros_Kore_Figurines_Magna_Graecia_Degrassi_2022",
    "Mold-Link Analysis Across Etruria and Latium GIS (Pedrucci & Kansa 2024)": "Mold_Link_Analysis_Etruria_Latium_GIS_Pedrucci_Kansa_2024",
    "Fabric Analysis NAA/Petrography Veii-Caere-Tarquinia (Gliozzo et al. 2020)": "Fabric_Analysis_NAA_Petrography_Veii_Caere_Tarquinia_Gliozzo_etal_2020",
    "Bell (2022) Archaeology of Etruscan Society - Votive Religion Chapters": "Bell_2022_Archaeology_Etruscan_Society_Votive_Religion_Chapters",
    "Winter (2024) Crafting Etruscan Identity: Coroplastic Production": "Winter_2024_Crafting_Etruscan_Identity_Coroplastic_Production",
    "Etruscan Studies Journal (2020-2026)": "Etruscan_Studies_Journal_2020_2026",
    "Papers of the British School at Rome (2020-2025)": "Papers_British_School_Rome_2020_2025",
    "Studi Etruschi Journal (2020-2024)": "Studi_Etruschi_Journal_2020_2024",
    "Archeologia Classica Journal (2019-2024)": "Archeologia_Classica_Journal_2019_2024",
    "Magna Grecia Journal (2020-2024)": "Magna_Grecia_Journal_2020_2024",
    "Rivista di Archeologia (2020-2024)": "Rivista_di_Archeologia_2020_2024",
    "Monumenti Antichi (2020-2023)": "Monumenti_Antichi_2020_2023",
    "Sicilia Archeologica (2019-2024)": "Sicilia_Archeologica_2019_2024",
    "MEFRA - Mélanges École française de Rome (2017-2023)": "MEFRA_Melanges_Ecole_francaise_Rome_2017_2023",
    "Atti della Accademia Nazionale dei Lincei (2019)": "Atti_Accademia_Nazionale_Lincei_2019",
    "Hesperia Supplements (2021)": "Hesperia_Supplements_2021",
    "Journal of Archaeological Science: Reports (2020-2025)": "Journal_Archaeological_Science_Reports_2020_2025",
    "Journal of Archaeological Method and Theory (2024)": "Journal_Archaeological_Method_Theory_2024",
    "Archaeometry (2020)": "Archaeometry_2020",
    "American Journal of Archaeology (2024)": "American_Journal_Archaeology_2024",
    "Notiziario Soprintendenza Archeologica Toscana (2021)": "Notiziario_Soprintendenza_Archeologica_Toscana_2021",
    "Annali Scuola Normale Superiore di Pisa (2016-2022)": "Annali_Scuola_Normale_Superiore_Pisa_2016_2022",
    "UT Austin Monographs - Institute of Classical Archaeology (2021)": "UT_Austin_Monographs_Institute_Classical_Archaeology_2021",
}

def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')

def should_skip(field_name, value, uncertain_list):
    if field_name in uncertain_list:
        return True
    if value is None or value == "":
        return True
    if isinstance(value, str) and '[uncertain]' in value:
        return True
    return False

def fmt(value, max_len=300):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, list):
        if not value:
            return ""
        if all(isinstance(v, dict) for v in value):
            return "\n" + "\n".join("  - " + " | ".join(f"{k}: {v}" for k, v in d.items()) for d in value)
        items = [str(v) for v in value]
        return ", ".join(items[:5]) + (f" ... (+{len(items)-5} more)" if len(items) > 5 else "")
    if isinstance(value, dict):
        return "\n" + "\n".join(f"  - {k}: {v}" for k, v in value.items())
    if isinstance(value, str) and len(value) > max_len:
        return value[:max_len] + "..."
    return str(value)

lines = []
lines.append(f"# Research Report: {outline_data.get('topic', '')}")
lines.append("")
lines.append(f"**Total Items Researched:** {len(ITEM_TO_FILE)} / {len(outline_data.get('items', []))}")
lines.append(f"**Date Generated:** 2026-11-23")
lines.append("")

# TOC
lines.append("## Table of Contents")
lines.append("")
for i, item in enumerate(outline_data.get('items', []), 1):
    name = item['name']
    anchor = slug(name)
    file_stem = ITEM_TO_FILE.get(name, "")
    data = results_by_file.get(norm(file_stem), None)
    if data:
        site = data.get('site_name', 'N/A')
        region = data.get('region', 'N/A')
        chrono = f"{data.get('chronology_start', '?')}-{data.get('chronology_end', '?')} BCE"
        cultural = data.get('cultural_affiliation', 'N/A')
        lines.append(f"{i}. [{name}](#{anchor}) — {site} | {region} | {chrono} | {cultural}")
    else:
        lines.append(f"{i}. [{name}](#{anchor}) — *No data*")
lines.append("")
lines.append("---")
lines.append("")

# Detailed sections
for i, item in enumerate(outline_data.get('items', []), 1):
    name = item['name']
    anchor = slug(name)
    file_stem = ITEM_TO_FILE.get(name, "")
    data = results_by_file.get(norm(file_stem), None)

    lines.append(f"## {i}. {name} {{#{anchor}}}")
    lines.append("")

    if not data:
        lines.append("*No data available for this item.*")
        lines.append("")
        lines.append("---")
        lines.append("")
        continue

    uncertain_list = data.get('uncertain', [])

    for cat_name, field_names in category_fields.items():
        cat_lines = []
        for fn in field_names:
            if fn in data and not should_skip(fn, data[fn], uncertain_list):
                formatted = fmt(data[fn])
                if formatted:
                    cat_lines.append(f"- **{fn}:** {formatted}")
        if cat_lines:
            lines.append(f"### {cat_name}")
            lines.append("")
            lines.extend(cat_lines)
            lines.append("")

    defined = set()
    for fns in category_fields.values():
        defined.update(fns)
    defined.add('uncertain')

    extra = []
    for k, v in data.items():
        if k not in defined and not k.startswith('_') and not should_skip(k, v, uncertain_list):
            formatted = fmt(v)
            if formatted:
                extra.append(f"- **{k}:** {formatted}")
    if extra:
        lines.append("### Other Information")
        lines.append("")
        lines.extend(extra)
        lines.append("")

    if uncertain_list:
        lines.append("### Uncertain Fields")
        lines.append("")
        for uf in uncertain_list:
            lines.append(f"- {uf}")
        lines.append("")

    lines.append("---")
    lines.append("")

with open(OUTPUT_MD, 'w', encoding='utf-8') as f:
    f.write("\n".join(lines))

matched = sum(1 for n in ITEM_TO_FILE if norm(ITEM_TO_FILE[n]) in results_by_file)
print(f"Report generated: {OUTPUT_MD}")
print(f"Items matched: {matched}/{len(ITEM_TO_FILE)}")