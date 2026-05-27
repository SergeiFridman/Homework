import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

@st.cache_data
def load_data(file):
    return pd.read_csv(file)

first_name = st.selectbox('Выберите себе имя', ['Сергей','Ктулху','Пятачок',])
st.title(f"Домашнее задание {first_name}")
uploaded_file = st.file_uploader("Загрузите данные *.csv или *.xlsx", type=["csv", "xls", "xlsx"])

if uploaded_file:
    st.subheader('Загруженные данные')
    # df = pd.read_csv(uploaded_file)
    df = load_data(uploaded_file)
    st.write(f"Количество строк: {df.shape[0]}, столбцов: {df.shape[1]}")
    st.dataframe(df.head(10))

    category = st.selectbox('Выберите категорию:', df.category.unique())
    filtered = df[df['category'] == category]
    st.dataframe(filtered)

    range = st.slider('Выбрать дипазон цены товара:', min_value=0, max_value=2500, value=(100, 500), step=200)
    discount = st.checkbox('Отображать товары со скидкой')
    filtered = df[
        (df['unit_price'] >= range[0]) &
        (df['unit_price'] <= range[1])
        ]

    if discount:
        filtered = filtered[df.discount > 0]

    st.dataframe(filtered)

    csv = filtered.to_csv(index=False)

    st.download_button(
        label="Скачать данные",
        data=csv,
        file_name="filtered_data.csv",
        mime="text/csv"
    )

    fig1, ax1 = plt.subplots()
    ax1.hist(filtered.customer_age)
    ax1.set_xlabel('Возраст')
    ax1.set_ylabel('Количество')
    ax1.set_title('Покупатели по возрастам')
    st.pyplot(fig1)

    fig2, ax2 = plt.subplots()
    ax2.bar(filtered['city'].value_counts().index, filtered['city'].value_counts().values)
    ax2.set_xlabel('Город')
    ax2.set_ylabel('Число покупок')
    ax2.set_title('Распределение покупок по городам')
    st.pyplot(fig2)

    df['order_date'] = pd.to_datetime(df['order_date'])
    monthly = df.set_index('order_date').resample('ME')['profit'].sum()
    fig3, ax3 = plt.subplots()
    ax3.plot(monthly.index, monthly.values)
    ax3.tick_params(axis='x', rotation=45)
    ax3.set_xlabel('Дата')
    ax3.set_ylabel('Прибыль')
    ax3.set_title('График роста прибыли по месяцам')
    st.pyplot(fig3)

    orders = df.groupby('manager')['order_id'].count()
    profit = df.groupby('manager')['profit'].sum()
    labels = orders.index

    fig4, ax4 = plt.subplots()

    # внешний круг (profit)
    ax4.pie(
        profit.values,
        radius=1.0,
        labels=labels,
        autopct='%1.0f',
        startangle=90
    )

    # внутренний круг (orders)
    ax4.pie(
        orders.values,
        radius=0.6,
        labels=None,
        autopct='%1.0f',
        startangle=90
    )

    # легенда (ключевой момент)
    legend_labels = ['Profit (outer circle)', 'Orders (inner circle)']
    ax4.legend(legend_labels, loc='lower right')

    centre_circle = plt.Circle((0, 0), 0.40, fc='white')
    fig4.gca().add_artist(centre_circle)
    ax4.set_title('Orders vs Profit by Manager')
    fig4.subplots_adjust(bottom=-2)
    st.pyplot(fig4)