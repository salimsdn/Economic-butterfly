import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from learn import LESSONS
from model import CHANGES, divergence, simulate
from texts import LANGS, tr

A_COLOR, B_COLOR = "#8a9199", "#00695c"
LABELS = {
    "gdp": "GDP (units produced)", "inflation": "Inflation (% a year)",
    "unemployment": "Unemployment (%)", "consumption": "Household spending",
    "investment": "Business investment", "public_debt": "Public debt",
    "policy_rate": "Policy rate (%)", "gini": "Savings inequality (Gini)",
}

st.set_page_config(page_title="Economic Butterfly", layout="wide")
lang = st.sidebar.selectbox("Language / Langue / اللغة", LANGS, key="lang")
if lang == "العربية":
    st.markdown("<style>.stMain, [data-testid='stSidebarContent'] {direction: rtl;}"
                ".stPlotlyChart, .katex, [data-testid='stSlider'] {direction: ltr;}</style>",
                unsafe_allow_html=True)


def csv_button(table, name):
    st.download_button(tr("Download results (CSV)"), table.to_csv(index=False).encode("utf-8-sig"),
                       name, "text/csv", type="primary")


def experiment():
    st.title("Economic Butterfly")
    st.write(tr("Two identical economies. Only one receives the change. What happens next?"))
    with st.sidebar:
        change = st.selectbox(tr("Change in world B"), list(CHANGES), index=1,
                              format_func=lambda k: tr(CHANGES[k][0]))
        size = st.number_input(tr("Size"), 0.0, 100.0, CHANGES[change][1], key=f"size_{change}")
        months = st.slider(tr("Months to simulate"), 12, 72, 60)
        start = st.slider(tr("Month of the change"), 1, months, min(13, months))
        seed = st.number_input(tr("Random seed"), 0, 9999, 1)

    a = simulate(seed, months)
    b = simulate(seed, months, change, size, start)
    shown = st.slider(tr("Show results up to month"), 1, months, months)
    a_shown, b_shown = a[:shown], b[:shown]

    for col, key in zip(st.columns(3), ["gdp", "unemployment", "inflation"]):
        col.metric(f"{tr(LABELS[key])} · {tr('World B')}", f"{b_shown[key].iloc[-1]:,.1f}",
                   f"{b_shown[key].iloc[-1] - a_shown[key].iloc[-1]:+,.1f}", delta_color="off")
    csv_button(pd.concat([a_shown.assign(world="A"), b_shown.assign(world="B")]),
               f"butterfly_seed{seed}.csv")

    columns = st.columns(2)
    for n, (key, label) in enumerate(LABELS.items()):
        fig = go.Figure()
        fig.add_scatter(x=a_shown.month, y=a_shown[key], name=tr("World A"), line_color=A_COLOR)
        fig.add_scatter(x=b_shown.month, y=b_shown[key], name=tr("World B"), line_color=B_COLOR)
        if change != "none" and start <= shown:
            fig.add_vline(x=start, line_dash="dot", line_width=1)
        fig.update_layout(title=tr(label), height=270, margin=dict(l=10, r=10, t=40, b=10),
                          legend=dict(orientation="h"))
        columns[n % 2].plotly_chart(fig)

    st.subheader(tr("Order in which the two worlds separate"))
    table = divergence(a_shown, b_shown)
    if table.empty:
        st.write(tr("The two worlds are still the same."))
    else:
        st.dataframe(table, hide_index=True)
        st.caption(tr("This shows timing, not proof that one variable caused the next."))

    st.subheader(tr("Average over 20 seeds"))
    if st.button(tr("Run it")) and start <= months:
        keys = ["gdp", "unemployment", "inflation"]
        gaps = pd.DataFrame([
            (simulate(s, months, change, size, start)[keys] - simulate(s, months)[keys])
            [start - 1:].mean() for s in range(20)])
        summary = gaps.agg(["mean", "min", "max"]).T
        summary.index = [tr(LABELS[k]) for k in keys]
        summary.columns = [tr("average"), tr("lowest"), tr("highest")]
        st.caption(tr("World B minus world A, average of the months after the change"))
        st.dataframe(summary.round(2))
    st.caption(tr("A teaching model with invented parameters. It is not a forecast."))


page = st.sidebar.radio(tr("Page"), ["Simulation", "Course"], format_func=tr)
if page == "Simulation":
    experiment()
else:
    st.title(tr("Course"))
    lesson = st.selectbox(tr("Chapter"), list(LESSONS), format_func=tr)
    st.header(tr(lesson))
    LESSONS[lesson]()
