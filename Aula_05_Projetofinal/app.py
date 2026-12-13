import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Configuração da página Streamlit
st.set_page_config(
    page_title='S&M Analytics - Monitoramento Industrial',
    page_icon='📊',
    layout='wide'
)

st.title('🏭 S&M Analytics - Dashboard Industrial & K-Means')
st.markdown('Aplicação para análise operacional de máquinas industriais e detecção de padrões de falha com agrupamento inteligente.')

# ---------------------------------------------------------
# 1. Carregamento de Dados
# ---------------------------------------------------------
st.sidebar.header('Carregamento de Dados')
uploaded_file = st.sidebar.file_uploader('Upload do arquivo maquinas.csv', type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv('maquinas_industriais_100.csv')
        st.sidebar.info("Usando a base padrão: 'maquinas_industriais_100.csv'")
    except Exception:
        st.error("Por favor, faça o upload do arquivo CSV na barra lateral.")
        st.stop()

# Configuração do número de clusters (K = 2 a 6)
st.sidebar.divider()
st.sidebar.header('Configurações do K-Means')
n_clusters = st.sidebar.slider('Selecione o número de clusters (K):', min_value=2, max_value=6, value=3)

# Visualização da base de dados
with st.expander('👀 Visualizar Base de Dados Completa'):
    st.dataframe(df)

st.divider()

# ---------------------------------------------------------
# 2. Indicadores de Desempenho (KPIs)
# ---------------------------------------------------------
st.header('📊 Indicadores de Desempenho (KPIs)')

# 2. Indicadores de Desempenho (KPIs)
st.header('📊 Indicadores de Desempenho (KPIs)')

total_maquinas = len(df)

maquinas_defeituosas = (
    df['status'].str.strip().str.lower() == 'defeituosa'
).sum()

pct_defeituosas = 0

if total_maquinas > 0:
    pct_defeituosas = (maquinas_defeituosas / total_maquinas) * 100

temp_media = df['temperatura_c'].mean()
corrente_media = df['corrente_a'].mean()
vibracao_media = df['vibracao_mm_s'].mean()

st.write("Total de máquinas:", total_maquinas)
st.write("Máquinas defeituosas:", maquinas_defeituosas)

col1, col2, col3, col4, col5, col6 = st.columns(6)
col1.metric('Total de Máquinas', total_maquinas)
col2.metric('Máquinas Defeituosas', maquinas_defeituosas)
col3.metric('% Defeituosas', f'{pct_defeituosas:.1f}%')
col4.metric('Temp. Média (°C)', f'{temp_media:.1f}')
col5.metric('Corrente Média (A)', f'{corrente_media:.1f}')
col6.metric('Vibração Média (mm/s)', f'{vibracao_media:.1f}')

st.divider()

# ---------------------------------------------------------
# 3. Análise Exploratória de Dados (Gráficos Plotly)
# ---------------------------------------------------------
st.header('📈 Análise Exploratória de Dados')

c1, c2 = st.columns(2)

with c1:
    fig1 = px.pie(
        df, names='status', title='1. Distribuição das Máquinas por Status',
        color='status', color_discrete_map={'Defeituosa': 'red', 'Não defeituosa': 'green'}
    )
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    prod_turno = df.groupby('turno')['producao_unidades'].sum().reset_index()
    fig2 = px.bar(
        prod_turno, x='turno', y='producao_unidades',
        title='2. Produção Total por Turno', color='turno'
    )
    st.plotly_chart(fig2, use_container_width=True)

c3, c4 = st.columns(2)

with c3:
    turno_status = df.groupby(['turno', 'status']).size().reset_index(name='quantidade')
    fig3 = px.bar(
        turno_status, x='turno', y='quantidade', color='status', barmode='group',
        title='3. Quantidade de Máquinas por Turno e Status',
        color_discrete_map={'Defeituosa': 'red', 'Não defeituosa': 'green'}
    )
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    fig4 = px.scatter(
        df, x='vibracao_mm_s', y='temperatura_c', color='status',
        title='4. Relação Vibração vs. Temperatura (por Status)',
        color_discrete_map={'Defeituosa': 'red', 'Não defeituosa': 'green'},
        hover_data=['producao_unidades', 'corrente_a']
    )
    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# ---------------------------------------------------------
# 4. Machine Learning - Agrupamento K-Means
# ---------------------------------------------------------
st.header('🤖 Aprendizado de Máquina - Agrupamento com K-Means')

features = ['producao_unidades', 'vibracao_mm_s', 'corrente_a', 'temperatura_c']

# Padronização dos dados com StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[features])

# Treinamento do modelo K-Means
kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)
df['cluster'] = df['cluster'].astype(str)

c5, c6 = st.columns(2)

with c5:
    fig5 = px.scatter(
        df, x='vibracao_mm_s', y='temperatura_c', color='cluster',
        title=f'5. Relação Vibração vs. Temperatura (K = {n_clusters} Clusters)',
        hover_data=['status', 'producao_unidades', 'corrente_a']
    )
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    cluster_status = df.groupby(['cluster', 'status']).size().reset_index(name='quantidade')
    fig6 = px.bar(
        cluster_status, x='cluster', y='quantidade', color='status', barmode='group',
        title='6. Distribuição de Status por Cluster',
        color_discrete_map={'Defeituosa': 'red', 'Não defeituosa': 'green'}
    )
    st.plotly_chart(fig6, use_container_width=True)

# Tabela com as médias dos clusters
st.subheader('📋 Características Operacionais Médias de Cada Cluster')
cluster_means = df.groupby('cluster')[features].mean().reset_index()
st.dataframe(cluster_means)

st.divider()

# ---------------------------------------------------------
# 5. Análise e Respostas do Projeto
# ---------------------------------------------------------
with st.expander('💡 Análise e Respostas às Perguntas do Projeto (Manutenção Preditiva)'):
    st.markdown("""
    1. **Cluster com Maior Concentração de Falhas:** O cluster com maiores médias de vibração e temperatura concentra as máquinas defeituosas.
    2. **Características Predominantes:** Vibração elevada (> 15 mm/s) e altas temperaturas (> 75°C).
    3. **Equipamentos em Risco:** Existem máquinas 'Não defeituosas' dentro do grupo de falhas, indicando degradação inicial.
    4. **Comparativo de K:** O valor $K=3$ oferece a melhor interpretação operacional (Normal, Alerta e Crítico).
    5. **Manutenção Preditiva:** Permite intervir e agendar reparos assim que a máquina entra no grupo de Alerta, antes de quebrar.
    """)