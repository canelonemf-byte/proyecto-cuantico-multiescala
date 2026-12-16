"""
Pruebas unitarias para el acoplamiento físico-químico-biológico (PROMPT_2)
y la separación simulación ideal / simulación con ruido + ZNE / hardware [NO_CONFIRMADO].
Todos los parámetros numéricos son # [SIMULACION_ILUSTRATIVA].
"""

import numpy as np

from src.chem_bio_meta.coupled_models import (
    electromagnetic_dissipation_power_density,
    logarithmic_biosensor_transduction,
    reaction_diffusion_step_1d,
)
from src.quantum_core.variational_zne_simulator import (
    VariationalCircuitConfig,
    compare_zne_shot_budgets,
    query_real_hardware_backend,
    simulate_hea_ideal_expectation_z0,
    simulate_noisy_and_zne_expectation_z0,
)


def test_coupled_thermal_diffusion_and_slog() -> None:
    q_em = electromagnetic_dissipation_power_density(
        omega_rad_s=1e10,  # [SIMULACION_ILUSTRATIVA]
        eps_imag=0.05,     # [SIMULACION_ILUSTRATIVA]
        e_loc_v_m=1e3,     # [SIMULACION_ILUSTRATIVA]
    )
    assert q_em > 0.0

    c0 = np.array([1.0, 0.5, 0.2, 0.1, 0.0])  # [SIMULACION_ILUSTRATIVA]
    c1 = reaction_diffusion_step_1d(
        conc_mol_m3=c0,
        diffusivity_m2_s=1e-9,  # [SIMULACION_ILUSTRATIVA]
        k_r_s_inv=0.01,         # [SIMULACION_ILUSTRATIVA]
        dt_s=0.1,               # [SIMULACION_ILUSTRATIVA]
        dx_m=1e-4,              # [SIMULACION_ILUSTRATIVA]
    )
    assert c1.shape == c0.shape
    assert np.all(c1 >= 0.0)

    s_log = logarithmic_biosensor_transduction(
        c_a_mol_m3=1e-3,        # [SIMULACION_ILUSTRATIVA]
        c_0_mol_m3=1e-4,        # [SIMULACION_ILUSTRATIVA]
        eps_noise_mol_m3=1e-6,  # [SIMULACION_ILUSTRATIVA]
        kappa=1.0,
    )
    assert s_log > 0.0


def test_variational_ideal_vs_noisy_zne_and_unconfirmed_hardware() -> None:
    cfg = VariationalCircuitConfig(n_qubits=2, depth=2, n_shots=4096, depolarizing_rate=0.03)
    theta = np.array([0.4, 0.2, -0.3, 0.1, 0.5, -0.2, 0.2, 0.3])  # [SIMULACION_ILUSTRATIVA]

    ideal_z0 = simulate_hea_ideal_expectation_z0(theta, cfg)
    assert -1.0 <= ideal_z0 <= 1.0

    zne_res = simulate_noisy_and_zne_expectation_z0(theta, cfg)
    assert zne_res["regime"] == "SIMULATION_NOISY_ZNE"
    assert zne_res["hardware_backend"] == "[NO_CONFIRMADO: backend_cuantico_objetivo]"
    assert abs(zne_res["zne_mitigated_z0"] - ideal_z0) <= abs(zne_res["noisy_z0_at_s1"] - ideal_z0) + 0.15

    hw = query_real_hardware_backend()
    assert hw["status"] == "BLOCKED_UNCONFIRMED_HARDWARE"


def test_compare_zne_shot_budgets_improves_recovery() -> None:
    theta = np.array([0.4, 0.2, 0.3, 0.1, 0.5, 0.25, 0.15, 0.35])  # [SIMULACION_ILUSTRATIVA]
    rows = compare_zne_shot_budgets(theta, shot_budgets=(2048, 10000))
    assert len(rows) == 2
    assert rows[0]["n_shots"] == 2048
    assert rows[1]["n_shots"] == 10000
    assert rows[1]["err_zne"] < rows[0]["err_zne"]
    assert rows[1]["recovery_pct"] > rows[0]["recovery_pct"]
