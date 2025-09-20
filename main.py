from argparse import Action
import pandas as pd # type: ignore
import streamlit as st # type: ignore
import plotly.express as px # type: ignore

#sequestro legalizado

st.markdown("""
<style>
#Dashboard-de-Análise-de-roupas {
       color: #000000
       }
</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Dashboard da Zara",
    layout="Wide"
)

st.title("Dashboard de Análise de roupas")
st.markdown("**Explore** os dados de produtos da Zara")

@st.cache_data
def load_data():
    df = pd.read_csv("zara.csv", sep=";")
    return df

df = load_data()

price_distribution = px.histogram(
    df,
    x="price",
    nbins=50,
    title="Distribuição de Preços",
    template="plotly_white"
)

st.plotly_chart(price_distribution)
st.dataframe(df)

df = load_data()

df_filtered = df[df["section"].isin(section)]

st.subheader("Principais metricas: ")
col1, col2, col3 = st.columns(3)
col1.metric("total de produtos", len(df_filtered))
col2.metric("junção dos valores dos produtos", (df_filtered['price'].sum(), 2))
col3.metric("média dos preços"),  round(df_filtered['price'].mean(), 2)

promotion = st.sidebar.multiselect(
    "Selecione a Seção de itens promocionais: ",
    options=df['promotion'].unique(),
    options=df['promotion'].unique()
)

section = st.sidebar.multiselect(
    "Selecione a Seção: ",
    options=df['section'].unique(),
    options=df['section'].unique()
)