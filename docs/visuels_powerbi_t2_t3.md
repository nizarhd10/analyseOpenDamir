# 📊 Visuels Power BI — T2 & T3 DAMIR 2015-2025
### Colonnes exactes des parquets indiquées pour chaque visuel

---

## 🟦 PAGE T2 — `damir_actes_prestations_agrege.parquet`

### Schéma complet du parquet T2

| Colonne | Type | Rôle |
|---------|------|------|
| `annee` | texte | Dimension temporelle (2015–2025) |
| `DDP_SPE_COD` | entier | Code spécialité prescripteur (DPP) |
| `libelle_spe_ddp` | texte | Libellé spécialité prescripteur |
| `PSE_SPE_SNDS` | entier | Code spécialité exécutant public |
| `libelle_spe_public` | texte | Libellé spécialité secteur public |
| `PSP_SPE_SNDS` | entier | Code spécialité exécutant privé |
| `libelle_spe_prive` | texte | Libellé spécialité secteur privé |
| `ETP_CAT_SNDS` | entier | Code catégorie professionnel exécutant |
| `libelle_type_executant` | texte | Libellé type professionnel (médecin, infirmier…) |
| `ETE_CAT_SNDS` | entier | Code catégorie établissement |
| `libelle_cat_etablissement` | texte | Libellé catégorie d'établissement |
| `PRS_REM_TYP` | entier | Code type de remboursement |
| `libelle_type_remboursement` | texte | Libellé type de remboursement |
| **`PRS_ACT_NBR`** | **entier** | **📐 MESURE — Nombre d'actes** |
| **`PRS_ACT_QTE`** | **entier** | **📐 MESURE — Quantité de prestations** |

> ⚠️ `PRS_ACT_COG` (code acte CCAM) et `PRS_NAT` (nature prestation) ont été supprimés de l'agrégé car trop haute cardinalité (106k et 1121 valeurs distinctes).

---

### 📈 Visuel T2-1 — Évolution temporelle du volume d'actes

```
Axe X      → annee
Valeur 1   → SUM(PRS_ACT_NBR)   [barres]
Valeur 2   → SUM(PRS_ACT_QTE)   [courbe, axe secondaire]
Légende    → libelle_type_remboursement   (optionnel)
Filtre     → annee
```
**Type :** Line + Clustered Column Combo  
**Insight :** Rupture 2020 (COVID), tendances longues 2015→2025

---

### 📊 Visuel T2-2 — Top Spécialités par Volume d'Actes

```
Axe Y      → libelle_spe_public          (PSE_SPE_SNDS)
Valeur     → SUM(PRS_ACT_NBR)
Trier par  → SUM(PRS_ACT_NBR)  DESC
Top N      → Filtre TOP 15 sur libelle_spe_public
Slicer     → annee
```
**Type :** Bar Chart horizontal  
**Insight :** Médecine générale, labo, radiologie en tête

---

### 🔥 Visuel T2-3 — Heatmap Spécialité × Année

```
Lignes     → libelle_spe_public          (PSE_SPE_SNDS)
Colonnes   → annee
Valeur     → SUM(PRS_ACT_NBR)
Couleur    → Formatage conditionnel → dégradé Blanc→Bleu foncé
Filtre     → TOP 15 libelle_spe_public
```
**Type :** Matrix avec formatage conditionnel par couleur  
**Insight :** Spécialités en croissance vs. déclin sur 10 ans

---

### 🍩 Visuel T2-4 — Répartition par Type de Remboursement

```
Légende    → libelle_type_remboursement  (PRS_REM_TYP)
Valeur     → SUM(PRS_ACT_NBR)
Détail     → SUM(PRS_ACT_QTE)  (tooltip)
Slicer     → annee
```
**Type :** Donut Chart  
**Insight :** Part tiers-payant / exonéré ALD / ticket modérateur

---

### 📉 Visuel T2-5 — Évolution par Catégorie d'Établissement

```
Axe X      → annee
Légende    → libelle_cat_etablissement   (ETE_CAT_SNDS)
Valeur     → SUM(PRS_ACT_QTE)
Filtre     → Exclure ETE_CAT_SNDS = 0 (non renseigné)
```
**Type :** Stacked Area Chart  
**Insight :** Évolution du ratio public / privé dans la production de soins

---

### 🌳 Visuel T2-6 — Treemap Professionnel × Spécialité

```
Groupe     → libelle_type_executant      (ETP_CAT_SNDS)
Détail     → libelle_spe_public          (PSE_SPE_SNDS)
Valeur     → SUM(PRS_ACT_NBR)
Filtre     → TOP 10 libelle_type_executant
```
**Type :** Treemap  
**Insight :** Poids relatif médecins, infirmiers, kiné, laborantins, pharmaciens…

