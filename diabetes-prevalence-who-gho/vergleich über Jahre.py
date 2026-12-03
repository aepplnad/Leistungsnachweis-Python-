import pandas as pd
import matplotlib.pyplot as plt

# Daten einlesen
df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

wert_spalte = df.columns[3]

# Länder auswählen
usa = df[df["Entity"] == "United States"]
schweiz = df[df["Entity"] == "Switzerland"]
japan = df[df["Entity"] == "Japan"]
vietnam = df[df["Entity"] == "Vietnam"]
samoa = df[df["Entity"] == "Samoa"]

# Grafik
plt.figure(figsize=(12,6))

plt.plot(usa["Year"], usa[wert_spalte], label="USA")
plt.plot(schweiz["Year"], schweiz[wert_spalte], label="Schweiz")
plt.plot(japan["Year"], japan[wert_spalte], label="Japan")
plt.plot(vietnam["Year"], vietnam[wert_spalte], label="Vietnam")
plt.plot(samoa["Year"], samoa[wert_spalte], label="Samoa")

plt.title("Entwicklung der Diabetesprävalenz bis 2014")
plt.xlabel("Jahr")
plt.ylabel("Prävalenz (%)")
plt.legend()
plt.grid(True)

plt.savefig("python vergleich über Jahre.png")

plt.show()