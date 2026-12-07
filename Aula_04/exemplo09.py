# Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

# grafico histograma
fig = px.histogram(df, x = 'unidades_vendidas',nbins =20, title = "Distribuição das quantidades vendidas")
fig.show()