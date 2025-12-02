import pandas as pd

# === 1. Carregar dados PRATA ===
df2024 = pd.read_csv("sus-2024.csv", sep=";",encoding="utf-8")
df2025 = pd.read_csv("sus-2025.csv", sep=";",encoding="utf-8")

# === 2. Unir ===
df = pd.concat([df2024, df2025], ignore_index=True)

# === 3. Criar colunas derivadas ===
df["data_internacao"] = pd.to_datetime(df["data_internacao"], dayfirst=True, errors="coerce")

df["ano"] = df["data_internacao"].dt.year
df["mes"] = df["data_internacao"].dt.month
df["dia_da_semana"] = df["data_internacao"].dt.day_name(locale="pt_BR.utf-8")

# Criar faixa de idade
df["Faixa_Idade"] = pd.cut(
    df["idade"],
    bins=[0, 12, 18, 30, 45, 60, 75, 200],
    labels=["0-12", "13-18", "19-30", "31-45", "46-60", "61-75", "75+"],
    include_lowest=True
)

# === 4. Reordenar colunas ===
colunas_ordenadas = [
    "data_internacao",
    "ano",
    "mes",
    "dia_da_semana",
    "especialidade",
    "município",
    "sexo",
    "idade",
    "Faixa_Idade"
]

df = df[colunas_ordenadas]

# === 5. Padronização ===
df["especialidade"] = df["especialidade"].str.upper().str.strip()
df["município"]     = df["município"].str.upper().str.strip()
df["sexo"]          = df["sexo"].str.upper().str.strip()

# === 6. Salvar ===
df.to_csv("sus-ouro.csv", sep=";", index=False, encoding="utf-8")
print("Camada OURO criada com sucesso → sus-ouro.csv")
