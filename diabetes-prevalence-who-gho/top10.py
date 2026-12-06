import pandas as pd
import matplotlib.pyplot as plt

# Daten einlesen
df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

wert_spalte = df.columns[3]

# Neuestes Jahr finden
letztes_jahr = df["Year"].max()

# Nur Daten des neuesten Jahres
aktuell = df[df["Year"] == letztes_jahr]

# Top 10 Länder
top10 = aktuell.sort_values(
    by=wert_spalte,
    ascending=False
).head(10)

print(top10[["Entity", wert_spalte]])

# Grafik
plt.figure(figsize=(12,6))

plt.bar(
    top10["Entity"],
    top10[wert_spalte]
)

plt.title(f"Top 10 Länder mit höchster Diabetesprävalenz ({letztes_jahr})")
plt.xlabel("Land")
plt.ylabel("Prävalenz (%)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top10_diabetes.png")

plt.show()
