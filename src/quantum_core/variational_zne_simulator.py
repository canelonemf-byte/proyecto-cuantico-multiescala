"""
[MODELO] Simulador de circuito cuántico variacional (HEA) con separación estricta entre:
1. SIMULATION_IDEAL: vector de estado exacto sin ruido ni disipación.
2. SIMULATION_NOISY_ZNE: canal despolarizante/Lindblad efectivo + muestreo finito + ZNE.
3. HARDWARE_REAL: bloqueado explícitamente como [NO_CONFIRMADO: backend_cuantico_objetivo].
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class VariationalCircuitConfig:
    n_qubits: int = 2                # [NO_CONFIRMADO: n_q]
    depth: int = 2                   # [NO_CONFIRMADO: d_c]
    n_shots: int = 2048              # [NO_CONFIRMADO: N_shots]
    depolarizing_rate: float = 0.02  # [MODELO] Tasa efectiva de ruido por capa en simulación
    readout_error: float = 0.01      # [MODELO] Error simétrico de lectura simulado
    zne_scales: tuple[int, ...] = (1, 3, 5)
    seed: int = 42


def _ry(angle: float) -> np.ndarray:
    c, s = np.cos(0.5 * angle), np.sin(0.5 * angle)
    return np.array([[c, -s], [s, c]], dtype=np.complex128)


def _rz(angle: float) -> np.ndarray:
    return np.array(
        [[np.exp(-0.5j * angle), 0.0], [0.0, np.exp(0.5j * angle)]],
        dtype=np.complex128,
    )


def _apply_single_qubit_gate(state: np.ndarray, gate: np.ndarray, target: int, n_qubits: int) -> np.ndarray:
    op = np.array([[1.0 + 0.0j]], dtype=np.complex128)
    id2 = np.eye(2, dtype=np.complex128)
    for q in range(n_qubits):
        op = np.kron(op, gate if q == target else id2)
    return op @ state


def _cnot_matrix(control: int, target: int, n_qubits: int) -> np.ndarray:
    dim = 1 << n_qubits
    mat = np.zeros((dim, dim), dtype=np.complex128)
    for idx in range(dim):
        bits = [(idx >> (n_qubits - 1 - q)) & 1 for q in range(n_qubits)]
        if bits[control] == 1:
            bits[target] ^= 1
        out_idx = 0
        for b in bits:
            out_idx = (out_idx << 1) | b
        mat[out_idx, idx] = 1.0
    return mat


def simulate_hea_ideal_expectation_z0(theta: np.ndarray, cfg: VariationalCircuitConfig) -> float:
    """
    [MODELO] Régimen SIMULATION_IDEAL: calcula <Z_0> exacto para ansatz HEA.
    Requiere len(theta) == 2 * cfg.depth * cfg.n_qubits.
    Complejidad clásica: O(d_c * n_q * 2^n_q).
    """
    expected_len = 2 * cfg.depth * cfg.n_qubits
    if theta.shape != (expected_len,):
        raise ValueError(f"Se esperaban {expected_len} parámetros, se recibió {theta.shape}.")

    dim = 1 << cfg.n_qubits
    state = np.zeros(dim, dtype=np.complex128)
    state[0] = 1.0

    idx = 0
    for _ in range(cfg.depth):
        for q in range(cfg.n_qubits):
            state = _apply_single_qubit_gate(state, _ry(float(theta[idx])), q, cfg.n_qubits)
            state = _apply_single_qubit_gate(state, _rz(float(theta[idx + 1])), q, cfg.n_qubits)
            idx += 2
        if cfg.n_qubits > 1:
            for q in range(cfg.n_qubits - 1):
                state = _cnot_matrix(q, q + 1, cfg.n_qubits) @ state

    probs = np.abs(state) ** 2
    exp_z0 = 0.0
    for basis_idx, p in enumerate(probs):
        bit_0 = (basis_idx >> (cfg.n_qubits - 1)) & 1
        exp_z0 += float(p) * (1.0 if bit_0 == 0 else -1.0)
    return float(exp_z0)


def simulate_noisy_and_zne_expectation_z0(theta: np.ndarray, cfg: VariationalCircuitConfig) -> dict:
    """
    [MODELO] Régimen SIMULATION_NOISY_ZNE:
    - Aplica canal despolarizante efectivo escalado por s_r (unitary folding).
    - Simula error de lectura simétrico y corrige con M_ro^-1.
    - Estima <Z_0> con N_shots finitos y extrapola linealmente a s_r -> 0 (ZNE).
    """
    ideal_z0 = simulate_hea_ideal_expectation_z0(theta, cfg)
    rng = np.random.default_rng(cfg.seed)

    scales = np.array(cfg.zne_scales, dtype=float)
    noisy_calibrated = []
    e_ro = cfg.readout_error
    m_ro = np.array([[1.0 - e_ro, e_ro], [e_ro, 1.0 - e_ro]], dtype=float)
    m_ro_inv = np.linalg.inv(m_ro)

    for s in scales:
        survival = max(0.0, (1.0 - cfg.depolarizing_rate) ** (cfg.depth * s))
        noisy_exact_z0 = survival * ideal_z0
        p0_true = 0.5 * (1.0 + noisy_exact_z0)
        p_vec_meas = m_ro @ np.array([p0_true, 1.0 - p0_true])

        counts_0 = rng.binomial(cfg.n_shots, np.clip(p_vec_meas[0], 0.0, 1.0))
        freq_meas = np.array([counts_0 / cfg.n_shots, 1.0 - counts_0 / cfg.n_shots])
        freq_cal = np.clip(m_ro_inv @ freq_meas, 0.0, 1.0)
        freq_cal /= np.sum(freq_cal)
        z0_cal = float(freq_cal[0] - freq_cal[1])
        noisy_calibrated.append(z0_cal)

    # Extrapolación lineal por mínimos cuadrados a s = 0
    coeffs = np.polyfit(scales, np.array(noisy_calibrated), deg=1)
    zne_z0 = float(np.clip(coeffs[1], -1.0, 1.0))

    return {
        "regime": "SIMULATION_NOISY_ZNE",
        "ideal_z0": ideal_z0,
        "noisy_z0_at_s1": float(noisy_calibrated[0]),
        "zne_mitigated_z0": zne_z0,
        "scales": list(cfg.zne_scales),
        "n_shots": cfg.n_shots,
        "hardware_backend": "[NO_CONFIRMADO: backend_cuantico_objetivo]",
    }


def query_real_hardware_backend() -> dict:
    """
    [NO_CONFIRMADO: backend_cuantico_objetivo]
    Guardia explícita: impide simular hardware real como si existiera conexión QPU confirmada.
    """
    return {
        "regime": "HARDWARE_REAL",
        "status": "BLOCKED_UNCONFIRMED_HARDWARE",
        "backend_cuantico_objetivo": "[NO_CONFIRMADO: backend_cuantico_objetivo]",
    }


def compare_zne_shot_budgets(
    theta: np.ndarray,
    shot_budgets: tuple[int, ...] = (2048, 10000),
    base_cfg: VariationalCircuitConfig = VariationalCircuitConfig(),
) -> list[dict]:
    """
    [MODELO] Compara el error residual y el porcentaje de recuperación ZNE
    para distintos presupuestos de disparos (N_shots), p. ej. 2048 vs. 10000.
    """
    results: list[dict] = []
    for shots in shot_budgets:
        if shots <= 0:
            raise ValueError("n_shots debe ser > 0.")
        cfg = VariationalCircuitConfig(
            n_qubits=base_cfg.n_qubits,
            depth=base_cfg.depth,
            n_shots=int(shots),
            depolarizing_rate=base_cfg.depolarizing_rate,
            readout_error=base_cfg.readout_error,
            zne_scales=base_cfg.zne_scales,
            seed=base_cfg.seed,
        )
        res = simulate_noisy_and_zne_expectation_z0(theta, cfg)
        err_noisy = abs(res["noisy_z0_at_s1"] - res["ideal_z0"])
        err_zne = abs(res["zne_mitigated_z0"] - res["ideal_z0"])
        recovery_pct = (1.0 - err_zne / err_noisy) * 100.0 if err_noisy > 0.0 else 100.0
        results.append(
            {
                "n_shots": int(shots),
                "ideal_z0": res["ideal_z0"],
                "noisy_z0_at_s1": res["noisy_z0_at_s1"],
                "zne_mitigated_z0": res["zne_mitigated_z0"],
                "err_noisy": float(err_noisy),
                "err_zne": float(err_zne),
                "recovery_pct": float(recovery_pct),
            }
        )
    return results
