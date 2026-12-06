import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../Diabetes_Rohdaten/diabetes.csv")

print(df.head())
print(df.columns.tolist())

wert_spalte = df.columns[3]

welt = df[df["Entity"] == "World"]
welt[wert_spalte]

plt.plot(
    welt["Year"],
    welt[wert_spalte],
    marker="o"
)

plt.title("Diabetesprävalenz weltweit")
plt.xlabel("Jahr")
plt.ylabel("Prävalenz (%)")
plt.grid(True)

plt.savefig("diabetes_weltweit.png")

plt.show()