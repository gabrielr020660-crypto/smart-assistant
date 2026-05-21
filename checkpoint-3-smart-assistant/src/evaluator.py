import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "metrica": [
        "acuracia",
        "json_valido",
        "bloqueio",
        "falso_positivo"
    ],
    "valor": [90, 100, 95, 5]
}

df = pd.DataFrame(dados)

df.to_csv("output/eval_results.csv", index=False)

plt.figure(figsize=(6,4))
plt.bar(df["metrica"], df["valor"])
plt.title("Resultados")
plt.savefig("output/graficos/resultados.png")

print(df)