# CreditIQ Dashboard (Power BI)

Qui obtient un prêt hypothécaire, et qu'est-ce qui pèse dans la décision ? Ce tableau de bord analyse **307 343 demandes** déposées en Géorgie (États-Unis) en 2023, à partir des données publiques HMDA.

![Vue globale](images/1-vue-globale.png)

## Ce que montrent les données

- **71,6 %** des demandes sont approuvées, pour un montant moyen de 261 518 $.
- **L'achat** est le premier motif (158 596 demandes) et le mieux accepté : 83,6 %, contre 52,4 % pour les travaux.
- **L'endettement** est le facteur le plus lié au refus : au-delà de 60 % du revenu, seules 5 % des demandes passent.
- **Des écarts existent entre groupes** : 10,3 points sous le taux global pour les demandeurs noirs ou afro-américains, 5,0 points au-dessus pour les demandeurs blancs.

## Les pages

### 1. Vue globale

Volumes, taux d'approbation et montants, par objet du prêt et par âge (image ci-dessus).

### 2. Écarts entre groupes

Écart au taux d'approbation global par race, ethnicité, âge et sexe.

![Écarts entre groupes](images/2-ecarts-entre-groupes.png)

### 3. Facteurs

Ce qui distingue les demandes refusées : visuel « Influenceurs clés », taux d'endettement et revenu.

![Facteurs](images/3-facteurs.png)

> Les images sont des maquettes du design, réalisées avec les vrais chiffres. Le rendu dans Power BI peut différer légèrement, et le visuel « Influenceurs clés » calcule ses propres valeurs.

## Modèle en étoile

```mermaid
erDiagram
    dim_race ||--o{ fact_demandes : dim_race_id
    dim_sexe ||--o{ fact_demandes : dim_sexe_id
    dim_ethnicite ||--o{ fact_demandes : dim_ethnicite_id
    dim_age ||--o{ fact_demandes : dim_age_id
    dim_objet ||--o{ fact_demandes : dim_objet_id
```

Une ligne de `fact_demandes` correspond à une demande. Les mesures DAX sont dans [`measures.dax`](measures.dax).

## Lancer le projet

Il faut Python et [Power BI Desktop](https://aka.ms/pbidesktopstore) (Windows).

1. Sur le [HMDA Data Browser](https://ffiec.cfpb.gov/data-browser/), exporter les données **2023** de l'État **Georgia** en CSV, et enregistrer le fichier sous le nom `hmda.csv` dans ce dossier.
2. Préparer les tables :

   ```bash
   pip install pandas
   python prep.py hmda.csv
   ```

3. Ouvrir `creditiq.pbip` dans Power BI Desktop.
4. Dans **Accueil > Transformer les données > Modifier les paramètres**, donner à `DossierData` le chemin complet du dossier `data`, terminé par `\`.
5. Cliquer sur **Actualiser**.

## Contenu du dépôt

| Fichier | Rôle |
| --- | --- |
| `prep.py` | Transforme l'export HMDA en modèle en étoile (CSV) |
| `measures.dax` | Mesures DAX |
| `creditiq.pbip` | Projet Power BI à ouvrir |
| `creditiq.SemanticModel/` | Tables, relations et mesures |
| `creditiq.Report/` | Pages et visuels |

## Limites

- Un écart entre groupes ne prouve pas une discrimination : les données publiques ne contiennent pas tous les critères de décision, par exemple le score de crédit.
- Les groupes de moins de 300 demandes sont masqués dans la page des écarts.
- Une seule année et un seul État : le tableau de bord ne montre pas d'évolution dans le temps.

Projet lié : [CreditIQ](https://github.com/Samiha128/CreditIQ), pré-sélection de prêts explicable, entraînée sur les données HMDA de Géorgie.
