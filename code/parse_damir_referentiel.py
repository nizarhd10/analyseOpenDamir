"""
=======================================================
  OPEN DAMIR — Parser le dictionnaire Excel
  Produit : damir_referentiel_codes.csv
=======================================================

UTILISATION :
    1. Place ce fichier dans le même dossier que ton Excel
    2. Dans le terminal : python parse_damir_referentiel.py
"""

import pandas as pd
from openpyxl import load_workbook
import os

# ─────────────────────────────────────────────────────────────
# ⚙️  MODIFIE CES DEUX LIGNES
# ─────────────────────────────────────────────────────────────
XLSX_PATH   = r"C:\damir\2024_descriptif-variables_open-damir-base-complete.xlsx"
OUTPUT_PATH = r"C:\damir\damir_referentiel_codes.csv"
# ─────────────────────────────────────────────────────────────

print("📖 Lecture du fichier Excel...")
wb = load_workbook(XLSX_PATH, read_only=True)
ws = wb['MOD OPEN DAMIR']
rows = list(ws.iter_rows(values_only=True))

records = []
current_variable = None

i = 0
while i < len(rows):
    row = rows[i]
    col0 = row[0]
    col1 = row[1]
    col2 = row[2] if len(row) > 2 else None
    col3 = row[3] if len(row) > 3 else None

    # Détection d'un en-tête de variable (ex: BEN_SEX_COD)
    if (isinstance(col0, str)
        and col0.isupper()
        and '_' in col0
        and col0 not in ('MODALITES VARIABLES OPEN DAMIR',)
        and isinstance(col1, str) and 'ibel' in col1):
        current_variable = col0
        i += 1
        continue

    # Cas particulier BEN_CMU_TOP : deux libellés selon la période
    if current_variable == 'BEN_CMU_TOP':
        if isinstance(col0, str) and 'avril' in col0:
            i += 1
            continue
        if isinstance(col0, (int, float)) and col0 is not None and col1 is not None:
            records.append({
                'variable': current_variable,
                'code': str(int(col0)),
                'libelle': str(col1).strip(),
                'contexte': 'depuis_avril_2021'
            })
            if isinstance(col2, (int, float)) and col3 is not None:
                records.append({
                    'variable': current_variable,
                    'code': str(int(col2)),
                    'libelle': str(col3).strip(),
                    'contexte': 'avant_mars_2021'
                })
            i += 1
            continue

    # Cas général : code en col0, libellé en col1
    if current_variable and isinstance(col0, (int, float)) and col0 is not None and col1 is not None:
        records.append({
            'variable': current_variable,
            'code': str(int(col0)),
            'libelle': str(col1).strip(),
            'contexte': ''
        })

    i += 1

wb.close()

df = pd.DataFrame(records, columns=['variable', 'code', 'libelle', 'contexte'])
df.to_csv(OUTPUT_PATH, index=False, encoding='utf-8-sig')

print(f"✅ {len(df)} lignes extraites pour {df['variable'].nunique()} variables")
print(f"💾 Fichier sauvegardé : {OUTPUT_PATH}")
