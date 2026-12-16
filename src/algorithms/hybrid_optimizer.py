"""
[MODELO] Bucle de optimización híbrido clásico-cuántico (simulado) con
regularización logarítmica adimensional y verificación de convergencia.
"""
import numpy as np
from src.quantum_core.ansatz_hamiltonian import FloquetHamiltonianParams, expectation_cost_metric


def logarithmic_regularized_loss(
    theta: np.ndarray, params: FloquetHamiltonianParams,
    target_phase_rad: float, lambda_reg: float = 1e-3
) -> float:
    """
    [MODELO] Combina la métrica de coste adimensional con regularización logarítmica
    normalizada mediante (theta / omega_ref_rad_s)^2.
    """
    base_cost = expectation_cost_metric(theta, params, target_phase_rad)
    theta_norm = theta / params.omega_ref_rad_s
    log_reg = lambda_reg * float(np.sum(np.log1p(theta_norm ** 2)))
    return base_cost + log_reg


def optimize_hybrid_loop(
    theta_init: np.ndarray, params: FloquetHamiltonianParams,
    target_phase_rad: float = 1e-4, max_iter: int = 100,
    lr: float = 0.05, tol: float = 1e-8
) -> dict:
    """
    [MODELO] Descenso por gradiente numérico finito en modo simulación clásica.
    Complejidad temporal: O(max_iter * dim(theta)).
    """
    theta = theta_init.astype(float).copy()
    eps = 1e-6 * params.omega_ref_rad_s
    history = []

    for _ in range(max_iter):
        loss = logarithmic_regularized_loss(theta, params, target_phase_rad)
        history.append(loss)
        grad = np.zeros_like(theta)
        for i in range(len(theta)):
            d = np.zeros_like(theta)
            d[i] = eps
            grad[i] = (
                logarithmic_regularized_loss(theta + d, params, target_phase_rad)
                - logarithmic_regularized_loss(theta - d, params, target_phase_rad)
            ) / (2.0 * eps)

        theta_next = theta - (lr * (params.omega_ref_rad_s ** 2)) * grad
        if np.linalg.norm(theta_next - theta) < tol * params.omega_ref_rad_s:
            theta = theta_next
            break
        theta = theta_next

    return {
        "theta_opt": theta,
        "final_loss": float(history[-1]),
        "iterations": len(history),
        "backend": "CLASSICAL_SIMULATION_ONLY",  # [NO_CONFIRMADO: backend_cuantico]
    }
