import pytest

from npk_precip.kinetics import simulate_storage_28d


def test_mass_balance_and_temperature_stress():
    r1 = simulate_storage_28d(12.0, 3.5, 25.0, 5.8)
    r2 = simulate_storage_28d(12.0, 3.5, 40.0, 6.8)
    assert r1["dissolved_mmol_L"][-1] + r1["precipitated_mmol_L"][-1] == pytest.approx(12.0, abs=1e-4)
    assert r2["precipitated_mmol_L"][-1] > r1["precipitated_mmol_L"][-1]
