"""A small agent-based economy. One period is one month."""
import numpy as np
import pandas as pd

N_H, N_F, A = 300, 15, 10.0  # households, firms, output per worker

# name: (label, default size in percent or points)
CHANGES = {
    "none": ("No change", 0.0),
    "price": ("One firm raises its price (%)", 3.0),
    "energy": ("Energy price rises (%)", 30.0),
    "demand": ("Households cut spending (%)", 10.0),
    "productivity": ("Productivity falls (%)", 5.0),
    "exports": ("Foreign demand falls (%)", 30.0),
    "tax": ("Profit tax rises (points)", 10.0),
    "spending": ("Government spending falls (%)", 20.0),
    "rate": ("Central bank adds to its rate (points)", 3.0),
    "bank": ("Bank loses part of its capital (%)", 60.0),
}


def simulate(seed=1, months=60, change="none", size=0.0, start=13):
    if change not in CHANGES:
        raise ValueError("unknown change")
    if months < 1 or size < 0 or start < 1:
        raise ValueError("months and start must be at least 1, size cannot be negative")
    if change in ("demand", "productivity", "exports", "spending", "bank") and size > 100:
        raise ValueError("this change cannot exceed 100")

    init = np.random.default_rng(seed)
    mpc = init.uniform(0.75, 0.95, N_H)
    job = np.where(init.random(N_H) < 0.93, init.integers(0, N_F, N_H), -1)
    h = init.uniform(5, 40, N_H)          # household money
    f = np.full(N_F, 150.0)               # firm money
    debt = np.zeros(N_F)
    capital = np.full(N_F, 260.0)         # output capacity
    price = init.uniform(1.25, 1.35, N_F)
    expected = np.full(N_F, 190.0)
    stock = np.full(N_F, 30.0)
    wage, rate, inflation = 10.0, 4.0, 2.0
    gov, foreign, bank = 0.0, 0.0, 300.0  # these plus h and f always sum to a constant
    money0 = h.sum() + f.sum() + gov + foreign + bank
    index, rows = [float(price.mean())], []

    for t in range(1, months + 1):
        # Same random draws in every world, whatever happens in it.
        rng = np.random.default_rng([seed, t])
        order = rng.permutation(N_H)
        shops = rng.integers(0, N_F, (N_H, 3))
        gov_shops = rng.integers(0, N_F, 30)

        on = t >= start
        s = lambda name: size / 100 if on and change == name else 0.0
        if change == "price" and t == start:
            price[0] *= 1 + size / 100
        if change == "bank" and t == start:
            loss = bank * size / 100
            bank -= loss
            foreign += loss
        product = A * (1 - s("productivity"))
        energy = 0.10 * (1 + s("energy"))
        tax_profit = 0.20 + s("tax")
        policy = rate + (size if on and change == "rate" else 0)
        spread = 2 + max(0, 300 - bank) / 50
        loan_rate = (policy + spread) / 1200
        f_start = f.copy()

        # Firms hire or fire, at most 2 people per month each.
        workers = np.bincount(job[job >= 0], minlength=N_F)
        target = np.ceil(np.clip(expected * 1.1 - stock, 0, capital) / product).astype(int)
        for i in range(N_F):
            gap = target[i] - workers[i]
            if gap < 0:
                out = np.flatnonzero(job == i)[: min(-gap, 2)]
                job[out] = -1
            elif gap > 0:
                new = order[job[order] == -1][: min(gap, 2)]
                job[new] = i
        workers = np.bincount(job[job >= 0], minlength=N_F)

        def lend(i, amount):
            nonlocal bank
            limit = 4 * expected[i] * price[i] - debt[i]
            loan = max(0.0, min(amount, limit, bank))
            f[i] += loan
            debt[i] += loan
            bank -= loan

        # Wages and energy are paid; the bank covers shortfalls if it agrees.
        output = np.minimum(workers * product, capital)
        bills = workers * wage + output * energy
        for i in range(N_F):
            lend(i, bills[i] - f[i])
        f -= bills
        foreign += (output * energy).sum()
        stock += output
        employed = job >= 0
        h[employed] += wage * 0.85  # 15% income tax
        h[~employed] += wage * 0.4  # unemployment benefit
        gov += workers.sum() * wage * 0.15 - (~employed).sum() * wage * 0.4

        demand = np.zeros(N_F)
        sold = np.zeros(N_F)

        def buy(i, money):
            """Spend up to `money` at firm i; return what was actually paid."""
            demand[i] += money / price[i]
            q = min(money / price[i], stock[i])
            stock[i] -= q
            sold[i] += q
            f[i] += q * price[i]
            return q * price[i]

        # Households: spend part of income and of savings, less when jobs are scarce.
        unemployment = (~employed).mean()
        income = np.where(employed, wage * 0.85, wage * 0.4)
        caution = 1 - 0.5 * max(0, unemployment - 0.07) - 0.005 * (policy - 4)
        budget = np.minimum(h, (mpc * income + 0.15 * h) * caution * (1 - s("demand")))
        for j in order:
            left = budget[j]
            for i in shops[j][np.argsort(price[shops[j]])]:  # next shop if sold out
                paid = buy(i, left)
                h[j] -= paid
                left -= paid
                if left < 0.01:
                    break

        for i in gov_shops:
            gov -= buy(i, 23.0 * price.mean() * (1 - s("spending")))

        for i in range(N_F):  # exports fall when domestic prices rise
            foreign -= buy(i, 18.0 * (1 - s("exports")) * price[i] ** -0.5)

        # Investment: expand when near capacity and borrowing is not too costly.
        investment = 0.0
        for i in range(N_F):
            capital[i] *= 0.995
            if expected[i] > (0.75 + 1.5 * (policy + spread) / 100) * capital[i]:
                cost = 4.0 * price.mean()
                lend(i, cost - f[i])
                if f[i] >= cost:
                    f[i] -= cost
                    k = (i + 1) % N_F
                    paid = buy(k, cost)
                    f[i] += cost - paid
                    capital[i] += 4.0 * paid / cost
                    investment += paid

        # Interest, repayment, profit tax, dividends.
        interest = debt * loan_rate
        f -= interest
        bank += interest.sum()
        repay = np.clip(np.minimum(debt * 0.05, f), 0, None)
        f -= repay
        debt -= repay
        bank += repay.sum()
        tax = np.clip(sold * price - bills - interest, 0, None) * tax_profit
        tax = np.minimum(tax, np.clip(f, 0, None))
        f -= tax
        gov += tax.sum()
        dividends = np.clip(f - 150, 0, None) * 0.3
        f -= dividends
        excess = max(0.0, bank - 300) * 0.2
        bank -= excess
        debt_interest = max(0.0, -gov) * policy / 1200
        gov -= debt_interest
        h += (dividends.sum() + excess + debt_interest) / N_H

        # A firm that cannot pay defaults: the bank loses the loan.
        defaults = 0
        for i in range(N_F):
            if f[i] < 0:
                # The bank absorbs the unpaid bills and writes off the debt.
                bank += f[i]
                f[i], debt[i] = 0.0, 0.0
                defaults += 1

        cpi = (price * np.maximum(sold, 1e-9)).sum() / np.maximum(sold, 1e-9).sum()
        index.append(cpi)
        back = min(12, len(index) - 1)
        inflation = ((cpi / index[-1 - back]) ** (12 / back) - 1) * 100

        rows.append(dict(
            month=t, gdp=output.sum(), inflation=inflation,
            unemployment=unemployment * 100,
            consumption=budget.sum(), investment=investment,
            public_debt=-gov, policy_rate=policy, wage=wage,
            savings=h.sum(), gini=_gini(h), defaults=defaults,
            firm1_price=price[0], mean_price=price.mean(),
            money_gap=h.sum() + f.sum() + gov + foreign + bank - money0,
        ))

        # Next month: expectations, prices, wages, monetary policy.
        expected = 0.7 * expected + 0.3 * demand
        unit_cost = wage / product + energy
        price *= np.where(stock < 0.1 * expected, 1.01,
                          np.where(stock > 0.3 * expected, 0.99, 1.0))
        price = np.maximum(price, unit_cost * 1.05)
        stock *= 0.95
        wage *= 1 + np.clip((0.07 - unemployment) * 0.05, -0.003, 0.005)
        # Taylor-type rule, using only past data and moving slowly.
        wanted = 2 + inflation + 0.5 * (inflation - 2) - 0.5 * (unemployment * 100 - 7)
        rate += float(np.clip(0.2 * (max(0, wanted) - rate), -0.25, 0.25))

    return pd.DataFrame(rows)


def _gini(x):
    x = np.sort(np.clip(x, 0, None))
    n, total = len(x), x.sum()
    return float((2 * np.arange(1, n + 1) - n - 1) @ x / (n * total)) if total else 0.0


def divergence(a, b, tolerance=0.001):
    """First month each variable differs between two worlds, earliest first."""
    out = []
    for col in a.columns.drop(["month", "money_gap"]):
        gap = (b[col] - a[col]).abs()
        hit = gap > tolerance * np.maximum(a[col].abs(), 1)
        if hit.any():
            i = int(hit.idxmax())
            out.append((col, int(a.month[i]), a[col].iloc[-1], b[col].iloc[-1]))
    return pd.DataFrame(sorted(out, key=lambda r: r[1]),
                        columns=["variable", "first_month", "end_world_a", "end_world_b"])
