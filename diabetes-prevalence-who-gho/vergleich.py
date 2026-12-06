import pandas as pd
import matplotlib.pyplot as plt
# Daten einlesen
df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")
# Messspalte auswählen
wert_spalte = df.columns[3]

# Daten filtern
world = df[df["Entity"] == "World"]
switzerland = df[df["Entity"] == "Switzerland"]

# Grafik erstellen
plt.figure(figsize=(10,5))

plt.plot(
    world["Year"],
    world[wert_spalte],
    label="Welt",
    marker="o"
)

plt.plot(
    switzerland["Year"],
    switzerland[wert_spalte],
    label="Schweiz",
    marker="o"
)

plt.title("Diabetesprävalenz: Welt und die Schweiz ")
plt.xlabel("Jahr")
plt.ylabel("Prävalenz (%)")
plt.legend()
plt.grid(True)

plt.savefig("vergleich_diabetes.png")

plt.show()