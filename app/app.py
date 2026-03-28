import streamlit as st
import pandas as pd
import os

# Caminho base
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, "data", "processed", "vendas_tratadas.csv")

# Configuração da página
st.set_page_config(
    page_title="Dashboard de Vendas",
    layout="wide"
)

# Carregar dados
@st.cache_data
def load_data():
    df = pd.read_csv(data_path)
    df["data"] = pd.to_datetime(df["data"])
    return df

df = load_data()

# =========================
# 🔹 SIDEBAR (Filtros)
# =========================
st.sidebar.header("Filtros")

regioes = st.sidebar.multiselect(
    "Região",
    options=df["regiao"].unique(),
    default=df["regiao"].unique()
)

categorias = st.sidebar.multiselect(
    "Categoria",
    options=df["categoria"].unique(),
    default=df["categoria"].unique()
)

df_filtrado = df[
    (df["regiao"].isin(regioes)) &
    (df["categoria"].isin(categorias))
]

# =========================
# 🔹 KPIs
# =========================
receita_total = df_filtrado["receita"].sum()
lucro_total = df_filtrado["lucro"].sum()
ticket_medio = df_filtrado["receita"].sum() / df_filtrado["quantidade"].sum()
margem = (lucro_total / receita_total) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Receita Total", f"R$ {receita_total:,.0f}")
col2.metric("Lucro Total", f"R$ {lucro_total:,.0f}")
col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
col4.metric("Margem (%)", f"{margem:.2f}%")

st.divider()

# =========================
# 📈 Faturamento mensal
# =========================
faturamento_mensal = (
    df_filtrado.groupby("mes")["receita"]
    .sum()
    .reset_index()
)

st.subheader("Faturamento ao longo do tempo")
st.line_chart(faturamento_mensal.set_index("mes"))

# =========================
# 📊 Produtos mais vendidos
# =========================
produtos = (
    df_filtrado.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)

st.subheader("Produtos mais vendidos")
st.bar_chart(produtos)

# =========================
# 🌎 Lucro por região
# =========================
regiao = (
    df_filtrado.groupby("regiao")["lucro"]
    .sum()
    .sort_values(ascending=False)
)

st.subheader("Lucro por região")
st.bar_chart(regiao)

# =========================
# 📋 Tabela detalhada
# =========================
st.subheader("Dados detalhados")
st.dataframe(df_filtrado)