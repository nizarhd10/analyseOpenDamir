# Analyse des dépenses de santé — Open DAMIR 2015-2025

Analyse des **actes médicaux** et des **remboursements de l'Assurance Maladie** à partir des données publiques [Open DAMIR](https://www.data.gouv.fr/fr/datasets/open-damir-base-complete-sur-les-depenses-dassurance-maladie-inter-regimes/), avec restitution dans **Power BI**.

> 🚧 Projet en cours

## 🧰 Stack

`Python` · `pandas` · `openpyxl` · `DuckDB` · `Parquet` · `Power BI`

## 🎯 Objectif

Répondre à deux questions sur 10 ans de données :
- **T2 – Actes et prestations** : qui produit les soins (spécialités, professionnels, établissements) et comment le volume évolue-t-il ?
- **T3 – Coûts et remboursements** : combien rembourse la Sécurité sociale, combien reste à la charge des patients, et quelles différences selon la région et l'âge ?

## 🗂️ Contenu

```
├── code/
│   └── parse_damir_referentiel.py   # Lit le dictionnaire officiel (Excel) et produit le référentiel des codes
├── donnees/
│   └── damir_referentiel_codes.csv  # 2 198 codes et leurs libellés, pour 43 variables
├── docs/
│   └── visuels_powerbi_t2_t3.md     # Conception du tableau de bord : schémas, mesures DAX, 17 visuels
└── requirements.txt
```

## 📖 Référentiel des codes

Les données Open DAMIR sont codées (ex. `PSE_SPE_SNDS = 1`). Le script `parse_damir_referentiel.py` lit le dictionnaire officiel des variables et produit une table de correspondance **code → libellé** :

| variable | code | libelle |
|---|---|---|
| AGE_BEN_SNDS | 0 | 0-19 ANS |
| AGE_BEN_SNDS | 20 | 20 - 29 ANS |
| … | … | … |

Elle permet d'afficher des libellés lisibles dans Power BI. Le script gère aussi un cas particulier : la variable `BEN_CMU_TOP`, dont les libellés changent en avril 2021.

## 📊 Tableau de bord Power BI (conception)

Voir [`docs/visuels_powerbi_t2_t3.md`](docs/visuels_powerbi_t2_t3.md) :
- **Page T2** : évolution du volume d'actes (rupture COVID 2020), top spécialités, heatmap spécialité × année, flux prescripteur → exécutant…
- **Page T3** : indicateurs clés, carte des dépenses par région, effet de l'âge, décomposition « qui paie quoi », dépassements d'honoraires, part des ALD…
- **Croisés T2 × T3** : coût moyen par acte sur 10 ans

## ▶️ Lancer

```bash
pip install -r requirements.txt
# Modifier XLSX_PATH et OUTPUT_PATH en haut du script, puis :
python code/parse_damir_referentiel.py
```

Le dictionnaire des variables est téléchargeable sur la page Open DAMIR de data.gouv.fr.

## 🔜 Prochaines étapes

- [ ] Pipeline DuckDB : lecture des fichiers mensuels Open DAMIR → parquets agrégés T2 et T3
- [ ] Contrôles qualité des données
- [ ] Tableau de bord Power BI et captures d'écran

## 📄 Données

Données publiques Open DAMIR (Assurance Maladie), publiées sous Licence Ouverte Etalab.
