# 📊 Dashboard de Vendas | Python + Streamlit

## 📌 Visão Geral

Este projeto simula um cenário real de análise de dados de vendas, cobrindo todo o ciclo de um projeto de dados:

- Geração de dados fictícios realistas (ETL)
- Tratamento e transformação de dados
- Análise exploratória com Python
- Construção de dashboard interativo com Streamlit

O objetivo é demonstrar habilidades práticas em análise de dados com foco em geração de valor para o negócio.

---

## 🧠 Objetivo de Negócio

Responder perguntas estratégicas como:

- Quais produtos geram mais receita?
- Quais regiões são mais lucrativas?
- Como o faturamento evolui ao longo do tempo?
- Qual o ticket médio das vendas?
- Onde existem oportunidades de crescimento?

---

## 🏗️ Arquitetura do Projeto

```

projeto_dashboard_vendas/
│
├── app/                  # Dashboard web (Streamlit)
│   └── app.py
│
├── data/
│   ├── raw/              # Dados brutos
│   ├── processed/        # Dados tratados
│
├── src/                  # Pipeline de dados
│   ├── etl.py
│   ├── analysis.py
│
├── notebooks/            # Análise exploratória
│   └── analise_exploratoria.ipynb
│
├── reports/              # Insights de negócio
│   └── insights.md
│
├── requirements.txt
├── .gitignore
└── README.md

````

---

## ⚙️ Tecnologias Utilizadas

- **Python** (Pandas, NumPy, Faker)
- **Streamlit** (Dashboard interativo)
- **Git & GitHub** (Versionamento)

---

## 🔄 Pipeline de Dados (ETL)

### 1. Geração de Dados
- Dataset fictício com +1200 registros
- Distribuição por:
  - Produto
  - Categoria
  - Região
  - Tempo (últimos 2 anos)

### 2. Regras de Negócio Implementadas
- Faixa de preços por produto (realismo)
- Cálculo de receita, custo e lucro
- Simulação de sazonalidade (Nov/Dez)

### 3. Tratamento
- Conversão de datas
- Criação de coluna de mês (`mes`)
- Estrutura pronta para análise temporal

---

## 📊 Análise Exploratória

Principais análises realizadas:

- Faturamento por mês
- Produtos mais vendidos
- Lucro por região
- Ticket médio
- Crescimento percentual

---

## 📈 KPIs Monitorados

- 💰 Receita Total  
- 📊 Lucro Total  
- 📉 Margem (%)  
- 🛒 Ticket Médio  
- 📆 Crescimento Mensal  

---

## 🌐 Dashboard Interativo (Streamlit)

O projeto inclui um dashboard web com:

### 🔹 Funcionalidades
- Filtros por região e categoria
- KPIs dinâmicos
- Gráfico de faturamento ao longo do tempo
- Ranking de produtos
- Lucro por região
- Tabela detalhada

### ▶️ Como executar

```bash
# Ativar ambiente virtual
venv\Scripts\Activate

# Instalar dependências
pip install -r requirements.txt

# Rodar pipeline
cd src
python etl.py

# Rodar dashboard
streamlit run ../app/app.py
````

---

## 🧪 Como Executar o Projeto Completo

```bash
# 1. Clonar repositório
git clone https://github.com/gchamps/projeto_dashboard_vendas.git

# 2. Entrar na pasta
cd projeto_dashboard_vendas

# 3. Criar ambiente virtual
python -m venv venv

# 4. Ativar ambiente
venv\Scripts\Activate

# 5. Instalar dependências
pip install -r requirements.txt

# 6. Rodar ETL
cd src
python etl.py

# 7. Rodar análise
python analysis.py

# 8. Rodar dashboard
streamlit run ../app/app.py
```

---

## 📊 Principais Insights

> Dados fictícios: os resultados descrevem apenas este dataset. Detalhes em [`reports/insights.md`](reports/insights.md).

* Eletrônicos concentram ~81% da receita (Notebook e Smartphone lideram)
* Centro-Oeste lidera em receita e lucro; margem ≈ 35% e pouco variável entre regiões
* Pico de receita em dez/2025, mas sem tendência clara de crescimento
* Ticket médio (receita por unidade) ≈ R$ 1.858

## 🔭 Próximos passos

* Dashboard no Power BI
* Deploy do Streamlit (Community Cloud)

---

## 🚀 Evoluções Implementadas (Diferenciais)

Este projeto foi evoluído para um nível profissional com:

* ✔ Estrutura modular (funções no ETL)
* ✔ Uso de caminhos dinâmicos (`os.path`)
* ✔ Criação automática de diretórios
* ✔ Dados mais realistas (preço por produto)
* ✔ Simulação de sazonalidade
* ✔ Pipeline reproduzível
* ✔ Dashboard web interativo
* ✔ Organização para portfólio

---

## 🎯 Conclusão

Este projeto demonstra um fluxo completo de análise de dados, desde a geração até a visualização, com foco em aplicação prática e tomada de decisão orientada a dados.

---

## 👨‍💻 Autor

Gabriel Champin
