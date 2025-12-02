Projeto de Análise Integrada: SUS + Redes Sociais (Instagram)
🏥 Análise de Internações Hospitalares e Percepção Pública nas Redes Sociais

Este projeto integra dados estruturados de internações hospitalares do SUS com dados não estruturados de comentários do Instagram, construindo um pipeline completo com:

✔ Data Lake (Bronze → Prata → Ouro)
✔ Data Warehouse dimensional
✔ Técnicas de limpeza, NLP e Machine Learning
✔ Dashboards e insights no Power BI

O objetivo é responder perguntas de negócio sobre perfil dos pacientes, sazonalidade, especialidades mais demandadas e percepção pública do hospital.

📂 Arquitetura Geral do Projeto

A arquitetura segue o padrão medallion architecture:

BRONZE → PRATA → OURO → DATA WAREHOUSE (DW) → POWER BI

🥉 1. CAMADA BRONZE — Dados Brutos

Armazena os dados exatamente como recebidos:

Fonte	Arquivo	Tipo
SUS 2024	sus-2024.csv	Estruturado
SUS 2025	sus-2025.csv	Estruturado
Instagram	instagram_comments.csv	Não estruturado

Nenhuma transformação é feita aqui.

🥈 2. CAMADA PRATA — Padronização e Limpeza
🏥 Para os dados do SUS:

Padronização de nomes de colunas

Conversão de datas

Criação de colunas derivadas:

ano

mês

dia_da_semana

faixa etária

Padronização de municípios e especialidades

📱 Para dados do Instagram:

Limpeza de texto:

remoção de emojis

hashtags

URLs

pontuação

Tokenização

Contagem de palavras

Classificação de sentimento (positivo, negativo, neutro) usando NLP

O resultado final desta camada é salvo como:

sus-ouro.csv
instagram_comments_prata.csv

🥇 3. CAMADA OURO — Dados Prontos para Consumo

Integra dados de diferentes fontes em um dataset analítico único, com:

Datas padronizadas

Colunas derivadas prontas

Especialidades classificadas

Município normalizado

Comentários com sentimento classificado

Esses dados alimentam diretamente o Data Warehouse.

🏛️ 4. DATA WAREHOUSE (DW) — Modelo Dimensional

O DW segue o modelo estrela (Star Schema) com:

⭐ Dimensões
🧑‍⚕️ dim_paciente
Coluna	Descrição
id_paciente	SK
sexo	M/F
idade	idade exata
faixa_idade	0–17, 18–30, 31–50, etc
🏙️ dim_municipio
Coluna	Descrição
id_municipio	SK
municipio	cidade de residência
🏥 dim_especialidade
Coluna	Descrição
id_especialidade	SK
especialidade	área da internação
📅 dim_tempo
Coluna	Descrição
id_tempo	SK
data_internacao	yyyy-mm-dd
ano	2024 / 2025
mes	1–12
dia_da_semana	0–6
💬 dim_sentimento
Coluna	Descrição
id_sentimento	SK
sentimento	positivo / negativo / neutro
📊 Fatos
🏥 fato_internacoes

Armazena cada ocorrência de internação.

Coluna	Descrição
id_paciente	FK
id_municipio	FK
id_especialidade	FK
id_tempo	FK
qtd_internacoes	sempre 1
💭 fato_comentarios

Armazena informações de comentários do Instagram.

Coluna	Descrição
post_id	ID da publicação
id_sentimento	FK
n_palavras	nº de palavras do comentário
qtd_comentarios	sempre 1

Todos os arquivos são gerados em:

DW/
├── dim_paciente.csv
├── dim_municipio.csv
├── dim_especialidade.csv
├── dim_tempo.csv
├── dim_sentimento.csv
├── fato_internacoes.csv
└── fato_comentarios.csv

🤖 5. Machine Learning e NLP
✔ Limpeza de texto

✔ Tokenização
✔ Word embeddings
✔ Classificação de sentimento
✔ Extração de temas (TF-IDF → keywords mais frequentes)

Resultados armazenados em:

texto_limpo

sentimento

n_palavras

tokens

📈 6. Dashboards e Insights — POWER BI

Com base no Data Warehouse, foram criados visuais respondendo perguntas de negócio:

🏥 1) Quais especialidades concentram mais internações?

Visual: Barras horizontais

Fato: fato_internacoes

Dim: dim_especialidade

👵👨 2) Qual o perfil etário e de gênero dos pacientes?

Pizza (sexo)

Barras (faixa etária)

🗺️ 3) Existem padrões por município?

Mapa (filled map)

📅 4) Existe sazonalidade?

Linha com eixo Ano-Mês

💬 5) O que as pessoas estão dizendo sobre o hospital?

Tabela com comentários limpos

Nuvem de palavras (Word Cloud)

❤️ 6) Quais sentimentos predominam?

Pizza ou barras

Fonte: dim_sentimento + fato_comentarios

📜 7. Como Executar o Script

Coloque os arquivos:

sus-2024.csv

sus-2025.csv

instagram_comments_prata.csv

Execute:

python Warehouse.py


Os diretórios gerados serão:

BRONZE/
PRATA/
OURO/
DW/


Importe a pasta DW/ no Power BI.

🧪 Tecnologias Utilizadas

Python 3.13

Pandas

Regex / Clean-text

Scikit-learn (ML)

WordCloud

Power BI

CSV (ETL)

Arquitetura Medallion

👨‍💻 Autor

Projeto desenvolvido para análise avançada de SUS + Redes Sociais, integrando ETL, Data Lake, Data Warehouse, NLP e Business Intelligence.

✔ README FINALIZADO