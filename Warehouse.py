import os
import pandas as pd
import re

# ============================================================
# 0) Preparar pastas
# ============================================================
os.makedirs("BRONZE", exist_ok=True)
os.makedirs("DW", exist_ok=True)

# ============================================================
# 1) CAMADA BRONZE — Carregar arquivos puros
# ============================================================
df2024 = pd.read_csv("sus-2024.csv", sep=";", encoding="utf-8")
df2025 = pd.read_csv("sus-2025.csv", sep=";", encoding="utf-8")
dfInsta = pd.read_csv("instagram_comments_prata.csv", sep=";", encoding="utf-8")

df2024.to_csv("BRONZE/sus-2024.csv", sep=";", index=False)
df2025.to_csv("BRONZE/sus-2025.csv", sep=";", index=False)
dfInsta.to_csv("BRONZE/instagram.csv", sep=";", index=False)

# ============================================================
# 2) CAMADA PRATA — Padronização SUS
# ============================================================
df_sus = pd.read_csv("sus-ouro.csv", sep=";",encoding="utf-8")
# 5) MODELAGEM DO DATA WAREHOUSE
# ============================================================

# -------- DIM PACIENTE --------
dim_paciente = df_sus[["sexo", "idade", "Faixa_Idade"]].drop_duplicates().reset_index(drop=True)
dim_paciente["id_paciente"] = dim_paciente.index + 1

# -------- DIM MUNICIPIO --------
dim_municipio = df_sus[["município"]].drop_duplicates().reset_index(drop=True)
dim_municipio["id_municipio"] = dim_municipio.index + 1

# -------- DIM ESPECIALIDADE --------
dim_especialidade = df_sus[["especialidade"]].drop_duplicates().reset_index(drop=True)
dim_especialidade["id_especialidade"] = dim_especialidade.index + 1

# -------- DIM TEMPO --------
dim_tempo = df_sus[["data_internacao", "ano", "mes", "dia_da_semana"]].drop_duplicates().reset_index(drop=True)
dim_tempo["id_tempo"] = dim_tempo.index + 1

# -------- DIM SENTIMENTO (opcional) --------
if "sentimento" not in dfInsta.columns:
    dfInsta["sentimento"] = "neutro"

dim_sentimento = dfInsta[["sentimento"]].drop_duplicates().reset_index(drop=True)
dim_sentimento["id_sentimento"] = dim_sentimento.index + 1

# ============================================================
# 6) TABELA FATO — Interações SUS
# ============================================================
fato = df_sus.merge(dim_paciente, on=["sexo", "idade", "Faixa_Idade"], how="left")
fato = fato.merge(dim_municipio, on="município", how="left")
fato = fato.merge(dim_especialidade, on="especialidade", how="left")
fato = fato.merge(dim_tempo, on=["data_internacao", "ano", "mes", "dia_da_semana"], how="left")

fato_internacoes = fato[[
    "id_paciente",
    "id_municipio",
    "id_especialidade",
    "id_tempo"
]]
fato_internacoes["qtd_internacoes"] = 1

# ============================================================
# 7) TABELA FATO — Comentários Instagram
# ============================================================
fato_comentarios = dfInsta.merge(dim_sentimento, on="sentimento", how="left")
fato_comentarios = fato_comentarios[[
    "id_sentimento",
]]
fato_comentarios["qtd_comentarios"] = 1

# ============================================================
# 8) SALVAR DW
# ============================================================
dim_paciente.to_csv("DW/dim_paciente.csv", index=False, sep=";")
dim_municipio.to_csv("DW/dim_municipio.csv", index=False, sep=";")
dim_especialidade.to_csv("DW/dim_especialidade.csv", index=False, sep=";")
dim_tempo.to_csv("DW/dim_tempo.csv", index=False, sep=";")
dim_sentimento.to_csv("DW/dim_sentimento.csv", index=False, sep=";")

fato_internacoes.to_csv("DW/fato_internacoes.csv", index=False, sep=";")
fato_comentarios.to_csv("DW/fato_comentarios.csv", index=False, sep=";")

print("Data Lake + Data Warehouse construídos com sucesso!")
