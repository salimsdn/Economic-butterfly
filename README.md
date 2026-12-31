<div align="center">
  <img src="assets/economic-butterfly.svg" alt="A butterfly drawn from two economic curves" width="760">
  <h1>Economic Butterfly</h1>
  <p><strong>One small change. Two economies. A whole lot to explore.</strong></p>
  <p>
    <a href="https://github.com/salimsdn/Economic-butterfly/actions/workflows/tests.yml"><img src="https://github.com/salimsdn/Economic-butterfly/actions/workflows/tests.yml/badge.svg?branch=main" alt="Tests"></a>
    <a href="https://github.com/salimsdn/Economic-butterfly/stargazers"><img src="https://img.shields.io/github/stars/salimsdn/Economic-butterfly?style=flat" alt="GitHub stars"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6c63ff.svg" alt="MIT license"></a>
    <img src="https://img.shields.io/badge/python-3.10%2B-3776ab.svg" alt="Python 3.10 or newer">
  </p>
  <p>
    <a href="#get-started">Get started</a> ·
    <a href="#run-an-experiment">Run an experiment</a> ·
    <a href="#contribute">Contribute</a>
  </p>
</div>

---

Economic Butterfly is a small, interactive agent-based macroeconomic simulation.
It runs the same economy twice with the same random seed, changes one assumption
in world B, then lets you explore how the two paths diverge. An interactive
course covers economic aggregates and classical and Keynesian equilibrium.

> **A teaching and exploration model, not a forecast.** Parameters are
> illustrative, not estimated from a real economy. A difference between the
> two runs is an experiment to inspect, not proof of real-world causation.

## Get started

```bash
git clone https://github.com/salimsdn/Economic-butterfly.git
cd Economic-butterfly
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. To run the test suite:

```bash
python -m pytest -q
```

## Run an experiment

1. Choose a change for world B: prices, energy costs, household demand,
   productivity, exports, taxes, government spending, interest rates, or bank
   capital.
2. Set its size, the month it begins, the run length, and a random seed.
3. Compare the worlds across GDP, inflation, unemployment, spending, investment,
   public debt, interest rates, and savings inequality.
4. Use the divergence table to see when measured variables first separate.

The same seed keeps the random draws aligned between worlds, making it easier to
inspect the consequences of the selected change. Try multiple seeds: each run is
only one possible history.

## How the model works

| Part | What it represents |
| --- | --- |
| Households | 300 households earn wages or benefits, pay taxes, save, and shop at firms. |
| Firms | 15 firms hire, produce, set prices, borrow, invest, pay taxes, and distribute dividends. |
| Bank | Provides credit subject to available capital and a limit tied to expected sales. |
| Government | Collects taxes, pays unemployment benefits, buys goods, and borrows. |
| Central bank | Adjusts a policy rate gradually using a Taylor-type rule. |
| Trade | Energy is imported; export demand responds to domestic prices. |

One period is one month. Money is tracked across household, firm, government,
foreign, and bank accounts; automated tests check that the accounting balance
holds. The full assumptions and known limitations are documented in the app and
in [`model.py`](model.py).

### Model boundaries

This deliberately compact model has one good, one wage, one bank, no exchange
rate, and no entry of new firms. Parameters are invented rather than calibrated.
Government borrowing is unlimited, and default losses are absorbed by the bank.
Long runs can produce investment stagnation and rising unemployment, so the app
limits experiments to 72 months. Some shocks can have counterintuitive effects;
those are limitations to investigate, not policy conclusions.

## The course

Select **Course** in the app to explore three interactive chapters:

- Economic aggregates
- Classical equilibrium
- Keynesian equilibrium

This project was created as part of an Introduction to Python class at the
University of Béjaïa, during my second year as an Economics major. The course
content reflects that class, while the simulation is a separate personal
experiment.

## Windows executable

On Windows with Python installed, run `build_exe.bat` to create the app in
`dist/`. The app opens in your browser; close its console window to stop it.

## Contribute

Contributions are welcome, especially improvements that make assumptions easier
to understand, add deterministic model tests, or make the experiment clearer to
use. Start by [browsing open issues](https://github.com/salimsdn/Economic-butterfly/issues)
or [opening an issue](https://github.com/salimsdn/Economic-butterfly/issues/new)
to agree on the change before investing time.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for setup and pull-request guidance.
Bug reports should include a seed and simulation settings. Please keep claims
about results appropriately cautious and update tests and documentation when
model behavior changes.

## Acknowledgments

Built with [Python](https://www.python.org/), [Streamlit](https://streamlit.io/),
[Plotly](https://plotly.com/python/), [NumPy](https://numpy.org/), and
[pandas](https://pandas.pydata.org/).

## License

Released under the [MIT License](LICENSE).
