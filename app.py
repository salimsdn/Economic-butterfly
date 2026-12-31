import plotly.graph_objects as go
import streamlit as st

from learn import LESSONS
from model import CHANGES, divergence, simulate

st.set_page_config(page_title="Economic Butterfly", layout="wide")


def experiment():
    st.title("Economic Butterfly")
    st.write("Two identical economies. Only one receives the change. What happens next?")
    with st.sidebar:
        change = st.selectbox("Change in world B", list(CHANGES), index=1,
                              format_func=lambda k: CHANGES[k][0])
        size = st.number_input("Size", 0.0, 100.0, CHANGES[change][1], key=change)
        months = st.slider("Months to simulate", 12, 72, 60)
        start = st.slider("Month of the change", 1, months, min(13, months))
        seed = st.number_input("Random seed", 0, 9999, 1)

    a = simulate(seed, months)
    b = simulate(seed, months, change, size, start)
    shown = st.slider("Show results up to month", 1, months, months)

    LABELS = {
        "gdp": "GDP (units produced)", "inflation": "Inflation (% a year)",
        "unemployment": "Unemployment (%)", "consumption": "Household spending",
        "investment": "Business investment", "public_debt": "Public debt",
        "policy_rate": "Policy rate (%)", "gini": "Savings inequality (Gini)",
    }
    columns = st.columns(2)
    for n, (key, label) in enumerate(LABELS.items()):
        fig = go.Figure()
        fig.add_scatter(x=a.month[:shown], y=a[key][:shown], name="World A")
        fig.add_scatter(x=b.month[:shown], y=b[key][:shown], name="World B",
                        line=dict(dash="dot"))
        fig.update_layout(title=label, height=280, margin=dict(l=10, r=10, t=40, b=10))
        columns[n % 2].plotly_chart(fig)

    st.subheader("Order in which the two worlds separate")
    table = divergence(a[:shown], b[:shown])
    if table.empty:
        st.write("The two worlds are still the same.")
    else:
        st.dataframe(table, hide_index=True)
        st.caption("This shows timing, not proof that one variable caused the next.")
    st.caption("A teaching model with invented parameters. It is not a forecast.")


page = st.sidebar.radio("Page", ["The experiment", "Course"])
if page == "The experiment":
    experiment()
else:
    st.title("Course")
    lesson = st.selectbox("Chapter", list(LESSONS))
    st.header(lesson)
    LESSONS[lesson]()
