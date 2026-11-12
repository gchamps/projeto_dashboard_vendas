import os

import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(BASE_DIR, "data", "processed", "vendas_tratadas.csv"))

# Faturamento por mês
faturamento_mensal = df.groupby("mes")["receita"].sum().sort_index()

# Produtos mais vendidos
produtos_vendidos = df.groupby("produto")["quantidade"].sum().sort_values(ascending=False)

# Regiões mais lucrativas
lucro_regiao = df.groupby("regiao")["lucro"].sum().sort_values(ascending=False)

# Ticket médio
ticket_medio = df["receita"].sum() / df["quantidade"].sum()

# Crescimento mensal
crescimento = faturamento_mensal.pct_change() * 100

print("\nFaturamento Mensal:\n", faturamento_mensal.tail())
print("\nTop Produtos:\n", produtos_vendidos.head())
print("\nLucro por Região:\n", lucro_regiao)
print("\nTicket Médio:", round(ticket_medio, 2))
print("\nCrescimento (%):\n", crescimento.tail())