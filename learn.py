import numpy as np
import plotly.graph_objects as go
import streamlit as st

import formulas as fx
from texts import tr


def quiz(question, options, right, why):
    answer = st.radio(tr(question), options, index=None, format_func=tr)
    if answer:
        (st.success if answer == right else st.error)(tr(why))


def number(label, value):
    return st.number_input(tr(label), value=float(value), min_value=0.0)


def aggregates():
    quiz("Is flour bought by a baker counted again in GDP?", ["Yes", "No"], "No",
         "It is intermediate consumption. Counting it again would be double counting.")
    st.subheader(tr("Production approach"))
    st.latex(r"GDP = \sum (Output - IC) + VAT + Import\ duties")
    y = fx.gdp_production(number("Output", 1000), number("Intermediate consumption (IC)", 400),
                          number("VAT", 90), number("Import duties", 30))
    st.metric(tr("GDP (billion DA)"), f"{y:,.1f}")
    st.subheader(tr("Expenditure approach"))
    st.latex(r"GDP = C + G + GFCF + \Delta Stocks + X - M")
    e = fx.gdp_expenditure(number("C: household consumption", 400),
                           number("G: government consumption", 150),
                           number("GFCF: investment", 160),
                           st.number_input(tr("Change in stocks"), value=10.0),
                           number("X: exports", 200), number("M: imports", 200))
    st.metric(tr("GDP (billion DA)"), f"{e:,.1f}")
    st.subheader(tr("From GDP to national income"))
    st.latex(r"GNP = GDP + \text{factor income received} - \text{paid}")
    st.latex(r"NNP = GNP - depreciation \qquad NI = NNP - indirect\ taxes + subsidies")
    gnp = e + number("Factor income from abroad", 20) - number("Factor income paid abroad", 50)
    nnp = gnp - number("Depreciation", 80)
    ni = nnp - number("Indirect taxes", 120) + number("Subsidies", 40)
    st.write(f"{tr('GNP, NNP, national income')}: **{gnp:,.1f}** / **{nnp:,.1f}** / **{ni:,.1f}**")


def classical():
    quiz("For the classics, the money supply doubles. Real output...",
         ["doubles", "does not change"], "does not change",
         "Money is neutral: only the price level changes.")
    st.subheader(tr("Labour market"))
    st.latex(r"Y = A\sqrt{N} \qquad \frac{W}{P} = \frac{A}{2\sqrt{N}} \qquad N_s = s\,\frac{W}{P}")
    a = st.slider(tr("A: technology"), 5.0, 30.0, 10.0)
    s = st.slider(tr("s: labour supply response"), 1.0, 20.0, 4.0)
    w, n, y = fx.classical_labour(a, s)
    st.write(f"{tr('Real wage, employment, output')}: **{w:.2f}** / **{n:.2f}** / **{y:.2f}**")
    st.subheader(tr("Savings and investment"))
    st.latex(r"S(r) = s_0 + s_1 r \qquad I(r) = i_0 - i_1 r \qquad S = I")
    r, saved = fx.classical_interest(number("s0", 20), st.number_input(tr("s1"), value=5.0, min_value=0.1),
                                     number("i0", 100), number("i1", 3))
    st.write(f"{tr('Interest rate (%), savings = investment')}: **{r:.2f}** / **{saved:.2f}**")
    st.subheader(tr("Quantity theory of money"))
    st.latex(r"MV = PY")
    p = fx.price_level(number("M: money supply", 100), number("V: velocity", 4), y)
    st.metric(tr("Price level, nominal wage"), f"{p:.2f} / {w * p:.2f}")


def keynesian():
    quiz("G and lump-sum taxes both rise by 100 (closed economy). Income...",
         ["does not change", "rises by 100"], "rises by 100",
         "This is the balanced budget multiplier, equal to 1.")
    st.latex(r"C = C_0 + cY_d \qquad Y_d = Y - T + TR \qquad T = T_0 + tY")
    st.latex(r"Y^* = \frac{C_0 - cT_0 + cTR + I + G + X - M_0}{1 - c(1-t) + m}")
    c0 = number("C0: autonomous consumption", 100)
    c = st.slider(tr("c: marginal propensity to consume"), 0.1, 0.95, 0.75)
    i, g = number("I: investment", 150), number("G: government spending", 200)
    t0, t = number("T0: lump-sum tax", 100), st.slider(tr("t: tax rate"), 0.0, 0.5, 0.0)
    transfers = number("TR: transfers", 0)
    st.caption(tr("Leave the next three at zero for a closed economy."))
    x, m0 = number("X: exports", 0), number("M0: autonomous imports", 0)
    m = st.slider(tr("m: marginal propensity to import"), 0.0, 0.5, 0.0)
    y, k = fx.keynes(c0, c, i, g, t0, t, transfers, x, m0, m)
    st.metric(tr("Equilibrium income Y*"), f"{y:,.1f}")
    st.write(f"{tr('Multipliers: spending, tax, transfers')}: **{k:.2f}** / **{-c * k:.2f}** / **{c * k:.2f}**")
    full = number("Full-employment income", 1600)
    gap = (full - y) / k
    st.write(f"{tr('Change in G needed to close the gap')}: **{gap:+,.1f}**")
    line = np.linspace(0, max(y, full, 1) * 1.3, 50)
    demand = y + (line - y) * (1 - 1 / k)
    fig = go.Figure()
    fig.add_scatter(x=line, y=line, name=tr("45° line"))
    fig.add_scatter(x=line, y=demand, name=tr("Aggregate demand"))
    fig.add_vline(x=full, line_dash="dot")
    fig.update_layout(xaxis_title=tr("Income"), yaxis_title=tr("Demand"))
    st.plotly_chart(fig)


LESSONS = {
    "Chapter 1: economic aggregates": aggregates,
    "Chapter 2: classical equilibrium": classical,
    "Chapter 3: Keynesian equilibrium": keynesian,
}
