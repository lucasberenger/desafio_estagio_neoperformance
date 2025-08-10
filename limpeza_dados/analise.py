import pandas as pd

df = pd.read_excel("data/ObjetosTeca_tratado.xlsx")

faturamento_mensal = df.groupby(['Mês', 'Objeto'])['Receita'].sum().reset_index()

faturamento_total_por_produto = faturamento_mensal.groupby('Objeto')['Receita'].sum().reset_index()
top5_produtos = faturamento_total_por_produto.nlargest(5, 'Receita')

print(f"Top 5 produtos com maior faturamento mensal: \n{top5_produtos}")

cliques_mensal = df.groupby(['Objeto'])['Cliques'].sum().reset_index()
top5_produtos_menos_cliques = cliques_mensal.nsmallest(5, 'Cliques')

print(f"Top 5 produtos com menos cliques mensais: \n{top5_produtos_menos_cliques}")


agrupado_ano = df.groupby('Objeto').agg({
    'Receita': 'sum',
    'Conversões': 'sum'
}).reset_index()


agrupado_ano['Receita_media_por_transacao'] = agrupado_ano.apply(
    lambda row: row['Receita'] / row['Conversões'] if row['Conversões'] > 0 else 0,
    axis=1
)


top5_valor_medio = agrupado_ano.nlargest(5, 'Receita_media_por_transacao')

print(f"Top 5 produtos com o melhor valor medio: \n{top5_valor_medio}")


df["Taxa Conversão"] = (df["Conversões"] / df["Cliques"]) * 100
df["Taxa Conversão"] = df["Taxa Conversão"].fillna(0)

limiar_cliques = df["Cliques"].quantile(0.75)     
limiar_conversao = df["Taxa Conversão"].quantile(0.25) 
limiar_receita = df["Receita"].quantile(0.25)     


produtos_problema = df[
    (df["Cliques"] >= limiar_cliques) &
    ((df["Taxa Conversão"] <= limiar_conversao) | (df["Receita"] <= limiar_receita))
]

top_produtos_com_problema = produtos_problema["Objeto"].value_counts().reset_index()

print(f"Top 5 produtos com um numero alto de cliques mas baixa conversao: \n {top_produtos_com_problema}")