---

### 📊 Visuel T2-7 — Prescripteur vs. Exécutant

```
Axe X      → libelle_spe_ddp            (DDP_SPE_COD)    [prescripteur]
Axe Y      → libelle_spe_public         (PSE_SPE_SNDS)   [exécutant]
Valeur     → SUM(PRS_ACT_NBR)
Type       → Matrix ou Scatter
Filtre     → TOP 10 chaque axe
```
**Type :** Matrix croisée (prescripteur → exécutant)  
**Insight :** Quels médecins prescrivent vers quels spécialistes (flux de délégation)

---

---

## 🟧 PAGE T3 — `damir_couts_remboursements.parquet`

### Schéma complet du parquet T3

| Colonne | Type | Rôle |
|---------|------|------|
| `annee` | texte | Dimension temporelle (2015–2025) |
| `BEN_RES_REG` | entier | Code région de résidence bénéficiaire |
| `libelle_region` | texte | Nom de la région |
| `AGE_BEN_SNDS` | entier | Borne basse tranche d'âge (0,20,30…80,120) |
| `libelle_age` | texte | Tranche d'âge lisible (ex. "50 - 59 ANS") |
| **`PRS_REM_MNT`** | **décimal** | **📐 Montant remboursé Sécu (KPI principal)** |
| **`PRS_PAI_MNT`** | **décimal** | **📐 Montant payé patient (reste à charge brut)** |
| **`PRS_DEP_MNT`** | **décimal** | **📐 Dépassements d'honoraires (secteurs 2 & 3)** |
| **`FLT_PAI_MNT`** | **décimal** | **📐 Montant ALD payé patient** |
| **`FLT_REM_MNT`** | **décimal** | **📐 Montant ALD remboursé Sécu (100%)** |
| **`PRS_REM_BSE`** | **décimal** | **📐 Base de remboursement (tarif conventionnel)** |
| **`PRS_PDS_QCP`** | **entier** | **📐 Forfait permanence des soins** |
| **`PRS_PPU_SEC`** | **décimal** | **📐 Prix unitaire Sécu** |

> ✅ Filtres déjà appliqués à la construction : `TOP_PS5_TRG=1`, `PRS_REM_MNT≥0`, `PRS_PAI_MNT≥0`, `BEN_SEX_COD IN (1,2)`, âge et région non nuls.

---

### 🔢 KPI Cards T3 — En-tête de page

```
Card 1  → SUM(PRS_REM_MNT)                                 → "Remboursements Sécu"
Card 2  → SUM(PRS_PAI_MNT)                                 → "Reste à charge patients"
Card 3  → SUM(PRS_DEP_MNT)                                 → "Dépassements honoraires"
Card 4  → SUM(FLT_REM_MNT)                                 → "Prise en charge ALD (100%)"
Card 5  → DIVIDE(SUM(PRS_REM_MNT), SUM(PRS_REM_BSE))      → "Taux remboursement moyen"
```

---

### 📈 Visuel T3-1 — Dépenses de santé totales 2015-2025

```
Axe X      → annee
Série 1    → SUM(PRS_REM_MNT)   [barres empilées ou courbe]
Série 2    → SUM(FLT_REM_MNT)   [portion ALD]
Série 3    → SUM(PRS_PAI_MNT)   [reste à charge]
Unité      → Diviser par 1 000 000 000 pour afficher en Mds €
```
**Type :** Stacked Bar ou Multi-Line Chart  
**Insight :** Progression des remboursements et part croissante des ALD

---

### 🗺️ Visuel T3-2 — Carte Choroplèthe Régionale

```
Emplacement → libelle_region              (BEN_RES_REG)
Saturation  → SUM(PRS_REM_MNT)
Tooltip     → SUM(PRS_DEP_MNT), SUM(PRS_PAI_MNT)
Filtre      → Exclure libelle_region IN ('Hors France', 'Non renseigne')
Slicer      → annee
```
**Type :** Filled Map (Shape Map avec fond France)  
**Insight :** Disparités régionales de dépenses — Île-de-France vs. DOM

---

### 👥 Visuel T3-3 — Dépenses par Tranche d'Âge

