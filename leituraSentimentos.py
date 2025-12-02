import pandas as pd
from transformers import pipeline

df = pd.read_csv("instagram_comments_prata.csv")

analisador = pipeline(
    "sentiment-analysis",
    model="lipaoMai/bert-sentiment-model-portuguese"
)

df["sentimento"] = df["comentario_limpo"].apply(lambda x: analisador(str(x))[0]["label"])

for texto in df["comment"]:
    resultado = analisador(str(texto))[0]["label"]
    print(resultado)



df.to_csv("comentarios_com_sentimento.csv", index=False, sep=";", encoding="utf-8")
