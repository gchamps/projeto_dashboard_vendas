import pandas as pd
import numpy as np
from faker import Faker
import os

fake = Faker("pt_BR")
np.random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

raw_path = os.path.join(BASE_DIR, "data", "raw", "vendas_ficticias.csv")
processed_path = os.path.join(BASE_DIR, "data", "processed", "vendas_tratadas.csv")

os.makedirs(os.path.dirname(raw_path), exist_ok=True)
os.makedirs(os.path.dirname(processed_path), exist_ok=True)

produtos = {
    "Notebook": "Eletrônicos",
    "Smartphone": "Eletrônicos",
    "Tablet": "Eletrônicos",
    "Fone de Ouvido": "Acessórios",
    "Mouse": "Acessórios",
    "Teclado": "Acessórios",
    "Monitor": "Eletrônicos",
    "Cadeira Gamer": "Móveis",
    "Mesa Escritório": "Móveis"
}

precos_por_produto = {
    "Notebook": (3000, 8000),
    "Smartphone": (1500, 5000),
    "Tablet": (800, 3000),
    "Fone de Ouvido": (100, 800),
    "Mouse": (50, 300),
    "Teclado": (100, 500),
    "Monitor": (800, 2500),
    "Cadeira Gamer": (600, 2000),
    "Mesa Escritório": (400, 1500)
}

regioes = ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"]


def gerar_dados(n_linhas=1200):
    dados = []

    for _ in range(n_linhas):
        produto = np.random.choice(list(produtos.keys()))
        categoria = produtos[produto]
        regiao = np.random.choice(regioes)

        quantidade = np.random.randint(1, 10)

        min_p, max_p = precos_por_produto[produto]
        preco = np.random.uniform(min_p, max_p)

        custo = preco * np.random.uniform(0.5, 0.8)

        receita = quantidade * preco
        custo_total = quantidade * custo
        lucro = receita - custo_total

        data = fake.date_between(start_date="-2y", end_date="today")

        # sazonalidade
        if data.month in [11, 12]:
            receita *= 1.2
            lucro *= 1.2

        dados.append([
            data, produto, categoria, regiao,
            quantidade, round(preco, 2),
            round(receita, 2),
            round(custo_total, 2),
            round(lucro, 2)
        ])

    return pd.DataFrame(dados, columns=[
        "data", "produto", "categoria", "regiao",
        "quantidade", "preco_unitario",
        "receita", "custo", "lucro"
    ])


def tratar_dados(df):
    df["data"] = pd.to_datetime(df["data"])
    df["mes"] = df["data"].dt.to_period("M").astype(str)
    return df


def salvar_dados(df, path):
    df.to_csv(path, index=False)


if __name__ == "__main__":
    df = gerar_dados()
    salvar_dados(df, raw_path)

    df = tratar_dados(df)
    salvar_dados(df, processed_path)

    print("Pipeline executado com sucesso!")