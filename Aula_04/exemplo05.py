 # Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

# grafico donut chart

dados = df.groupby("produto",as_index=False)["unidades_vendidas"].sum()

fig = px.pie(dados,names = "produto",values = "unidades_vendidas", hole = 0.5,
              title = "Distribuição das unidades vendidas")


fig.show()