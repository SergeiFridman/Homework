import streamlit as st
import pandas as pd

st.header('Homework19, Sergei')
st.subheader('main page')

# streamlit run app.py

uploaded_file = st.file_uploader("Загрузите данные *.csv или *.xlsx", type=["csv", "xls", "xlsx"])

if uploaded_file:
    st.session_state['df'] = pd.read_csv(uploaded_file)

if 'df' not in st.session_state:
    st.warning("Сначала загрузите файл")
    st.stop()

df = st.session_state['df']

# Фильтр поиска товара по имени
search = st.text_input("Поиск товара")
if search:
    df = df[df['product_name'].str.contains(search, case=False, na=False)]


# Фильтры из session_state

filters = st.session_state.get('filters', {})

df_filtered = df.copy()

if filters.get('city'):
    df_filtered = df_filtered[df_filtered['city'] == filters['city']]

if filters.get('category'):
    df_filtered = df_filtered[df_filtered['category'].isin(filters['category'])]

if filters.get('profit_range'):
    min_p, max_p = filters['profit_range']
    df_filtered = df_filtered[
        (df_filtered['profit'] >= min_p) &
        (df_filtered['profit'] <= max_p)
    ]

if filters.get('payment_types'):
    df_filtered = df_filtered[
        df_filtered['payment_type'].isin(filters['payment_types'])
    ]

# 3. Вывод

st.dataframe(df_filtered)

st.write(f"Строк: {df_filtered.shape[0]}, колонок: {df_filtered.shape[1]}")
st.write("Колонки:", ", ".join(df.columns))