import pandas as pd

#df1 - df4 : dados de 2024
#df1:jan-fev-mar-2024.csv df2:abr-mai-jun-2024.csv df3:jul-agost-set-2024 
#df4:out-nov-dez-2024
#df5 - df7 : dados de 2025
#df5:jan-fev-mar-2025 df6:abril-maio-jun-2025 df7:jul-agost-set-2025

df1 = pd.read_csv("dados/jan-fev-mar-2024.csv",sep=";",encoding="latin-1")
df2 = pd.read_csv("dados/abril-maio-junho-2024.csv",sep=";",encoding="latin-1")
df3 = pd.read_csv("dados/jul-agost-set-2024.csv",sep=";",encoding="latin-1")
df4 = pd.read_csv("dados/out-nov-dez-2024.csv",sep=";",encoding="latin-1")
df5 = pd.read_csv("dados/jan-fev-mar-2025.csv",sep=";",encoding="latin-1")
df6 = pd.read_csv("dados/abri-maio-jun-2025.csv",sep=";",encoding="latin-1")
df7 = pd.read_csv("dados/jul-agos-set-2025.csv",sep=";",encoding="latin-1")

#estou agrupadou ou melhor concatenando todos os dados df1-df4
sus2024 = pd.concat([df1, df2, df3, df4], ignore_index=True)

sus2025 = pd.concat([df5, df6, df7], ignore_index=True)

sus2024.to_csv("sus-2024.csv", index=False,sep=";",encoding="utf-8")

sus2025.to_csv("sus-2025.csv", index=False,sep=";",encoding="utf-8")