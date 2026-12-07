# Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

# grafico donut chart

dados = df.groupby("mes",as_index=False)["faturamento_rs"].sum()
dados = dados.sort_values("mes")
fig = px.line(dados, x = "mes",y = "faturamento_rs",markers = True,
               title = "Evolução mensal do faturamento")
fig.show()
