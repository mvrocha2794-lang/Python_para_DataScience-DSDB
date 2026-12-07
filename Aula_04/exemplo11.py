# Exemplo 11 boxplot
# Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

fig = px.box(df, x ='produto',y = 'faturamento_rs',color = 'produto',points = 'outliers',
             title = "Distribuição do faturamento por produto")

fig.show()