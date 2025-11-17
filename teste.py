import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Definitivamente é um dado
dados = {
    "Habilidades": ["Inglês", "Programação", "Responsabilidade"],
    "Nível de Conhecimento de 0 a 10": [8.5, 9.0, 7.5]
}

df = pd.DataFrame(dados)


sns.set_theme(style="whitegrid")


cores = sns.color_palette("viridis", len(df))


plt.figure(figsize=(8, 8))
plt.title("Distribuição do Nível de Conhecimento por Habilidade", 
          fontsize=16, fontweight='bold')

plt.pie(
    df["Nível de Conhecimento de 0 a 10"],
    labels=df["Habilidades"],
    autopct='%1.1f%%',
    startangle=140,
    colors=cores,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2}
)

plt.tight_layout()
plt.show()
