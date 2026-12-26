import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

df = pd.read_csv("constructoras_armenia_raw.csv", index_col=0, encoding='utf-8')
# EDA for business and digitalization
fig, ax = plt.subplots(2,2,figsize=(20,20),constrained_layout=True)
 #KDEPLOT rating vs web
df["tiene_web"] = (df["Web"].notna() & (df["Web"].str.strip() != "")).astype(int)
sns.kdeplot(data = df, x = "Rating", hue = "tiene_web", ax=ax[0,0], fill = True, common_norm=False, clip=(1,5))
ax[0,0].set_title("Density for Rating: Constructoras  Web vs. out Web (Armenia)")
#Scatterplot web vs opinions per rating 
sns.stripplot(data = df, x = "Reviews", y = "Rating", hue = "tiene_web", ax=ax[0,1])
ax[0,1].set_title("Rating acording reviwes and web")
df["tiene_tel"] = df["Telefono"].notna().astype(int)
df["tiene_reviews"] = (df["Reviews"] != "0").astype(int)  # o Reviews_num > 0

df["score_digital"] = (
    df["tiene_web"] + df["tiene_tel"] + df["tiene_reviews"])
cols = ["Rating", "tiene_web", "tiene_tel", "tiene_reviews", "score_digital"]

sns.heatmap(
    df[cols].corr(),
    annot=True,        # pone el número exacto dentro de cada cuadro
    cmap="coolwarm",   # azul = relación negativa, rojo = positiva
    vmin=-1, vmax=1,
    fmt=".2f",
    ax=ax[1, 0]
)
ax[1, 0].set_title("Matriz de Correlación")
ax[1, 0].tick_params(axis='y', rotation=0)
ax[1, 0].tick_params(axis='x', rotation=15)

sns.boxplot(
    data=df,
    x="score_digital",
    y="Rating",
    palette="viridis",
    ax=ax[1, 1]
)
sns.stripplot(
    data=df,
    x="score_digital",
    y="Rating",
    color="black",
    alpha=0.6,
    size=6,
    ax=ax[1, 1]
)
ax[1, 1].set_title("Rating según Score Digital (0 a 4)")
ax[1, 1].set_xlabel("Score Digital")
ax[1, 1].set_ylabel("Rating")
plt.show()
