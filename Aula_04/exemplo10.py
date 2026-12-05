# Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

# grafico histograma para todos os produtos
fig = px.histogram(df, x = 'unidades_vendidas', color = 'produto',nbins =20, barmode="overlay",
                    title = "Distribuição das quantidades vendidas",opacity = 0.7)

fig.show()