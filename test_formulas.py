import pytest

import formulas as fx


def test_aggregates():
    assert fx.gdp_production(1000, 400, 90, 30) == 720
    assert fx.gdp_expenditure(400, 150, 160, 10, 200, 200) == 720


def test_classical():
    w, n, y = fx.classical_labour(10, 4)
    assert w == pytest.approx(10 / (2 * n ** 0.5))
    assert y == pytest.approx(10 * n ** 0.5)
    r, saved = fx.classical_interest(20, 5, 100, 3)
    assert r == 10 and saved == 100 - 3 * r


def test_keynes():
    base, k = fx.keynes(100, 0.75, 150, 200, 100)
    assert (base, k) == (1500, 4)
    assert fx.keynes(100, 0.75, 150, 300, 200)[0] - base == pytest.approx(100)
