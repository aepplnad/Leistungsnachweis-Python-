import pandas as pd

df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

wert_spalte = df.columns[3]

laender = [
    "United States",
    "Switzerland",
    "Japan",
    "Vietnam",
    "Samoa"
]

auswahl = df[df["Entity"].isin(laender)]

pivot = auswahl.pivot(
    index="Year",
    columns="Entity",
    values=wert_spalte
)

print(pivot)

pivot.to_csv("pivot_laendervergleich.csv")