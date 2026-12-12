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
    maquinas_defeituosas = len (def[df])