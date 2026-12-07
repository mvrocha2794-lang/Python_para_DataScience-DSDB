# Exemplo com pandas e biblioteca plotly
import pandas as pd # importa a biblioteca pandas
import plotly.express as px #  importa a biblioteca plotly

df = pd.read_csv('basededados/vendas_industriais_500.csv') # importa a base de dados
print(df.head(5))

# Criando o gráfico de barras com a biblioteca Plotly

# cria um agrupamento de valores do faturamento dos produtos e realiza a soma
dados = df.groupby("produto",as_index=False)["faturamento_rs"].sum() 

# cria a variavel figura para armazenar o gráfico
fig = px.bar(dados,x="produto",y="faturamento_rs",color ="produto", title = "Faturamento total por produto",
             text_auto = True)

# Alterando o tamanho da fonte do grafico
fig.update_layout(
    title_font_size=40,
    xaxis_title_font_size=30,
    yaxis_title_font_size=30,
    xaxis_tickfont_size=26,
    yaxis_tickfont_size=26,
    legend_font_size=26,
    legend_title_font_size=28
)
# atualiza os traços do grafico
fig.update_traces(textfont_size=30)
fig.show()

dados1 = df.groupby("produto",as_index=False)["unidades_vendidas"].sum()
# Grafico de barras horizontal
fig = px.bar(dados1,x="unidades_vendidas",y="produto",color ="produto",orientation="h", 
             title = "Quantidade vendida por produto",color_discrete_sequence=["blue"],
             text_auto = True)
# color_discrete_sequence para definir uma unica cor para o gráfico
fig.show()