```
Axe X      → libelle_age                 (AGE_BEN_SNDS)
Valeur 1   → SUM(PRS_REM_MNT)   [barres bleues]
Valeur 2   → SUM(FLT_REM_MNT)   [barres oranges — ALD empilées]
Valeur 3   → SUM(PRS_DEP_MNT)   [courbe en ligne]
Trier par  → AGE_BEN_SNDS  ASC  (ordre logique des tranches)
Slicer     → annee, libelle_region
```
**Type :** Clustered + Line Combo  
**Insight :** Effet vieillissement — coût exponentiel après 60 ans

---

### 💧 Visuel T3-4 — Décomposition de la Dépense (Waterfall)

```
Catégorie 1 → "Base remboursement"   → SUM(PRS_REM_BSE)   [point départ]
Catégorie 2 → "- Remboursé Sécu"    → SUM(PRS_REM_MNT)   [négatif → sortie Sécu]
Catégorie 3 → "Reste à charge"      → SUM(PRS_PAI_MNT)   [solde patient]
Catégorie 4 → "+ Dépassements"      → SUM(PRS_DEP_MNT)   [surcoût hors base]
Catégorie 5 → "ALD Sécu"            → SUM(FLT_REM_MNT)   [remboursement supplémentaire]
```
**Type :** Waterfall Chart  
**Insight :** Pedagogique — montre visuellement qui paie quoi

---

### 📊 Visuel T3-5 — Dépassements d'Honoraires par Région

```
Axe Y      → libelle_region             (BEN_RES_REG)
Valeur     → DIVIDE(SUM(PRS_DEP_MNT), SUM(PRS_REM_BSE)) en %
Trier par  → ratio DESC
Ligne réf  → Moyenne nationale (ligne pointillée)
Filtre     → Exclure 'Hors France', 'Non renseigne'
Slicer     → annee
```
**Type :** Bar horizontal avec ligne de référence  
**Insight :** Régions avec le plus de dépassements (secteur 2 concentré en IDF/PACA)

---

### 📉 Visuel T3-6 — ALD vs. Soins Courants sur 10 ans

```
Axe X      → annee
Série 1    → SUM(FLT_REM_MNT)                              → "ALD (100% exonéré)"
Série 2    → SUM(PRS_REM_MNT) - SUM(FLT_REM_MNT)          → "Soins courants"
Couleur    → ALD en orange, courant en bleu
```
**Type :** Stacked Area Chart  
**Insight :** Croissance de la part ALD → financement du vieillissement

---

### 🔵 Visuel T3-7 — Bubble Chart Région × Âge × Charge

```
Axe X      → AGE_BEN_SNDS               (tranche d'âge numérique)
Axe Y      → SUM(PRS_REM_MNT)
Taille     → SUM(FLT_REM_MNT)           (charge ALD)
Couleur    → libelle_region             (BEN_RES_REG)
Slicer     → annee
```
**Type :** Scatter Plot / Bubble Chart  
**Insight :** Identifier les régions à forte charge ALD + tranche âge critique

---

### 📊 Visuel T3-8 — Permanence des Soins & Prix Unitaire

```
Axe X      → annee
Valeur 1   → SUM(PRS_PDS_QCP)           → "Forfaits permanence soins"
Valeur 2   → AVG(PRS_PPU_SEC)           → "Prix unitaire moyen Sécu"
Légende    → libelle_region             (facultatif)
```
**Type :** Combo Chart  
**Insight :** Évolution des gardes médicales et de la valorisation unitaire

---

---

## 🔗 Visuels Croisés T2 × T3 (relation via `annee`)

### Cross-1 — Coût Moyen par Acte

```
Mesure DAX  → DIVIDE( SUM(T3[PRS_REM_MNT]), SUM(T2[PRS_ACT_NBR]) )
Axe X       → annee
Type        → Line Chart
```
**Insight :** Inflation médicale — coût moyen par acte sur 10 ans

### Cross-2 — Volume Actes vs. Remboursements

```
Barres      → SUM(T2[PRS_ACT_NBR])       [axe gauche]
Courbe      → SUM(T3[PRS_REM_MNT])       [axe droite]
Axe X       → annee
Type        → Combo Bar + Line
```
**Insight :** Découplage volume/dépense = hausse du coût unitaire

---

## 🎛️ Slicers Recommandés

| Slicer | Fichier | Colonne |
|--------|---------|---------|
| Année | T2 & T3 | `annee` |
| Région | T3 | `libelle_region` |
| Tranche d'âge | T3 | `libelle_age` |
| Spécialité exécutant | T2 | `libelle_spe_public` |
| Type professionnel | T2 | `libelle_type_executant` |
| Type remboursement | T2 | `libelle_type_remboursement` |
| Catégorie établissement | T2 | `libelle_cat_etablissement` |
