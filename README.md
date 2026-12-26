# CreditIQ Dashboard (Power BI)

Analyse des demandes de prets hypothecaires a partir de donnees publiques HMDA.

## Donnees
Telecharger un export CSV sur https://ffiec.cfpb.gov/data-browser/ (une annee, un Etat).

    pip install pandas
    python prep.py hmda.csv

## Modele en etoile
Dans Power BI Desktop : importer les CSV de `data/`, puis relier chaque `dim_*[..._id]`
a la colonne du meme nom dans `fact_demandes` (relation un-a-plusieurs).
Creer les mesures de `measures.dax`.

## Pages
1. Vue globale : demandes, taux d'approbation, montant moyen, evolution et objet du pret.
2. Ecarts entre groupes : taux et ecart au taux global par race, sexe, ethnicite, age.
3. Facteurs : visuel "Influenceurs cles" sur la colonne `approuve`.

## Limites
Un ecart entre groupes ne prouve pas une discrimination : les donnees publiques
ne contiennent pas tous les criteres de decision (par exemple le score de credit).
