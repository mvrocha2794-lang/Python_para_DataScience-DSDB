import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Configuração da página Streamlit 
st.set_page_config(
   page_title='s&m Analitytics - Monitoramento industrial',
   page_icon = '📊',
   layout='wide'
)

st.title('🏭 S&M Analytics - Dashboard Industrial & K-Means')
st.markdown('Aplicação para análise operacional de máquinas industriais e detecção de padrões de falha com agrupamento inteligente')

# 1 Carregamento dos dados
st.sidebar.header('Carregamento de Dados')
uploaded_file = st.sidebar.file_uploader('Upload do arquivo maquinas.csv', type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try: 
        df = pd.read_csv('maquinas_industriais_100.csv')
st.sidebar.info('maquinas_industriais_100.csv')
    except Exception:
st.error("Por favor, faça o upload do arquivo 'maquinas.csv' na barra lateral")
st.stop()

    # Visualização inicial dos dados
    with st.expander('👀 visualizar Base de Dados'):
st.dataframe(df)

st.divider()

# 2 Indicadores de Desempenho (KPIs)
st.header ('📊 indicadores de Desempenho (KPIs)')

# Cálculos dos indicadores 
total_maquinas = len(df)
maquinas_defeituosas = len (df[df['status'] =='Defeituosa'])
pct_defeituosas = (maquinas_defeituosas / total_maquinas * 100) if total_maquinas > 0 else 0
temp_media = df['temperatura'].mean()
corrente_media = df['corrente_eletrica'].mean()
vibracão_media = df['vibracao'].mean()

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric('Total de Máquinas', total_maquinas)
col2.metric('Máquinas Defeituosas', maquinas_defeituosas)
col3.metric('% Defeituosas', f'{pct_defeituosas_media:.1f}')
col4.metric('tem. Média (°C)', f'{temp_media:1f}')
col5.metric('Corrente Média(A)', f'{corrente_media:.1f}')
col6.metric('vibração Média (mm/s)', f'{vibracão_media:.1f}')

st.divider()

# Visualização dos Dados (Gráficos Plotly)
st.header('📈 Análise Exploratória de Dados')

c1, c2 = st.columns(2)

    with c1:
    #gráfico 1 : Pizza - Distribuição por status
    fig1 = px.pie(
        df, names='status', title='Distribuição das Máquinas por Status',
        color='status', color_discrete_map={'Defeituosa': 'red', 'Não defeituosa': 'green'}
    )
st.plotly_chart(fig1, use_container_width=True)

    with c2:
        # Gráfico 2: Barras - Produção total por turno
        prod_turno = df.groupby('turno')['producao_unidades'].sum().reset_index()
        fig2 = px.bar(
            prod_turno, x='turno' , y='producao_unidades',
            title= 'Produção Total por Turno', color='turno'
        )

st.plotly_chart(fig2, use_container_width=True)

c3, c4 = st.columns(2)



