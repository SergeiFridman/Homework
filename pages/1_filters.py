import streamlit as st

st.header("Filters")

df = st.session_state['df']

selected_city = st.selectbox(
    'Выберите город:',
    df.city.unique()
)
selected_category = st.multiselect(
    "Выберите категории товаров:",
    df['category'].unique()
)
profit_range = st.slider(
    'Выберите диапазон прибыли:',
    min_value=int(df['profit'].min()),
    max_value=int(df['profit'].max()),
    value=(1000, 5000),
    step=100
)
card = st.checkbox("Card")
transfer = st.checkbox("Transfer")
payment_type = []
if card:
    payment_type.append("Card")
if transfer:
    payment_type.append("Transfer")
if payment_type:
    df = df[df['payment_type'].isin(payment_type)]

st.session_state['filters'] = {
    'city': selected_city,
    'category': selected_category,
    'profit_range': profit_range,
    'payment_types': payment_type
}