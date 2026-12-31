# Contributing

Thanks for helping improve Economic Butterfly. Reproducible, focused changes
make it easier to review the model and its assumptions.

## Set up and test

Use Python 3.10 or newer. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest -q
```

## Issues and pull requests

- Include reproduction steps, the selected seed and model settings, and
  sanitized error output when reporting a bug.
- Add or update tests for behavior changes; prefer deterministic tests with
  explicit seeds.
- Document meaningful changes to the interface, model behavior, or
  assumptions.
- Explain the problem, approach, and test results in your pull request.
- Keep changes focused and describe any known limitations or trade-offs.

For a proposed change that affects model behavior, open an issue first so the
assumptions and intended outcome can be discussed before implementation.

## Model boundaries

This is a teaching and exploration model, not a forecast or a calibrated
representation of a specific economy. Contributions should preserve clear
descriptions of assumptions and limitations; do not present illustrative
simulation output as evidence about real-world policy effects.
