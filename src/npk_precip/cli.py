from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from npk_precip.kinetics import simulate_storage_28d


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    c25 = simulate_storage_28d(temp_c=25.0, ph=5.8)
    c40 = simulate_storage_28d(temp_c=40.0, ph=6.8)
    plt.figure(figsize=(8.6, 4.4), dpi=180)
    plt.plot(c25["days"], c25["turbidity_NTU_sim"], lw=2, color="#16a34a", label="Stabilized (25°C, pH 5.8)")
    plt.plot(c40["days"], c40["turbidity_NTU_sim"], lw=2, color="#dc2626", label="Heat-Stressed (40°C, pH 6.8)")
    plt.axhline(120.0, color="#0f172a", ls="--", label="Simulated Nozzle-Clogging Alert (120 NTU)")
    plt.xlabel("Storage Time (days)")
    plt.ylabel("Simulated Turbidity Proxy (NTU)")
    plt.title("NPK Fertilizer 28-Day Precipitation Stability Forecast")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    summary = {"project_id": "J-04", "data_origin": "deterministic_aqueous_kinetics", "final_ntu_25C": float(c25["turbidity_NTU_sim"][-1]), "final_ntu_40C": float(c40["turbidity_NTU_sim"][-1]), "mass_closure_25C": float(c25["dissolved_mmol_L"][-1] + c25["precipitated_mmol_L"][-1])}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# J-04 Verification Report\n\n- **Day-28 simulated turbidity:** 25°C/pH5.8 = {summary['final_ntu_25C']:.1f} NTU vs 40°C/pH6.8 = {summary['final_ntu_40C']:.1f} NTU\n- **Solute mass closure:** {summary['mass_closure_25C']:.4f} mmol/L (initial 12.0)\n", encoding="utf-8")


if __name__ == "__main__":
    main()
