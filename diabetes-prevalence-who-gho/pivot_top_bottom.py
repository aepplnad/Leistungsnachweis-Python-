import pandas as pd

df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

wert_spalte = df.columns[3]

# Nur 2014
daten2014 = df[df["Year"] == 2014]

# Top 10 höchste Werte
top10 = daten2014.nlargest(10, wert_spalte)

# Top 10 niedrigste Werte
bottom10 = daten2014.nsmallest(10, wert_spalte)

# Schweiz
schweiz = daten2014[daten2014["Entity"] == "Switzerland"]

# Zusammenführen
auswahl = pd.concat([top10, bottom10, schweiz])

# Doppelte entfernen
auswahl = auswahl.drop_duplicates(subset=["Entity"])

# Pivot-Tabelle
pivot = auswahl.pivot_table(
    index="Entity",
    values=wert_spalte,
    aggfunc="mean"
)

# Sortieren
pivot = pivot.sort_values(by=wert_spalte, ascending=False)

print(pivot)