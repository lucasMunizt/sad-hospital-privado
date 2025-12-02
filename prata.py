import pandas as pd

df2024 = pd.read_csv("sus-2024.csv",sep=";",encoding="utf-8") 

df2025 = pd.read_csv("sus-2025.csv",sep=";",encoding="utf-8")


#converter as colunas
df2024["data_internacao"] = pd.to_datetime(df2024["data_internacao"], 
    format="%d/%m/%Y %H:%M",
    errors="coerce")

df2025["data_internacao"] = pd.to_datetime(df2025["data_internacao"], 
    format="%d/%m/%Y %H:%M",
    errors="coerce")



#adicionando uma coluna com uma faixa etaria de 2024
df2024["Faixa_Idade"] = pd.cut(
    df2024["idade"],
      bins=[0, 12, 17, 39, 59, 200],  
    labels=[
        "Criança (0-12)",
        "Adolescente (13-17)",
        "Adulto jovem (18-39)",
        "Adulto (40-59)",
        "Idoso (60+)"
    ],
    include_lowest=True
)


#adicionando uma coluna com uma faixa etaria de 2025
df2025["Faixa_Idade"] = pd.cut(
    df2025["idade"],
      bins=[0, 12, 17, 39, 59, 200],  
    labels=[
        "Criança (0-12)",
        "Adolescente (13-17)",
        "Adulto jovem (18-39)",
        "Adulto (40-59)",
        "Idoso (60+)"
    ],
    include_lowest=True
)

# criando colunas derivadas mês internação, ano , dia de semana 2024
df2024["ano"] = df2024["data_internacao"].dt.year
df2024["mes"] = df2024["data_internacao"].dt.month
df2024["dia_da_semana"] = df2024["data_internacao"].dt.day_name(locale="pt_BR")


# criando colunas derivadas mês internação, ano , dia de semana 2025
df2025["ano"] = df2025["data_internacao"].dt.year
df2025["mes"] = df2025["data_internacao"].dt.month
df2025["dia_da_semana"] = df2025["data_internacao"].dt.day_name(locale="pt_BR")

# Remover inconsistências idades maiores que 120, sexo errado 2024
df2024 = df2024[df2024["idade"].between(0, 120)]
df2024 = df2024[df2024["sexo"].isin(["MASCULINO", "FEMININO"])]

# Remover inconsistências idades maiores que 120, sexo errado 2025
df2025 = df2025[df2025["idade"].between(0, 120)]
df2025 = df2025[df2025["sexo"].isin(["MASCULINO", "FEMININO"])]

df = df2024.rename(columns={"municipio": "município"})
df = df2025.rename(columns={"municipio": "município"})


# Padronizar municípios 2024
df2024["município"] = (
    df2024["município"]
        .str.upper()
        .str.normalize('NFKD')
        .str.encode('ascii', errors='ignore')
        .str.decode('utf-8')
        .str.strip()
)


# Padronizar municípios 2025
df2025["município"] = (
    df2025["município"]
        .str.upper()
        .str.normalize('NFKD')
        .str.encode('ascii', errors='ignore')
        .str.decode('utf-8')
        .str.strip()
)

# Tratar valores nulos 2024
df2024["especialidade"].fillna("NAO INFORMADA", inplace=True)
df2024.dropna(subset=["idade"], inplace=True)

# Tratar valores nulos 2024
df2025["especialidade"].fillna("NAO INFORMADA", inplace=True)
df2025.dropna(subset=["idade"], inplace=True)


df2024.to_csv("sus-2024.csv", index=False, sep=";", encoding="utf-8");

df2025.to_csv("sus-2025.csv", index=False, sep=";", encoding="utf-8");