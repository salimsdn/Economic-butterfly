import pandas as pd
import pytest

from model import CHANGES, simulate


def test_same_seed_same_result():
    pd.testing.assert_frame_equal(simulate(3, 24), simulate(3, 24))


@pytest.mark.parametrize("name", CHANGES)
def test_worlds_match_before_change_and_money_is_conserved(name):
    a = simulate(2, 36)
    b = simulate(2, 36, name, CHANGES[name][1], 13)
    pd.testing.assert_frame_equal(a[:12], b[:12])
    assert b.money_gap.abs().max() < 1e-6
    assert b.unemployment.between(0, 100).all()
    assert b.notna().all().all()


@pytest.mark.parametrize("bad", [dict(change="x"), dict(months=0),
                                 dict(size=-1), dict(change="demand", size=200)])
def test_invalid_input(bad):
    with pytest.raises(ValueError):
        simulate(**bad)
