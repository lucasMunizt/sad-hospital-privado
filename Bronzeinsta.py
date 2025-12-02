import pandas as pd
import json

# ----------------------------
# 1) Carregar JSON corretamente
# ----------------------------
with open("dados/dadosInstagram.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# ---------------------------------------------------
# 2) Normalizar JSON (explodir lista de comentários)
# ---------------------------------------------------
df_bronze = pd.json_normalize(
    data,
    record_path="comments_post",       # lista onde estão os comentários
    meta=["post_id", "date_post"],     # metadados do post
)

# Adicionar coluna fonte
df_bronze["fonte"] = "instagram"

# ---------------------------------------------------
# 3) Criar coluna n_palavras
# ---------------------------------------------------
df_bronze["n_palavras"] = (
    df_bronze["comment"]
    .astype(str)
    .str.split()
    .str.len()
)

# ---------------------------------------------------
# 4) Salvar camada BRONZE
# ---------------------------------------------------
df_bronze.to_csv("instagram_bronze.csv", index=False,sep=";", encoding="utf-8")

print("✔ instagram_bronze.csv gerado com sucesso!")
