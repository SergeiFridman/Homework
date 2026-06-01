import streamlit as st
import matplotlib.pyplot as plt

st.header("Charts")

df = st.session_state['df']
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

# график уже из df_filtered
category_counts = df_filtered['category'].value_counts()

fig1, ax1 = plt.subplots()
ax1.bar(category_counts.index, category_counts.values)
ax1.set_xlabel('категория товаров')
ax1.set_ylabel('Число покупок')
ax1.set_title('Распределение покупок по категориям')
st.pyplot(fig1)

st.line_chart(df['profit'])

fig2, ax2 = plt.subplots()

ax2.plot(df['profit'])
ax2.set_title("Profit trend")
ax2.set_xlabel("Index")
ax2.set_ylabel("Profit")

st.pyplot(fig2)