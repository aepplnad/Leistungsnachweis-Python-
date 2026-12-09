import pandas as pd
import matplotlib.pyplot as plt

# Daten einlesen
df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

# Messspalte auswählen
wert_spalte = df.columns[3]

# Länder auswählen
laender = [
    "United States",
    "Switzerland",
    "Japan",
    "Vietnam",
    "Samoa"
]

# Daten filtern
auswahl = df[df["Entity"].isin(laender)]

# Durchschnitt berechnen
durchschnitt = auswahl.groupby("Entity")[wert_spalte].mean().round(2)

print("\nDurchschnittliche Diabetesprävalenz 1980-2014:")
print(durchschnitt)

# Grafik 1: Durchschnitt
plt.figure(figsize=(8, 5))

plt.bar(
    durchschnitt.index,
    durchschnitt.values,
    color="skyblue"
)

plt.title("Durchschnittliche Diabetesprävalenz 1980-2014")
plt.xlabel("Land")
plt.ylabel("Prävalenz (%)")

plt.tight_layout()

plt.savefig("durchschnitt_diabetes.png")

# WICHTIG: Fenster schliessen, dann erscheint Grafik 2
plt.show()

# --------------------------
# Veränderung 1980 -> 2014
# --------------------------

start = auswahl[auswahl["Year"] == 1980]
ende = auswahl[auswahl["Year"] == 2014]

vergleich = pd.merge(
    start[["Entity", wert_spalte]],
    ende[["Entity", wert_spalte]],
    on="Entity",
    suffixes=("_1980", "_2014")
)

vergleich["Differenz"] = (
    vergleich[f"{wert_spalte}_2014"]
    - vergleich[f"{wert_spalte}_1980"]
).round(2)

print("\nVeränderung von 1980 bis 2014:")
print(vergleich[["Entity", "Differenz"]])

# Grafik 2: Veränderung
plt.figure(figsize=(8, 5))

plt.bar(
    vergleich["Entity"],
    vergleich["Differenz"],
    color="orange"
)

plt.title("Zunahme der Diabetesprävalenz 1980-2014")
plt.xlabel("Land")
plt.ylabel("Zunahme (Prozentpunkte)")

plt.tight_layout()

plt.savefig("veraenderung_1980_2014.png")

plt.show()