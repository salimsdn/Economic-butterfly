# Economic Butterfly

I wanted to know whether a small economic decision can change a whole economy. So I build
the same small economy twice, change one thing in the second, and compare them.

## What is inside

- The simulation: two economies, one change, CSV download and an average over 20 seeds.
- The course: economic aggregates, classical equilibrium and Keynesian equilibrium.
- Three languages: English, French, Arabic.

In the course section I only added what I studied in my first semester at the University
of Béjaïa. The simulation is my own experiment and goes beyond it.

## Run

    python -m pip install -r requirements.txt
    python -m streamlit run app.py
    python -m pytest

## The model (one period = one month)

- 300 households: work, pay 15% income tax, spend part of income plus 15% of savings,
  and buy from the cheapest of 3 shops (next one if sold out). They spend less when unemployment or
  the policy rate is high.
- 15 firms: expected demand E = 0.7 E + 0.3 demand. Output = min(workers x productivity,
  capacity). Price moves 1% up or down with inventories and stays above unit cost x 1.05.
  They invest when E is high relative to
  capacity; dearer loans raise that threshold.
- Bank: lends up to 4 months of expected sales. Loan rate = policy rate + spread; the
  spread rises when the bank loses capital.
- Government: taxes, unemployment benefit (40% of the wage), purchases, debt.
- Central bank: wanted rate = 2 + inflation + 0.5 (inflation - 2) - 0.5 (unemployment - 7),
  approached gradually.
- Trade: energy is imported; exports fall when prices rise.
- Money only moves between accounts, and a test checks that none appears or vanishes.

## Limitations

I invented the parameters; none are estimated from data. One good, one bank, one wage,
no separate investors, no exchange rate, no new firms. A defaulting firm has its unpaid
amounts absorbed by the bank and carries on. The government can borrow without limit.
The comparison table shows when variables separate, not what caused what. A single seed
is one possible history, so try several before drawing a conclusion. Small changes such as
one firm raising its price can push GDP either way. The interest rate and bank shocks
have weak effects that can even raise GDP, which is a weakness of this version. In very
long runs investment can stall and unemployment drift up, so the screen stops at 72 months.

## Files

- `model.py`: agents, markets, institutions and the comparison
- `app.py`: the Streamlit screen
- `learn.py`, `formulas.py`: the course chapters and their formulas
- `texts.py`: the translations
- `test_model.py`: tests

## Windows program (.exe)

On Windows with Python installed, double-click `build_exe.bat`. The program appears in
`dist/`. It opens in the browser; close its black window to stop it.

Or, on GitHub: Actions, "Build Windows program", "Run workflow", then download the file.

## License

MIT: free to use, change and share, keeping the copyright notice.
