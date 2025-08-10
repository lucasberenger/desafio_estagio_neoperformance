import pandas as pd
import numpy as np
from rapidfuzz import process, fuzz

df = pd.read_excel("data/ObjetosTeca.xlsx")


df["Data"] = df["Data"].astype(str).str.strip().str.replace("-", "/", regex=False)
df["Ano"] = df["Data"].str.split("/").str[2]


meses = {
    1: "Janeiro", 2: "Fevereiro", 3: "Março", 4: "Abril", 5: "Maio", 6: "Junho",
    7: "Julho", 8: "Agosto", 9: "Setembro", 10: "Outubro", 11: "Novembro", 12: "Dezembro"
}

def formatar_mes(data_str):
    if pd.isna(data_str) or not str(data_str).strip():
        return np.nan
    partes = str(data_str).split("/")
    if len(partes) < 2:
        return np.nan
    try:
        mes_int = int(partes[1])
        return meses.get(mes_int, f"Mês {mes_int}")
    except:
        return np.nan

df["Mês"] = df["Data"].apply(formatar_mes)


produtos = pd.read_excel("data/ObjetosTeca.xlsx", sheet_name="SKUS")
nomes_certos = produtos["Nome"].dropna().str.strip().str.lower().to_list()


def corrigir_nome(name, choices, limite=65):
    if pd.isna(name):
        return name
    nome_str = str(name).strip().lower()
    resultado = process.extractOne(nome_str, choices, scorer=fuzz.ratio)
    return resultado[0] if resultado and resultado[1] >= limite else nome_str

df["Objeto"] = df["Objeto"].apply(lambda x: corrigir_nome(x, nomes_certos))

def limpar_converter(col, tipo='float'):
    s = df[col].astype(str).str.strip()
    s = s.str.replace(' ', '')
    s = s.str.replace(',', '.')
    s = s.str.replace(r'[^\d.-]', '', regex=True) 
    numeric = pd.to_numeric(s, errors='coerce').fillna(0)
    return numeric.astype(int) if tipo == 'int' else numeric


for col in ['Cliques', 'Conversões']:
    df[col] = limpar_converter(col, 'int')

for col in ['Receita', 'Ticket médio']:
    df[col] = limpar_converter(col, 'float')

df['ROAS'] = df['ROAS'].astype(str).str.replace(',', '.')
df['ROAS'] = pd.to_numeric(df['ROAS'], errors='coerce').round(2)

df["Ticket médio"] = df['Ticket médio'].round(2)


df['Investido'] = pd.to_numeric(df['Investido'], errors='coerce').fillna(0)
df['Investido_formatado'] = df['Investido'].apply(
    lambda x: f'R$ {x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
)

df.to_excel("data/ObjetosTeca_tratado.xlsx", index=False)
