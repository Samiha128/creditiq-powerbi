"""Construit un modele en etoile (CSV) a partir d'un export HMDA.
Usage: python prep.py hmda.csv"""
import sys
from pathlib import Path
import pandas as pd

dims = {"derived_race": "dim_race", "derived_sex": "dim_sexe",
        "derived_ethnicity": "dim_ethnicite", "applicant_age": "dim_age",
        "loan_purpose": "dim_objet"}
facts = ["activity_year", "action_taken", "loan_amount", "income",
         "loan_to_value_ratio", "debt_to_income_ratio"]

df = pd.read_csv(sys.argv[1], usecols=facts + list(dims), dtype=str)
df = df[df["action_taken"].isin(["1", "2", "3"])].copy()   # accorde, approuve non accepte, refuse
df["approuve"] = df["action_taken"].isin(["1", "2"]).astype(int)
for c in ["loan_amount", "income", "loan_to_value_ratio"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")           # "Exempt" devient vide

out = Path("data"); out.mkdir(exist_ok=True)
for col, name in dims.items():
    df[col] = df[col].fillna("Non renseigne")
    d = pd.DataFrame({col: sorted(df[col].unique())})
    d.insert(0, name + "_id", range(1, len(d) + 1))
    df[name + "_id"] = df[col].map(dict(zip(d[col], d[name + "_id"])))
    d.to_csv(out / f"{name}.csv", index=False)
    df = df.drop(columns=col)
df.to_csv(out / "fact_demandes.csv", index=False)
print(len(df), "demandes exportees dans data/")
