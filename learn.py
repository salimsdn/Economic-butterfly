import numpy as np
import plotly.graph_objects as go
import streamlit as st

import formulas as fx


def quiz(question, options, right, why):
    answer = st.radio(question, options, index=None)
    if answer:
        (st.success if answer == right else st.error)(why)


def number(label, value):
    return st.number_input(label, value=float(value), min_value=0.0)


def aggregates():
    quiz("Is flour bought by a baker counted again in GDP?", ["Yes", "No"], "No",
         "It is intermediate consumption. Counting it again would be double counting.")
    st.subheader("Production approach")
    st.latex(r"GDP = \sum (Output - IC) + VAT + Import\ duties")
    y = fx.gdp_production(number("Output", 1000), number("Intermediate consumption (IC)", 400),
                          number("VAT", 90), number("Import duties", 30))
    st.metric("GDP (billion DA)", f"{y:,.1f}")
    st.subheader("Expenditure approach")
    st.latex(r"GDP = C + G + GFCF + \Delta Stocks + X - M")
    e = fx.gdp_expenditure(number("C: household consumption", 400),
                           number("G: government consumption", 150),
                           number("GFCF: investment", 160),
                           st.number_input("Change in stocks", value=10.0),
                           number("X: exports", 200), number("M: imports", 200))
    st.metric("GDP (billion DA)", f"{e:,.1f}")
    st.subheader("From GDP to national income")
    st.latex(r"GNP = GDP + \text{factor income received} - \text{paid}")
    st.latex(r"NNP = GNP - depreciation \qquad NI = NNP - indirect\ taxes + subsidies")
    gnp = e + number("Factor income from abroad", 20) - number("Factor income paid abroad", 50)
    nnp = gnp - number("Depreciation", 80)
    ni = nnp - number("Indirect taxes", 120) + number("Subsidies", 40)
    st.write(f"GNP = **{gnp:,.1f}**, NNP = **{nnp:,.1f}**, national income = **{ni:,.1f}**")


def classical():
    quiz("For the classics, the money supply doubles. Real output...",
         ["doubles", "does not change"], "does not change",
         "Money is neutral: only the price level changes.")
    st.subheader("Labour market")
    st.latex(r"Y = A\sqrt{N} \qquad \frac{W}{P} = \frac{A}{2\sqrt{N}} \qquad N_s = s\,\frac{W}{P}")
    a = st.slider("A: technology", 5.0, 30.0, 10.0)
    s = st.slider("s: labour supply response", 1.0, 20.0, 4.0)
    w, n, y = fx.classical_labour(a, s)
    st.write(f"Real wage **{w:.2f}**, employment **{n:.2f}**, full-employment output **{y:.2f}**")
    st.subheader("Savings and investment")
    st.latex(r"S(r) = s_0 + s_1 r \qquad I(r) = i_0 - i_1 r \qquad S = I")
    r, saved = fx.classical_interest(number("s0", 20), st.number_input("s1", value=5.0, min_value=0.1),
                                     number("i0", 100), number("i1", 3))
    st.write(f"Interest rate **{r:.2f}%**, savings = investment = **{saved:.2f}**")
    st.subheader("Quantity theory of money")
    st.latex(r"MV = PY")
    p = fx.price_level(number("M: money supply", 100), number("V: velocity", 4), y)
    st.metric("Price level P", f"{p:.2f}", f"nominal wage {w * p:.2f}", delta_color="off")


def keynesian():
    quiz("G and lump-sum taxes both rise by 100 (closed economy). Income...",
         ["does not change", "rises by 100"], "rises by 100",
         "This is the balanced budget multiplier, equal to 1.")
    st.latex(r"C = C_0 + cY_d \qquad Y_d = Y - T + TR \qquad T = T_0 + tY")
    st.latex(r"Y^* = \frac{C_0 - cT_0 + cTR + I + G + X - M_0}{1 - c(1-t) + m}")
    c0 = number("C0: autonomous consumption", 100)
    c = st.slider("c: marginal propensity to consume", 0.1, 0.95, 0.75)
    i, g = number("I: investment", 150), number("G: government spending", 200)
    t0, t = number("T0: lump-sum tax", 100), st.slider("t: tax rate", 0.0, 0.5, 0.0)
    tr = number("TR: transfers", 0)
    st.caption("Leave the next three at zero for a closed economy.")
    x, m0 = number("X: exports", 0), number("M0: autonomous imports", 0)
    m = st.slider("m: marginal propensity to import", 0.0, 0.5, 0.0)
    y, k = fx.keynes(c0, c, i, g, t0, t, tr, x, m0, m)
    st.metric("Equilibrium income Y*", f"{y:,.1f}")
    st.write(f"Multipliers: spending **{k:.2f}**, lump-sum tax **{-c * k:.2f}**, "
             f"transfers **{c * k:.2f}**")
    full = number("Full-employment income", 1600)
    gap = (full - y) / k
    st.write("Output gap: " + (f"raise G by **{gap:,.1f}** to reach full employment."
             if gap > 0 else f"cut G by **{-gap:,.1f}** to remove the inflationary gap."))
    line = np.linspace(0, max(y, full, 1) * 1.3, 50)
    demand = y + (line - y) * (1 - 1 / k)
    fig = go.Figure()
    fig.add_scatter(x=line, y=line, name="45° line")
    fig.add_scatter(x=line, y=demand, name="Aggregate demand")
    fig.add_vline(x=full, line_dash="dot")
    fig.update_layout(xaxis_title="Income", yaxis_title="Demand")
    st.plotly_chart(fig)


LESSONS = {
    "Chapter 1: economic aggregates": aggregates,
    "Chapter 2: classical equilibrium": classical,
    "Chapter 3: Keynesian equilibrium": keynesian,
}
