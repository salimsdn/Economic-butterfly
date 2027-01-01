<div align="center">
  <img src="assets/economic-butterfly.svg" alt="Economic Butterfly: two economic paths diverge after a small change" width="100%">

  <h1>Economic Butterfly</h1>
  <p><strong>Two identical economies. One small change. What happens next?</strong></p>
  <p>
    An interactive, agent-based macroeconomic simulation and a bite-sized economics course.
  </p>
  <p>
    <a href="https://github.com/salimsdn/Economic-butterfly/actions/workflows/tests.yml"><img src="https://github.com/salimsdn/Economic-butterfly/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6f68.svg" alt="MIT license"></a>
    <img src="https://img.shields.io/badge/python-3.10%2B-3776ab.svg" alt="Python 3.10 or newer">
  </p>
</div>

## Explore the experiment

Start with two copies of the same small economy, using the same random seed. Choose a policy or economic shock for World B, set its size and start month, then compare the worlds over time.

![A diagram of two initially identical economies, a change applied to World B, and diverging outcomes](assets/two-worlds.svg)

The Streamlit app lets you explore GDP, unemployment, inflation, consumption, investment, public debt, the policy rate, and savings inequality. See when the worlds first separate, download the results as CSV, or compare average outcomes across 20 random seeds.

> This is a teaching experiment, not an economic forecast. The model uses invented parameters, and a difference between two outcomes does not prove what caused it.

## Get started

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. Use the sidebar to choose a language, experiment settings, and either the **Simulation** or **Course** page. The course is available in English, French, and Arabic.

Run the tests with:

```bash
python -m pytest
```

## Inside the model

Each period represents one month. The simulation connects:

| Agents and institutions | What they do |
| --- | --- |
| 300 households | Work, receive wages or benefits, save, and shop among three firms |
| 15 firms | Hire, produce, set prices, borrow, sell, and invest |
| Bank | Lends to firms and adjusts its loan spread as its capital changes |
| Government | Collects income tax, pays unemployment benefits, and purchases goods |
| Central bank | Adjusts the policy rate in response to inflation and unemployment |
| External sector | Supplies imported energy and buys exports |

Money transfers between accounts; a model test checks that the total does not appear or disappear. The course introduces economic aggregates, classical equilibrium, and Keynesian equilibrium. Its lessons reflect what I studied in my first semester at the University of Béjaïa; the simulation is my own experiment.

## Important limitations

The model has one good, one wage, one bank, and no exchange rate, separate investors, or new firms. Parameters are not estimated from real data. The government can borrow without limit, and a defaulting firm's unpaid amounts are absorbed by the bank. The comparison identifies when variables diverge, not cause and effect. Results can vary by seed, and some shocks have weak or counterintuitive effects. Simulations are capped at 72 months because investment can stall and unemployment drift upward in longer runs.

## Windows executable

On Windows with Python installed, double-click `build_exe.bat`; the executable is created in `dist/` and opens in your browser. To build it on GitHub, open **Actions → Build Windows program → Run workflow**, then download the generated artifact.

## Project files

- `app.py` — Streamlit simulation and course interface
- `model.py` — agents, markets, institutions, and simulation
- `learn.py`, `formulas.py` — course lessons and formulas
- `texts.py` — English, French, and Arabic translations
- `test_model.py`, `test_formulas.py` — model and formula tests

## License

Released under the [MIT License](LICENSE).
