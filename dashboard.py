import streamlit as st
import pandas as pd

st.title("Immune Cell Count Analysis Dashboard")

st.header("Part 2: Data Overview")
st.write("Summary table of relative frequencies of each cell population.")
df_freq = pd.read_csv('cell_frequencies.csv')
st.dataframe(df_freq)

st.header("Part 3: Statistical Analysis")
st.write("Comparison of cell population relative frequencies between responders and non-responders for melanoma patients on miraclib (PBMC samples).")

stats_df = pd.read_csv('statistical_analysis.csv')
st.dataframe(stats_df)

st.write("Boxplots for each population:")
populations = ['b_cell', 'cd8_t_cell', 'cd4_t_cell', 'nk_cell', 'monocyte']
for pop in populations:
    st.subheader(f"{pop.replace('_', ' ').title()}")
    st.image(f'{pop}_boxplot.png')

st.header("Part 4: Data Subset Analysis")
st.write("Analysis of melanoma PBMC samples at baseline treated with miraclib.")
with open('subset_analysis.txt', 'r') as f:
    content = f.read()
st.text(content)