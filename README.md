# Proyecto Cuántico-Multiescala

Marco científico y computacional que acopla **nanotecnología**, **metamateriales** (**Bi:YIG/GGG**), **química reactiva**, **biología/biosensado**, **mecánica cuántica** y **algoritmos híbridos** sobre escalas logarítmicas y variable compleja.

> **Estado de ejecución cuántica:** Modo simulación clásica/híbrida (`SIMULATION_IDEAL` y `SIMULATION_NOISY_ZNE`; hardware real `[NO_CONFIRMADO: backend_cuantico_objetivo]`).  
> **Base experimental de referencia:** Programa de metamateriales magnónicos de **Lázaro López Paz** (El Prat de Llobregat, Barcelona, España) sobre el marco teórico de **Jack Sarfatti**.

## Criterio de Evidencia y Rigor Científico

Todo el contenido técnico, ecuaciones y parámetros de este repositorio se clasifica estrictamente en cuatro niveles:

* **`[HECHO]`**: principios físicos, matemáticos o resultados experimentales establecidos.
* **`[MODELO]`**: formulación matemática, simulación o arquitectura propuesta pendiente de validación experimental integrada.
* **`[HIPÓTESIS]`**: acoplamiento o desempeño esperado sujeto a verificación empírica.
* **`[NO_CONFIRMADO: <variable>]`**: parámetro físico, biológico o de hardware cuántico sin medición verificada asignada todavía.

## Arquitectura de Agentes y Bots

* **`ORQ-01`** (`SUB-ORQ-PLAN`, `SUB-ORQ-AUDIT`): coordinación, control de unidades SI y trazabilidad de evidencias.
* **`QMETA-02`** (`SUB-Q-CIRC`, `SUB-META-WAVE`): Hamiltonianos parametrizados $\hat{H}(\boldsymbol{\theta})$, circuito variacional con mitigación ZNE y respuesta electromagnética compleja $\varepsilon(\omega), \mu(\omega)$.
* **`CHEMBIO-03`** (`SUB-CHEM-KIN`, `SUB-BIO-SENS`): reacción-difusión, catálisis, acoplamiento térmico y transducción logarítmica $S_{\text{log}}$ en biosensores.
* **`ALGMATH-04`** (`SUB-ALG-OPT`, `SUB-MATH-ANAL`): optimización híbrida cuántico-clásica, regularización logarítmica y estabilidad espectral.
* **`BOT-GITHUB-05`** (`SUB-BOT-REPO`, `SUB-BOT-DOC`): higiene de archivos, ingesta de fuentes abiertas (`OpenAlex CC0`, `arXiv API`), ausencia de duplicados y validación pre-commit.

## Estructura del Repositorio

* `docs/`: memoria técnica exportable a PDF, arquitectura del enjambre y registro de auditoría.
* `src/quantum_core/`: Hamiltoniano $\hat{H}(\boldsymbol{\theta})$ y simulador variacional (ideal vs. ruido + ZNE vs. hardware `[NO_CONFIRMADO]`).
* `src/chem_bio_meta/`: modelos acoplados de susceptibilidad compleja, métrica de Gordon, disipación térmica, reacción-difusión y transducción $S_{\text{log}}$.
* `src/algorithms/`: optimizador híbrido con regularización logarítmica.
* `src/bots/`: auditor pre-commit (`repo_auditor.py`), pipeline de literatura abierta (`open_science_fetcher.py`) y verificador de hojas de datos (`check_datasheet.py`).
* `data/`: tabla canónica de variables simbólicas, unidades SI y estado de confirmación.
* `tests/`: verificación automatizada de coherencia dimensional, ZNE, ingesta offline y auditoría pre-commit.

## Verificador de Hojas de Datos (`check_datasheet`)

Para validar especificaciones de espejos, espaciadores térmicos y actuadores piezoeléctricos de la cavidad Fabry-Pérot sin editar código:

```bash
python3 -m src.bots.check_datasheet --material ULE/Zerodur --mirror-r 99.85 --driver-noise-uv 5 --piezo-step-pm 10 --compare-mounts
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

Consulta `LICENSE` (`CC-BY-4.0`) para los términos de uso abierto y `CITATION.cff` para los metadatos de citación del proyecto.
