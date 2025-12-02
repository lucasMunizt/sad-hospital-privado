import pandas as pd
import unicodedata
import re

df_prata = pd.read_csv("instagram_bronze.csv", sep=";", encoding="utf-8")

print(df_prata.columns)

# Remover emojis com regex correto
def remove_emojis(text):
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"
        "\U0001F300-\U0001F5FF"
        "\U0001F680-\U0001F6FF"
        "\U0001F1E0-\U0001F1FF"
        "\U00002700-\U000027BF"
        "\U0001F900-\U0001F9FF"
        "\U00002600-\U000026FF"
        "]+",
        flags=re.UNICODE,
    )
    return emoji_pattern.sub("", str(text))

# Remover acentos
def normalizar(text):
    text = unicodedata.normalize("NFKD", str(text))
    return text.encode("ascii", "ignore").decode("utf-8")

# Limpeza básica
df_prata["comentario_limpo"] = (
    df_prata["comment"]
    .astype(str)
    .str.lower()
    .apply(remove_emojis)
    .apply(normalizar)
    .str.strip()
)

# Converter curtidas
df_prata["curtidas"] = pd.to_numeric(df_prata["curtidas"], errors="coerce").fillna(0).astype(int)

# Criar número de palavras
df_prata["n_palavras"] = df_prata["comentario_limpo"].str.split().str.len()

df_prata.to_csv("instagram_comments_prata.csv", index=False, encoding="utf-8")
