# Proyecto Cuántico-Multiescala

Marco científico y computacional que acopla **nanotecnología**, **metamateriales** (**Bi:YIG/GGG**), **óptica en cavidad Fabry-Pérot**, **gravedad analógica (métrica de Gordon)**, **mecánica cuántica** con mitigación **ZNE / IC-ZNE** y **algoritmos híbridos** sobre escalas logarítmicas y variable compleja.

> **Estado de ejecución cuántica:** Modo simulación clásica/híbrida (`SIMULATION_IDEAL`, `SIMULATION_NOISY_ZNE` y `SIMULATION_IC_ZNE`; hardware real `[NO_CONFIRMADO: backend_cuantico_objetivo]`).  
> **Base experimental de referencia:** Programa de metamateriales magnónicos de **Lázaro López Paz** (El Prat de Llobregat, Barcelona, España) sobre fuentes abiertas revisadas por pares y análisis crítico de hipótesis teóricas.

## Criterio de Evidencia y Rigor Científico

Todo el contenido técnico, ecuaciones y parámetros de este repositorio se clasifica estrictamente en cuatro niveles:

* **`[HECHO]`**: principios físicos, matemáticos o resultados experimentales establecidos.
* **`[MODELO]`**: formulación matemática, simulación o arquitectura propuesta pendiente de validación experimental integrada.
* **`[HIPÓTESIS]`**: acoplamiento o desempeño esperado sujeto a verificación empírica.
* **`[NO_CONFIRMADO: <variable>]`**: parámetro físico, biológico o de hardware cuántico sin medición verificada asignada todavía.

## Arquitectura de Agentes y Bots

* **`ORQ-01`** (`SUB-ORQ-PLAN`, `SUB-ORQ-AUDIT`): coordinación, control de unidades SI y trazabilidad de evidencias.
* **`QMETA-02`** (`SUB-Q-CIRC`, `SUB-META-WAVE`): Hamiltonianos parametrizados $\hat{H}(\boldsymbol{\theta})$, circuito variacional con mitigación **ZNE / IC-ZNE** (*Pauli twirling*) y respuesta electromagnética compleja $\varepsilon(\omega), \mu(\omega)$.
* **`CHEMBIO-03`** (`SUB-CHEM-KIN`, `SUB-BIO-SENS`): acoplamiento BLS–microondas, cavidad Fabry-Pérot sobre **Bi:YIG**, métrica analógica de Gordon/Lense–Thirring, disipación térmica y transducción $S_{\text{log}}$.
* **`ALGMATH-04`** (`SUB-ALG-OPT`, `SUB-MATH-ANAL`): optimización híbrida cuántico-clásica acoplada a **IC-ZNE**, regularización logarítmica y estabilidad espectral.
* **`BOT-GITHUB-05`** (`SUB-BOT-REPO`, `SUB-BOT-DOC`): higiene de archivos, ingesta de fuentes abiertas (`OpenAlex CC0`, `arXiv API`), verificador `check_datasheet`, calibrador `calibrate_biyig`, benchmarks unificados y validación pre-commit.

## Estructura del Repositorio

* `docs/prompts_maestros.md`: biblioteca canónica de prompts redactados por Lázaro López Paz (CC BY 4.0).
* `docs/`: memoria técnica, arquitectura de agentes, auditoría pre-commit, [guía de especificaciones para compra (Proyecto 2)](docs/especificaciones_compra_proyecto2.md) y gráficas comparativas:
  * `docs/zne_shots_and_mount_margin_comparison.png`: impacto del presupuesto de disparos en ZNE y margen térmico de monturas.
  * `docs/v14_biyig_tradeoff_and_icznee_comparison.png`: compromiso espesor–finura–fase en **Bi:YIG** ($532\text{ nm}$) y comparativa `Raw` vs. `sZNE` vs. `IC-ZNE`.
* `src/quantum_core/`: Hamiltoniano $\hat{H}(\boldsymbol{\theta})$ (`ansatz_hamiltonian.py`) y simulador variacional con **ZNE** e **IC-ZNE** (`variational_zne_simulator.py`).
* `src/chem_bio_meta/`:
  * `coupled_models.py` y `bls_microwave_coupling.py`: susceptibilidad compleja, condensado de magnones en YIG (`1.9 GHz`) y Bi:YIG (`2.9 GHz`).
  * `cavity_phase_sweep.py`: sensibilidad de fase Fabry-Pérot, márgenes de estabilidad y compromiso espesor–pérdidas (`biyig_thickness_loss_tradeoff`).
  * `gordon_kerr_analog.py`: métrica analógica de Gordon en rotación lenta (Lense–Thirring) acoplada a Bi:YIG (`[HECHO]/[MODELO]`).
  * `ecsu_ks_fourier_probe.py`: sonda numérica en espacio de frecuencias $(\omega, \mathbf{k})$ protegida por guardia estricta (`[HIPÓTESIS] / [NO_CONFIRMADO]`).
* `src/algorithms/`: optimizador híbrido con regularización logarítmica acoplado a **IC-ZNE** (`hybrid_optimizer.py`).
* `src/bots/`: auditor pre-commit (`repo_auditor.py`), pipeline de literatura abierta (`open_science_fetcher.py`), verificador de hojas de datos (`check_datasheet.py`), calibrador óptico de Bi:YIG (`calibrate_biyig.py`) y batería de benchmarks (`run_all_benchmarks.py`).
* `data/`: tabla canónica de variables simbólicas, unidades SI y estado de confirmación.
* `tests/`: verificación automatizada de coherencia dimensional, ZNE/IC-ZNE, gravedad analógica, verificación de hojas de datos, calibración Bi:YIG y auditoría pre-commit.

## Herramientas CLI Principales

```bash
# 1. Verificador de hojas de datos de la cavidad Fabry-Pérot
python3 -m src.bots.check_datasheet --material ULE/Zerodur --mirror-r 99.85 --driver-noise-uv 5 --piezo-step-pm 10 --compare-mounts

# 2. Calibrador óptico de muestra Bi:YIG (por transmitancia medida o alpha_opt)
python3 -m src.bots.calibrate_biyig --transmittance 0.999 --thickness-nm 20 --compare-wavelengths

# 3. Informe unificado de todos los benchmarks del proyecto
python3 -m src.bots.run_all_benchmarks
```

## Validación Rápida Pre-Commit

```bash
pip install -e .
python3 src/bots/repo_auditor.py
PYTHONPATH=. python3 -m unittest discover -s tests -v
# o con pytest:
PYTHONPATH=. pytest -q
```

## Licencia y Citación

Este repositorio usa una **licencia dual**, detallada en [`LICENSE-DOCS.md`](LICENSE-DOCS.md):

* **Código** (`src/`, `tests/`, scripts y herramientas CLI, `web/visor_3d.html`, `pyproject.toml`): licencia **MIT** (texto canónico en [`LICENSE`](LICENSE), `Copyright (c) 2026 Lázaro López Paz`).
* **Documentación y datos** (`docs/`, `data/`, `README.md`): licencia **CC BY 4.0** (ver [`LICENSE-DOCS.md`](LICENSE-DOCS.md), que conserva íntegro el texto anterior de la licencia dual).

Los metadatos de citación están en `CITATION.cff`.

**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. ORCID: [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963).

## Atribución de ideas de terceros

Las referencias conceptuales a propuestas del **Dr. Jack Sarfatti** presentes en `src/chem_bio_meta/ecsu_ks_fourier_probe.py` se acreditan explícitamente a su autor (nivel de evidencia `[HIPÓTESIS]` / `E0`). Ver [NOTICE.md](NOTICE.md).
