"""Solubility supersaturation, precipitation ODE, and clogging-risk scoring."""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp


def simulate_storage_28d(
    c_init_mmol_l: float = 12.0, c_eq_mmol_l: float = 3.5, temp_c: float = 35.0, ph: float = 6.2
) -> dict[str, np.ndarray]:
    k_base = 0.008 * np.exp(0.055 * (temp_c - 25.0)) * np.exp(0.45 * (ph - 5.5))
    t = np.linspace(0.0, 28.0, 113)

    def rhs(_t: float, y: np.ndarray) -> np.ndarray:
        c = float(y[0])
        if c <= c_eq_mmol_l:
            return np.array([0.0, 0.0])
        rate = k_base * ((c - c_eq_mmol_l) ** 2)
        return np.array([-rate, rate])  # dissolved, precipitated

    sol = solve_ivp(rhs, (0.0, 28.0), [c_init_mmol_l, 0.0], t_eval=t)
    precip = np.maximum(sol.y[1], 0.0)
    ntu_proxy = 4.0 + 38.0 * precip  # calibrated placeholder proxy, tagged simulated
    return {"days": t, "dissolved_mmol_L": sol.y[0], "precipitated_mmol_L": precip, "turbidity_NTU_sim": ntu_proxy}
