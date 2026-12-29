# Proyecto Cuántico-Multiescala: Integración de Nanotecnología, Metamateriales Programables, Química Reactiva, Biología Sistémica y Optimización Algorítmica

---

## 1. Portada y Resumen Ejecutivo

### 1.1 Metadatos de Autoría, Licencias y Trazabilidad

* **Título del proyecto:** Proyecto Cuántico-Multiescala: Nanotecnología, Metamateriales, Química, Biología y Optimización Algorítmica (`proyecto-cuantico-multiescala`, v0.9.1).
* **Autoría:** Lázaro López Paz, innovador — El Prat de Llobregat, Barcelona, España (con asistencia de IA).
* **ORCID:** `0000-0001-8601-1963` (`https://orcid.org/0000-0001-8601-1963`).
* **Afiliación:** Investigador e innovador independiente (sin afiliación institucional).
* **Licencia del documento y datos:** Creative Commons Atribución 4.0 Internacional (**CC BY 4.0**, ver `LICENSE-DOCS.md`).
* **Licencia del código fuente del repositorio:** Licencia **MIT** (ver `LICENSE`, `Copyright (c) 2026 Lázaro López Paz`).
* **Entorno computacional de referencia:** `[HECHO]` Simulación clásica/híbrida en CPU sin GPU dedicada ($\le 15{,}6\ \text{GB}$ de RAM); hardware cuántico real marcado explícitamente como `[NO_CONFIRMADO: backend_cuantico_objetivo]`.

### 1.2 Criterio Estricto de Clasificación de Evidencia

*Fuente: repo, archivos `README.md`, `docs/auditoria_precommit.md`, `src/bots/repo_auditor.py`.*

Todo enunciado, ecuación y parámetro del presente documento se clasifica en cuatro niveles excluyentes y auditables:

1. **`[HECHO]`:** Principio físico-matemático consolidado o resultado experimental verificado en literatura abierta revisada por pares.
2. **`[MODELO]`:** Formulación matemática, simulación numérica o arquitectura algorítmica coherente en unidades del Sistema Internacional (SI), pendiente de validación experimental integrada.
3. **`[HIPÓTESIS]`:** Mecanismo de acoplamiento, amplificación o régimen físico propuesto, sujeto a falsación empírica.
4. **`[NO_CONFIRMADO: <variable>]`:** Parámetro físico, químico, biológico o de hardware sin medición experimental verificada asignada; se expresa como variable simbólica con unidad SI o adimensional (`1`).

### 1.3 Marco Interdisciplinar y Tesis Central

`[MODELO]` Este documento consolida y expande el marco científico del repositorio `proyecto-cuantico-multiescala`, unificando cuatro dominios que suelen tratarse de forma aislada:

1. **Nanotecnología y metamateriales programables:** películas delgadas de Granate de Hierro e Itrio dopado con Bismuto (**Bi:YIG**) sobre sustrato de Granate de Gadolinio y Galio (**GGG** / **sGGG**), cavidades ópticas Fabry-Pérot de alta finura ($F > 1000$) y metasuperficies fotónicas/dieléctricas de confinamiento sub-longitud de onda.
2. **Química física y computacional:** transporte de reacción-difusión, catálisis modulada por espín y campo cercano electromagnético ($E_{\text{loc}}$), cinética en escala logarítmica de Eyring y redes químicas autoorganizadas.
3. **Biología sistémica y biosensado:** interfaces nano-bio restringidas térmicamente (biosensado magnético pasivo y optofluídica dieléctrica), transducción logarítmica $S_{\text{log}}$ y acoplamiento magneto-mecánico de baja frecuencia ($f_{\text{bio}} < 10^5\ \text{Hz}$).
4. **Algoritmos, escalas logarítmicas y matemáticas complejas:** análisis en el plano complejo $\mathbb{C}$ (susceptibilidad $\tilde{\chi}(\omega)$, permitividad $\varepsilon(\omega)$, estabilidad espectral), espacios de Hilbert ($\hat{H}(\boldsymbol{\theta}, t)$, ecuación maestra de Lindblad), mitigación cuántica de errores (**ZNE** / **IC-ZNE**), optimización inversa por método adjunto y gemelos digitales gobernados por un enjambre auditable (`ORQ-01` a `BOT-GITHUB-05`).

**Tesis central de acoplamiento multiescala `[MODELO]`:** Los sistemas físicos que abarcan desde la escala atómica-magnónica y nanométrica ($10^{-9}\text{ m}$, $10^{-12}\text{ s}$) hasta la cinética química, la respuesta celular y el control de laboratorio ($10^{-2}\text{ m}$, $10^{2}\text{ s}$) pueden integrarse en un único funcional variacional y de diseño inverso siempre que: (i) todas las magnitudes de entrada/salida conserven consistencia dimensional SI estricta; (ii) las relaciones de escala multidecadal se representen en coordenadas **logarítmicas** (cinética, ganancia, entropía, regularización); (iii) la respuesta dinámica y disipativa se formule en **variable compleja** y tensores métricos/cuánticos; y (iv) los límites termodinámicos y de ruido —en particular el calentamiento dieléctrico en medios acuosos y la decoherencia cuántica— actúen como restricciones duras del algoritmo de optimización.

### 1.4 Visión de Impacto y Mapa de Trazabilidad del Repositorio

`[HIPÓTESIS]` La convergencia operativa de estas líneas permite habilitar: (a) metrología magnónica y óptica de alta sensibilidad a temperatura ambiente sobre Bi:YIG; (b) plataformas catalíticas y de biosensado sin espectrómetro con amplio rango dinámico logarítmico; (c) computación física/química híbrida y mitigación de errores cuánticos verificable en CPU clásica antes de acceder a QPU reales; y (d) un estándar reproducible de ingeniería científica abierta libre de plagio y de cifras no verificadas.

| Sección / Componente | Procedencia | Archivos de origen en el repositorio | Carácter |
| :--- | :--- | :--- | :--- |
| Base Bi:YIG/GGG, BEC de magnones, ODLRO $\Psi$, Fabry-Pérot, presupuesto 340 kUSD y *roadmap* 5 años | **Fuente: repo** | `docs/documento_tecnico_base.md`, `data/parametros_simbolicos.csv`, `data/fuentes_abiertas_verificadas.csv` | `[HECHO]` / `[MODELO]` / `[HIPÓTESIS]` |
| Acoplamiento BLS–microondas, barrido de cavidad y compromiso espesor–pérdidas en Bi:YIG | **Fuente: repo** | `src/chem_bio_meta/bls_microwave_coupling.py`, `src/chem_bio_meta/cavity_phase_sweep.py` | `[HECHO]` / `[MODELO]` |
| Métrica analógica de Gordon (Lense–Thirring) y sonda ECSUKS con guardia estricta | **Fuente: repo** | `src/chem_bio_meta/gordon_kerr_analog.py`, `src/chem_bio_meta/ecsu_ks_fourier_probe.py` | `[HECHO]` / `[MODELO]` / `[HIPÓTESIS]` |
| Hamiltoniano Floquet 2×2, simulador HEA con ZNE / IC-ZNE y optimizador híbrido logarítmico | **Fuente: repo** | `src/quantum_core/ansatz_hamiltonian.py`, `src/quantum_core/variational_zne_simulator.py`, `src/algorithms/hybrid_optimizer.py` | `[MODELO]` |
| Estabilidad térmica/piezoeléctrica, verificación de hojas de datos, arquitectura de agentes y auditor pre-commit | **Fuente: repo** | `docs/ficha_especificaciones_laboratorio.md`, `docs/especificaciones_compra_proyecto2.md`, `docs/arquitectura_agentes.md`, `src/bots/repo_auditor.py` | `[HECHO]` / `[MODELO]` |
| Propuestas ampliadas de catálisis antena-reactor (A.2), reacción-difusión 2D/3D (A.3), metasuperficies de gradiente optofluídicas (B.2), liberación magneto-mecánica (B.3), reservorio químico-enzimático (C.2), diseño inverso adjunto (D.1) y gemelo digital con filtro en $\mathbb{C}$ (D.2) | **Extensión derivada** | Construidas sobre la notación de `data/parametros_simbolicos.csv`, `src/chem_bio_meta/coupled_models.py` y literatura abierta verificada | `[MODELO]` / `[HIPÓTESIS]` |

---

## 2. Arquitectura Conceptual e Integración Multiescala

### 2.1 Acoplamiento Jerárquico: Nano/Metamaterial $\leftrightarrow$ Química $\leftrightarrow$ Biología $\leftrightarrow$ Control Algorítmico

*Fuente: repo (`README.md`, `docs/arquitectura_agentes.md`, `docs/documento_tecnico_base.md`, `src/chem_bio_meta/coupled_models.py`) + extensión conceptual multiescala.*

`[MODELO]` La arquitectura física-computacional se organiza en cuatro capas acopladas bidireccionalmente mediante variables de interfaz normalizadas en el SI:

1. **Capa I — Nanoescala y Metamateriales (`QMETA-02`: `SUB-Q-CIRC`, `SUB-META-WAVE`):**
   * `[HECHO]` El Granate de Hierro e Itrio dopado con Bismuto (**Bi:YIG**, espesor de referencia $d_{\text{Bi:YIG}} = 2{,}0 \times 10^{-8}\ \text{m}$ sobre **sGGG**) exhibe amortiguamiento de Gilbert ultrabajo ($\alpha \approx 10^{-5}$), anisotropía perpendicular efectiva $\mu_0 H_a = 0{,}167\ \text{T}$, magnetización de saturación $\mu_0 M_s = 0{,}175\ \text{T}$ y condensación de Bose-Einstein (BEC) de magnones a temperatura ambiente impulsada por corriente de espín ($I_C = 1{,}3 \times 10^{-3}\ \text{A}$, $k_{\min} = 7{,}6 \times 10^6\ \text{m}^{-1}$; Divinskiy et al., 2021, DOI `10.1038/s41467-021-26790-y`, CC BY 4.0). En YIG bajo bombeo paramétrico ($f_0 = 1{,}9\ \text{GHz}$, $\lambda_0 = 5{,}32 \times 10^{-7}\ \text{m}$), el condensado presenta $\tau = 1{,}3 \times 10^{-7}\ \text{s}$, $n_0 = 8 \times 10^{24}\ \text{m}^{-3}$ e interacción repulsiva $g_{\text{BEC}} = 7 \times 10^{-52}\ \text{J}\cdot\text{m}^3$ (Borisenko et al., 2020, DOI `10.1038/s41467-020-15468-6`, CC BY 4.0).
   * `[MODELO]` Esta capa genera campos confinados ($E_{\text{loc}}$, $\mathbf{H}_{\text{loc}}$), modulación temporal de permeabilidad $\mu_{\text{eff}}(t)$ y resonancias ópticas en cavidad Fabry-Pérot ($F > 1000$, $L_{\text{cav}} \in [10^{-5}, 10^{-4}]\ \text{m}$), que actúan como entradas de contorno para las capas química y biológica.

2. **Capa II — Química Reactiva y Transporte (`CHEMBIO-03`: `SUB-CHEM-KIN`):**
   * `[MODELO]` Los campos electromagnéticos y de espín modifican la densidad de potencia disipada $q_{\text{em}}$, la temperatura local $T_{\text{loc}}$ y la barrera efectiva de activación $\Delta G_{\text{mag}}$, acoplándose con la ecuación de reacción-difusión para las concentraciones molares $c_i(\mathbf{r}, t)$ y constantes cinéticas $k_r$.

3. **Capa III — Interfaz Biológica y Biosensado (`CHEMBIO-03`: `SUB-BIO-SENS`):**
   * `[HECHO]` *(Fuente: repo, `docs/documento_tecnico_base.md`)* El bombeo electromagnético directo en $\text{GHz}$ induce calentamiento dieléctrico severo en medios acuosos celulares ($\varepsilon''(\omega) > 0$). Por restricción termodinámica dura, toda bio-interfaz viable se limita a: (i) **biosensado magnético/óptico pasivo** (sin irradiación GHz sobre tejido vivo), o (ii) **transducción magneto-mecánica de baja frecuencia** (`[NO_CONFIRMADO: f_bio < 1e5 Hz]`).
   * `[MODELO]` Las variaciones de índice refractivo, campo magnético local o concentración de analito $c_a$ se convierten en observables adimensionales logarítmicos $S_{\text{log}}$.

4. **Capa IV — Algoritmos, Mitigación Cuántica y Auditoría (`ALGMATH-04`, `ORQ-01`, `BOT-GITHUB-05`):**
   * `[MODELO]` Cierra el lazo mediante: (i) simulación de circuitos variacionales con mitigación **ZNE** / **IC-ZNE**; (ii) optimización inversa de parámetros geométricos y de bombeo $\boldsymbol{\theta}$; (iii) control PID–Lock-in de la cavidad óptica; y (iv) verificación automatizada de unidades SI, etiquetas de evidencia y reproducibilidad vía `repo_auditor.py`.

### 2.2 Papel Estructural de las Escalas Logarítmicas

`[MODELO]` El proyecto abarca más de siete órdenes de magnitud en longitud ($10^{-9}\ \text{m}$ a $10^{-2}\ \text{m}$), catorce en tiempo ($10^{-12}\ \text{s}$ a $10^{2}\ \text{s}$) y más de diez en contraste óptico ($C_{\text{BLS}} > 10^{10}$). Las transformaciones logarítmicas desempeñan cinco funciones matemáticas esenciales:

1. **Linealización cinética y termodinámica (Eyring/Arrhenius):** *(Fuente: repo, `docs/documento_tecnico_base.md`, `src/chem_bio_meta/coupled_models.py`)*
   $$\ln\!\left(\frac{k_{\text{mod}}}{k_0}\right) = -\frac{\Delta G_{\text{mag}}(\Omega, \Delta\mu)}{R\,T_{\text{loc}}}$$
   * $k_{\text{mod}}, k_0$: constante cinética modulada y basal [$\text{s}^{-1}$], `[NO_CONFIRMADO: k_0]`; $\Delta G_{\text{mag}}$: perturbación de energía libre de activación [$\text{J}\cdot\text{mol}^{-1}$], `[NO_CONFIRMADO: \Delta G_{\text{mag}}]`; $R = 8{,}314462618\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ `[HECHO]`; $T_{\text{loc}}$: temperatura local en la interfaz [$\text{K}$], `[NO_CONFIRMADO: T_{\text{loc}}]`; $\Omega$: frecuencia angular Floquet [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \Omega]`; $\Delta\mu$: amplitud de modulación magnética [$\text{H}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: \Delta\mu]`.

2. **Compresión de rango dinámico en biosensado ($S_{\text{log}}$):** *(Fuente: repo, `src/chem_bio_meta/coupled_models.py`)*
   $$S_{\text{log}}(c_a) = \kappa\,\log_{10}\!\left(1 + \frac{c_a}{c_0 + \epsilon_{\text{ruido}}}\right)$$
   * $S_{\text{log}}$: salida normalizada del biosensor [adimensional, `1`]; $\kappa$: factor de calibración [adimensional, `1`]; $c_a$: concentración de analito [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: c_a]`; $c_0$: concentración de referencia [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: c_0]`; $\epsilon_{\text{ruido}}$: piso de ruido equivalente en analito [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: \epsilon_{\text{ruido}}]`.

3. **Ganancia y relación señal-ruido en decibelios ($\text{SNR}_{\text{dB}}$):** *(Fuente: repo, `docs/documento_tecnico_base.md`, `coupled_models.py`)*
   $$\text{SNR}_{\text{dB}} = 10\log_{10}\!\left(\frac{P_{\text{sig}}}{P_{\text{th}} + P_{\text{las}} + P_{\text{mec}}}\right)$$
   * $\text{SNR}_{\text{dB}}$: relación señal-ruido [dB, adimensional]; $P_{\text{sig}}, P_{\text{th}}, P_{\text{las}}, P_{\text{mec}}$: potencias de señal y ruidos térmico, láser residual y mecánico [$\text{W}$], `[NO_CONFIRMADO: P_{\text{th}}, P_{\text{mec}}]`.

4. **Entropía informacional y de Shannon/von Neumann:** *(Extensión derivada `[HECHO]`/`[MODELO]`)*
   $$H_{\text{Sh}}(\mathbf{p}) = -\sum_{m=1}^{M} p_m \ln p_m, \qquad S_{\text{vN}}(\hat{\rho}) = -\operatorname{Tr}\!\left(\hat{\rho}\ln\hat{\rho}\right)$$
   * $H_{\text{Sh}}$: entropía de Shannon de estados de medición o reservorio [nats, adimensional]; $p_m$: probabilidad del estado $m$ [adimensional]; $S_{\text{vN}}$: entropía de von Neumann del estado cuántico $\hat{\rho}$ [adimensional]; $\hat{\rho}$: matriz densidad [adimensional].

5. **Regularización logarítmica adimensional y complejidad algorítmica:** *(Fuente: repo, `src/algorithms/hybrid_optimizer.py`)*
   $$\mathcal{R}_{\text{log}}(\boldsymbol{\theta}) = \lambda_{\text{log}} \sum_{j=1}^{p} \ln\!\left(1 + \left(\frac{\theta_j}{\omega_{\text{ref}}}\right)^2\right)$$
   * $\mathcal{R}_{\text{log}}$: término de penalización suave que evita divergencia de parámetros en escalas dispares [adimensional]; $\lambda_{\text{log}} \ge 0$: peso de regularización [adimensional]; $\theta_j$: parámetro variacional $j$ [$\text{rad}\cdot\text{s}^{-1}$ o $\text{rad}$]; $\omega_{\text{ref}} > 0$: escala de normalización dimensional [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \omega_{\text{ref}}]`. En el análisis algorítmico, las transformadas rápidas de Fourier (FFT) y búsqueda en árboles espectrales operan en $\mathcal{O}(N\log N)$ y $\mathcal{O}(\log N)$, mitigando el coste clásico frente a la simulación exacta de $n_q$ cúbits en $\mathcal{O}(d_c\,n_q\,2^{n_q})$.

### 2.3 Papel de las Matemáticas Complejas, Tensores y Espacios de Hilbert

`[HECHO]` / `[MODELO]` Cuatro estructuras en variable compleja y geometría tensorial articulan la física del proyecto:

1. **Funciones de respuesta causal en frecuencia ($\varepsilon(\omega)$, $\tilde{\chi}(\omega)$):** *(Fuente: repo, `docs/documento_tecnico_base.md`, `src/chem_bio_meta/coupled_models.py`)*
   $$\varepsilon(\omega) = \varepsilon'(\omega) + i\,\varepsilon''(\omega), \qquad \tilde{\chi}(\omega) = \chi'(\omega) + i\,\chi''(\omega) = \frac{\chi_0\,\omega_0^2}{\left(\omega_0^2 - \omega^2\right) - i\,\left(2\,\alpha\,\omega^2\right)}$$
   * $\varepsilon(\omega), \varepsilon', \varepsilon''$: permitividad relativa compleja, parte dispersiva y parte disipativa [adimensional]; $\tilde{\chi}(\omega), \chi', \chi''$: susceptibilidad magnética compleja [adimensional]; $\chi_0$: susceptibilidad estática [adimensional]; $\omega, \omega_0$: frecuencia angular de excitación y resonancia [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \omega_0]`; $\alpha$: constante de amortiguamiento de Gilbert [adimensional, $\approx 10^{-5}$ en Bi:YIG `[HECHO]`]. Las partes real e imaginaria satisfacen las relaciones de Kramers–Kronig por causalidad `[HECHO]`.

2. **Propagación de ondas, parámetro de orden ODLRO y métrica analógica de Gordon:** *(Fuente: repo, `docs/documento_tecnico_base.md`, `src/chem_bio_meta/gordon_kerr_analog.py`)*
   $$\Psi(\mathbf{r}, t) = \sqrt{\rho(\mathbf{r}, t)}\,e^{i\theta(\mathbf{r}, t)}, \qquad g_{\mu\nu} = \bar{g}_{\mu\nu} + \left(1 - c_*^2\right) V_\mu V_\nu$$
   * $\Psi(\mathbf{r}, t)$: parámetro de orden complejo del condensado de magnones [$\text{m}^{-3/2}$]; $\rho(\mathbf{r}, t)$: densidad del condensado [$\text{m}^{-3}$], `[NO_CONFIRMADO: \rho_0]`; $\theta(\mathbf{r}, t)$: fase coherente [$\text{rad}$]; $g_{\mu\nu}, \bar{g}_{\mu\nu}$: tensor métrico efectivo de Gordon y métrica plana de fondo [adimensional en unidades normalizadas]; $c_* = 1/n_{\text{eff}}$: velocidad de fase normalizada [adimensional]; $V_\mu$: 1-forma de 4-velocidad efectiva del medio [adimensional] (Liberati, Tricella & Visser, 2018, arXiv:`1803.03933`).

3. **Estabilidad en el plano complejo $\mathbb{C}$:** *(Extensión derivada para control de cavidad y redes químicas `[HECHO]`/`[MODELO]`)*
   Para todo sistema linealizado en torno a un punto de equilibrio ($\delta\dot{\mathbf{x}} = \mathbf{J}\,\delta\mathbf{x}$) o lazo de realimentación con función de transferencia $G_{\text{OL}}(s)$ ($s = \sigma + i\omega \in \mathbb{C}$), la estabilidad asintótica exige que todos los autovalores $\lambda_m(\mathbf{J})$ y polos del lazo cerrado cumplan $\operatorname{Re}(s_m) < 0$.

4. **Espacios de Hilbert $\mathcal{H} = (\mathbb{C}^2)^{\otimes n_q}$, Hamiltonianos y dinámica abierta de Lindblad:** *(Fuente: repo, `src/quantum_core/ansatz_hamiltonian.py`, `variational_zne_simulator.py`, `data/parametros_simbolicos.csv`)*
   $$\frac{d\hat{\rho}}{dt} = -\frac{i}{\hbar}\left[\hat{H}(\boldsymbol{\theta}, t), \hat{\rho}\right] + \sum_{k} \gamma_k \left(\hat{L}_k \hat{\rho} \hat{L}_k^\dagger - \frac{1}{2}\left\{\hat{L}_k^\dagger \hat{L}_k, \hat{\rho}\right\}\right)$$
   * $\hat{\rho}$: operador densidad en $\mathcal{H}$ [adimensional]; $\hat{H}(\boldsymbol{\theta}, t)$: Hamiltoniano efectivo parametrizado [$\text{J}$]; $\hbar = 1{,}054571817 \times 10^{-34}\ \text{J}\cdot\text{s}$ `[HECHO]`; $\gamma_k$: tasa de salto disipativo del canal $k$ [$\text{s}^{-1}$], `[NO_CONFIRMADO: \gamma_k]`; $\hat{L}_k$: operador de salto de Lindblad [adimensional].

---

## 3. Catálogo Exhaustivo de Propuestas de Investigación por Áreas de Convergencia

Cada propuesta de los Bloques A, B, C y D detalla explícitamente su procedencia (**Fuente: repo** vs. **Extensión derivada**) e incluye los cinco apartados obligatorios: **(a)** objetivo y mecanismo, **(b)** rol nano/metamaterial, **(c)** modelo matemático en LaTeX con variables SI en una línea, **(d)** algoritmo con complejidad $\mathcal{O}(\cdot)$ y criterio de convergencia, y **(e)** aplicaciones y métricas de validación.

---

### Bloque A — Metamateriales Químico-Reactivos y Nanoplataformas Catalíticas

#### Propuesta A.1: Catálisis Química Modulada por Espín y Magnones sobre Películas Bi:YIG/GGG con Bombeo Paramétrico Floquet

* **Procedencia:** **Fuente: repo** (`docs/documento_tecnico_base.md`, `src/chem_bio_meta/coupled_models.py`, `src/quantum_core/ansatz_hamiltonian.py`, `data/parametros_simbolicos.csv`) + **Extensión derivada** (integración con cinética heterogénea superficial).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[HIPÓTESIS]` Modular selectivamente la constante de velocidad $k_{\text{mod}}$ de reacciones superficiales sensibles al espín (recombinación de pares radicalarios o etapas de transferencia electrónica dependientes de multiplicidad) mediante campos magnéticos oscilantes y condensados coherentes de magnones en películas delgadas de Bi:YIG/GGG a temperatura ambiente, sin elevar destructivamente la temperatura global del medio.

**(b) Rol de la nanotecnología y los metamateriales**
`[HECHO]` / `[MODELO]` La película epitaxial de Bi:YIG ($d_{\text{Bi:YIG}} = 2{,}0 \times 10^{-8}\ \text{m}$ sobre sGGG, $\alpha \approx 10^{-5}$; Divinskiy et al., 2021) soporta ondas de espín y condensados BEC con propagación coherente milimétrica y pérdidas térmicas mínimas. Una sobrecapa nanodieléctrica ultra-fina separa químicamente la superficie de Bi:YIG del electrolito/reactivo mientras preserva el acoplamiento magnético de campo cercano bajo bombeo paramétrico Floquet $\mu_{\text{eff}}(t) = \mu_0 + \Delta\mu\cos(\Omega t)$.

**(c) Modelo matemático**
`[MODELO]` / `[HIPÓTESIS]` Acoplamiento de susceptibilidad compleja $\tilde{\chi}(\omega)$ con la ecuación logarítmica de Eyring y el balance térmico interfacial:

$$\tilde{\chi}(\omega) = \frac{\chi_0\,\omega_0^2}{\left(\omega_0^2 - \omega^2\right) - i\,\left(2\,\alpha\,\omega^2\right)}, \qquad \ln\!\left(\frac{k_{\text{mod}}}{k_0}\right) = -\frac{\Delta G_{\text{mag}}(\Omega, \Delta\mu)}{R\,T_{\text{loc}}}$$

$$q_{\text{mag}} = \frac{1}{2}\,\Omega\,\mu_0\,\chi''(\Omega)\,H_{\text{loc}}^2, \qquad T_{\text{loc}} = T_0 + R_{\text{th}}\,q_{\text{mag}}\,d_{\text{Bi:YIG}}$$

* $\tilde{\chi}(\omega), \chi''(\Omega)$: susceptibilidad compleja y su parte disipativa [adimensional, `1`].
* $\chi_0$: susceptibilidad magnética estática [adimensional, `1`], `[NO_CONFIRMADO: \chi_0]`.
* $\omega, \omega_0, \Omega$: frecuencias angulares de sonda, resonancia ferromagnética y bombeo Floquet [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \omega_0, \Omega]`.
* $\alpha$: amortiguamiento de Gilbert en Bi:YIG [adimensional, $\approx 10^{-5}$ `[HECHO]`].
* $k_{\text{mod}}, k_0$: constantes cinéticas modulada y basal de primer orden [$\text{s}^{-1}$], `[NO_CONFIRMADO: k_0]`.
* $\Delta G_{\text{mag}}$: variación de barrera de activación inducida por espín [$\text{J}\cdot\text{mol}^{-1}$], `[NO_CONFIRMADO: \Delta G_{\text{mag}}]`.
* $R$: constante universal de gases [$8{,}314462618\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ `[HECHO]`].
* $T_{\text{loc}}, T_0$: temperatura local interfacial y temperatura de baño [$\text{K}$], `[NO_CONFIRMADO: T_{\text{loc}}]`.
* $q_{\text{mag}}$: densidad volumétrica de potencia magnética disipada [$\text{W}\cdot\text{m}^{-3}$].
* $\mu_0, \Delta\mu$: permeabilidad magnética base y amplitud de modulación Floquet [$\text{H}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: \mu_0, \Delta\mu]`.
* $H_{\text{loc}}$: amplitud del campo magnético local RF [$\text{A}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: H_{\text{loc}}]`.
* $R_{\text{th}}$: resistencia térmica interfacial por unidad de área [$\text{K}\cdot\text{m}^2\cdot\text{W}^{-1}$], `[NO_CONFIRMADO: R_{\text{th}}]`.
* $d_{\text{Bi:YIG}}$: espesor de la película Bi:YIG [$2{,}0 \times 10^{-8}\ \text{m}$ `[HECHO]`].

**(d) Algoritmo asociado**

* **Estructura (Barrido Espectral-Cinético con Restricción Térmica):**
  1. Discretizar la rejilla de frecuencias $\Omega_m$ ($m = 1, \dots, N_\omega$) y amplitudes $\Delta\mu_n$ ($n = 1, \dots, N_\mu$).
  2. Evaluar $\tilde{\chi}(\Omega_m)$, $q_{\text{mag}}(\Omega_m, H_{\text{loc}})$ y $T_{\text{loc}}$; descartar puntos que violen $T_{\text{loc}} - T_0 > \Delta T_{\text{lim}}$.
  3. Calcular $\ln(k_{\text{mod}}/k_0)$ y maximizar el cociente de selectividad $\mathcal{S}_{\text{cat}} = \ln(k_{\text{mod}}^{(1)}/k_{\text{mod}}^{(2)})$ mediante búsqueda adaptativa o descenso proyectado.
* **Complejidad:** Temporal $\mathcal{O}(N_\omega N_\mu)$ en barrido inicial y $\mathcal{O}(K_{\text{it}} \cdot p)$ en refinamiento local ($p = 2$ variables); espacial $\mathcal{O}(N_\omega + N_\mu)$.
* **Criterio de convergencia:** $|\mathcal{S}_{\text{cat}}^{(k)} - \mathcal{S}_{\text{cat}}^{(k-1)}| < \text{tol}_J$ y $\|(\Omega_k, \Delta\mu_k) - (\Omega_{k-1}, \Delta\mu_{k-1})\|_2 < \text{tol}_x$, con $T_{\text{loc}} - T_0 \le \Delta T_{\text{lim}}$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Catálisis selectiva en síntesis fina sensible al espín y estudio controlado de efectos magnéticos en cinética interfacial.
* **Métricas de validación:** Factor de modulación cinética $\ln(k_{\text{mod}}/k_0)$ (simbólico, `[NO_CONFIRMADO: \Delta G_{\text{mag}}]`), incremento térmico medido $\Delta T_{\text{loc}} < 1\ \text{K}$ *(umbral ilustrativo de diseño)* y estabilidad de la resonancia ferromagnética en espectroscopía BLS (contraste $>10^{10}$ `[HECHO]`).

---

#### Propuesta A.2: Metasuperficies Fotónicas Antena-Reactor para Fotocatálisis Selectiva por Campo Cercano ($E_{\text{loc}}$) y Disipación Controlada

* **Procedencia:** **Fuente: repo** (`src/chem_bio_meta/coupled_models.py`, ecuación de disipación electromagnética $q_{\text{em}}$) + **Extensión derivada** apoyada en literatura abierta verificada (Liu et al., 2025, *Nature Communications* 16:2245, DOI `10.1038/s41467-025-57569-0`, CC BY-NC-ND 4.0; Yin et al., 2026, *Nature Communications* 17:2672, DOI `10.1038/s41467-026-69581-z`, Open Access).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[HECHO]` / `[MODELO]` Separar y cuantificar las contribuciones no térmicas (inyección de portadores calientes y transferencia resonante de energía plasmónica) frente al calentamiento fototérmico puro ($q_{\text{em}}$) en nanoarquitecturas antena-reactor, dirigiendo selectivamente rutas de disociación o reducción catalítica. En sistemas prototípicos Au–$[\text{Fe(bpy)}_3]^{2+}$ (Liu et al., 2025) y heteroestructuras Ag–Ir (Yin et al., 2026), la geometría de acoplamiento determina el balance entre transferencia de carga, transferencia de energía y estabilidad catalítica.

**(b) Rol de la nanotecnología y los metamateriales**
`[HECHO]` / `[MODELO]` Una metasuperficie periódica de nanoantenas plasmónicas o dieléctricas de alto índice concentra el campo incidente $E_0$ en *hotspots* catalíticos con factor de realce $|E_{\text{loc}}/E_0|$, acoplando energía hacia sitios reactores (metales catalíticos o complejos de coordinación) mientras la sintonización geométrica controla la parte imaginaria de la permitividad efectiva $\varepsilon''(\omega)$.

**(c) Modelo matemático**
`[MODELO]` Disipación electromagnética local (repo: `coupled_models.py`) acoplada a la tasa fotocatalítica total en escala logarítmica con separación térmico / no-térmico:

$$q_{\text{em}}(\omega) = \frac{1}{2}\,\omega\,\varepsilon_0\,\varepsilon''(\omega)\,|E_{\text{loc}}(\omega)|^2$$

$$\ln\!\left(\frac{k_{\text{cat}}}{k_{\text{dark}}}\right) = \ln\!\left(1 + \eta_{\text{hc}}\,\frac{|E_{\text{loc}}(\omega)|^2}{E_{\text{sat}}^2}\right) + \frac{E_a}{R}\left(\frac{1}{T_0} - \frac{1}{T_{\text{loc}}(q_{\text{em}})}\right)$$

* $q_{\text{em}}(\omega)$: densidad volumétrica de potencia disipada por pérdidas dieléctricas/ópticas [$\text{W}\cdot\text{m}^{-3}$].
* $\omega$: frecuencia angular óptica [$\text{rad}\cdot\text{s}^{-1}$].
* $\varepsilon_0$: permitividad del vacío [$8{,}8541878128 \times 10^{-12}\ \text{F}\cdot\text{m}^{-1}$ `[HECHO]`].
* $\varepsilon''(\omega)$: parte imaginaria de la permitividad relativa compleja $\varepsilon(\omega) = \varepsilon' + i\varepsilon''$ [adimensional, `1`].
* $E_{\text{loc}}(\omega)$: amplitud compleja del campo eléctrico local confinado [$\text{V}\cdot\text{m}^{-1}$].
* $k_{\text{cat}}, k_{\text{dark}}$: constantes cinéticas bajo iluminación y en oscuridad [$\text{s}^{-1}$], `[NO_CONFIRMADO: k_{\text{dark}}]`.
* $\eta_{\text{hc}}$: eficiencia cuántica efectiva de portadores calientes/transferencia resonante [adimensional, `1`], `[NO_CONFIRMADO: \eta_{\text{hc}}]`.
* $E_{\text{sat}}$: escala de campo de saturación fotoquímica [$\text{V}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: E_{\text{sat}}]`.
* $E_a$: energía de activación aparente [$\text{J}\cdot\text{mol}^{-1}$], `[NO_CONFIRMADO: E_a]`.
* $T_0, T_{\text{loc}}$: temperatura basal y temperatura local bajo disipación $q_{\text{em}}$ [$\text{K}$], `[NO_CONFIRMADO: T_{\text{loc}}]`.

**(d) Algoritmo asociado**

* **Estructura (Separación de Mecanismos y Optimización Espectral):**
  1. Resolver el campo cercano $E_{\text{loc}}(\mathbf{r}, \omega)$ sobre una celda unitaria periódica (método RCWA o FDTD reducido en 2D/3D).
  2. Integrar $q_{\text{em}}(\omega)$ y resolver el estado estacionario térmico $\nabla \cdot (\kappa_{\text{th}}\nabla T_{\text{loc}}) + q_{\text{em}} = 0$.
  3. Descomponer la ganancia cinética $\ln(k_{\text{cat}}/k_{\text{dark}})$ en fracción fototérmica vs. no térmica y optimizar los parámetros geométricos de la nanoantena (radio, espaciado, espesor de capa espaciadora) maximizando la selectividad no térmica.
* **Complejidad:** RCWA en $M_g$ armónicos espaciales: $\mathcal{O}(N_\omega M_g^3)$ temporal, $\mathcal{O}(M_g^2)$ espacial; resolutor térmico en malla de $N_x$ nodos mediante gradiente conjugado precondicionado: $\mathcal{O}(N_x \log N_x)$.
* **Criterio de convergencia:** Error relativo en la energía de campo cercano $\|E_{\text{loc}}^{(k)} - E_{\text{loc}}^{(k-1)}\|_2 / \|E_{\text{loc}}^{(k)}\|_2 < 10^{-5}$ y residuo térmico $< 10^{-6}\ \text{K}$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Fotocatálisis solar selectiva (evolución de $\text{H}_2$, reformado seco de $\text{CH}_4/\text{CO}_2$, síntesis química de bajo consumo energético).
* **Métricas de validación:** Factor de realce cuadrático de campo $|E_{\text{loc}}/E_0|^2$ (simbólico en modelo), fracción de contribución no térmica (en literatura de referencia: $\sim 54\%\text{–}57\%$ en Au–$[\text{Fe(bpy)}_3]^{2+}$ `[HECHO]`, Liu et al., 2025), selectividad de producto y estabilidad operativa en horas (`[NO_CONFIRMADO: \tau_{\text{cat}}]` para el diseño propio).

---

#### Propuesta A.3: Reacción-Difusión Nanoestructurada con Gradientes Programables de Concentración y Autoensamblaje Dirigido

* **Procedencia:** **Fuente: repo** (`src/chem_bio_meta/coupled_models.py`, `reaction_diffusion_step_1d` y condición CFL) + **Extensión derivada** (acoplamiento 2D/3D con potenciales químicos inducidos por metasuperficies y autoensamblaje supramolecular).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` Controlar patrones espaciales de concentración molar $c_i(\mathbf{r}, t)$ y dirigir procesos de autoensamblaje químico/supramolecular mediante paisajes espaciales de constante cinética $k_r(\mathbf{r})$ y difusividad efectiva $D_i(\mathbf{r})$ programados por nanoestructuras superficiales.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` Una superficie nanopatterned con metasuperficie fototérmica/plasmonica o matriz de nanocanales modula localmente $E_{\text{loc}}(\mathbf{r})$ y $T_{\text{loc}}(\mathbf{r})$, induciendo gradientes controlados de $k_r(\mathbf{r})$ y fuerzas dielectroforéticas/termoforéticas que actúan como plantillas dinámicas sin contacto para el autoensamblaje de bloques moleculares o nanopartículas.

**(c) Modelo matemático**
`[MODELO]` Extensión multidimensional de la ecuación de reacción-difusión del repositorio (`coupled_models.py`) con arrastre por gradiente de campo y condición de estabilidad numérica CFL:

$$\frac{\partial c_i}{\partial t} = \nabla \cdot \!\left(D_i(\mathbf{r})\,\nabla c_i - \mu_{\text{dep}, i}\,c_i\,\nabla|E_{\text{loc}}|^2\right) + \sum_{r=1}^{N_R} \nu_{ir}\,k_r(\mathbf{r}, T_{\text{loc}})\prod_{j=1}^{N_S} c_j^{\alpha_{jr}}$$

$$\text{CFL}_d = \max_{\mathbf{r}, i}\!\left(\frac{D_i(\mathbf{r})\,\Delta t}{\Delta x^2}\right) \le \frac{1}{2d}$$

* $c_i(\mathbf{r}, t)$: concentración molar de la especie química $i$ [$\text{mol}\cdot\text{m}^{-3}$].
* $D_i(\mathbf{r})$: coeficiente de difusión efectiva [$\text{m}^2\cdot\text{s}^{-1}$].
* $\mu_{\text{dep}, i}$: movilidad dielectroforética efectiva [$\text{m}^4\cdot\text{V}^{-2}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \mu_{\text{dep}, i}]`.
* $E_{\text{loc}}$: campo eléctrico local confinado [$\text{V}\cdot\text{m}^{-1}$].
* $\nu_{ir}$: coeficiente estequiométrico de la especie $i$ en la reacción $r$ [adimensional, `1`].
* $k_r$: constante cinética de la reacción $r$ [$\text{s}^{-1}$ en primer orden; $(\text{mol}\cdot\text{m}^{-3})^{1-\sum_j \alpha_{jr}}\cdot\text{s}^{-1}$ en general], `[NO_CONFIRMADO: k_r]`.
* $\alpha_{jr}$: orden parcial de reacción de la especie $j$ en la reacción $r$ [adimensional, `1`].
* $\Delta t, \Delta x$: paso temporal [$\text{s}$] y espaciado de malla [$\text{m}$]; $d \in \{1, 2, 3\}$: dimensión espacial [adimensional].

**(d) Algoritmo asociado**

* **Estructura (Esquema IMEX / Crank-Nicolson con Operador Dividido):**
  1. Para $d = 1$, usar el esquema explícito verificado en `coupled_models.py` sujeto a $\text{CFL}_1 \le 0{,}5$; para $d \in \{2, 3\}$ con términos rígidos (*stiff*), aplicar integración implícita-explícita (IMEX): difusión implícita vía FFT o ADI y reacción/arrastre explícito con proyección de positividad $c_i \ge 0$.
  2. Imponer condiciones de frontera de Neumann nulas ($\mathbf{n} \cdot \mathbf{J}_i = 0$) para conservación de masa.
* **Complejidad:** Temporal $\mathcal{O}(N_t\,N_S\,N_g \log N_g)$ con difusión espectral FFT ($N_g$ nodos, $N_t$ pasos, $N_S$ especies) o $\mathcal{O}(N_t\,N_S\,N_g)$ en explícito 1D; espacial $\mathcal{O}(N_S N_g)$.
* **Criterio de convergencia:** Error relativo de conservación de masa $|\int \sum_i m_i c_i\,dV - M_0| / M_0 < 10^{-8}$ y estacionariedad $\|\mathbf{c}^{(n+1)} - \mathbf{c}^{(n)}\|_\infty / (\Delta t\,\|\mathbf{c}^{(n)}\|_\infty) < \text{tol}_{\text{ss}}$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Microreactores catalíticos con selectividad espacial, autoensamblaje dirigido de cristales coloidales y sustratos SERS reproducibles.
* **Métricas de validación:** Fidelidad espacial de patrones de concentración (correlación $R^2$ entre mapa simulado y microscopía de fluorescencia/Raman, `[NO_CONFIRMADO: R^2_{\text{pat}}]`), residuo de conservación de masa en simulación (`< 1e-8`, criterio numérico) y uniformidad de dominio autoensamblado.

---

### Bloque B — Interfaz Nano-Bio-Metamaterial

#### Propuesta B.1: Biosensor Magnónico Pasivo con Transducción Logarítmica $S_{\text{log}}$ y Límite Térmico en Medios Acuosos

* **Procedencia:** **Fuente: repo** (`docs/documento_tecnico_base.md`, `src/chem_bio_meta/coupled_models.py`, `src/chem_bio_meta/bls_microwave_coupling.py`, `data/parametros_simbolicos.csv`) + **Extensión derivada** (acoplamiento de analitos paramagnéticos/superparamagnéticos marcados en interfaz acuosa).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` / `[HIPÓTESIS]` Detectar analitos biológicos marcados con nanopartículas superparamagnéticas (SPIONs) o especies paramagnéticas en concentración $c_a$ midiendo el corrimiento de frecuencia/fase del pico BLS de magnones en Bi:YIG ($f_0 = 2{,}9\ \text{GHz}$ `[HECHO]` bajo $\mu_0 H_0 = 0{,}100\ \text{T}$) bajo operación estrictamente pasiva sobre el volumen biológico para evitar calentamiento dieléctrico del agua.

**(b) Rol de la nanotecnología y los metamateriales**
`[HECHO]` / `[MODELO]` La película de Bi:YIG de $20\ \text{nm}$ excitada por corriente de espín dc ($I_C = 1{,}3\ \text{mA}$, Divinskiy et al., 2021) se aísla del canal microfluídico mediante una barrera dieléctrica nanométrica funcionalizada con bioreceptores (anticuerpos/aptámeros). La unión del analito altera el campo dipolar magnético local $\Delta H_{\text{bio}}(c_a)$ sin irradiar microondas sobre la muestra biológica, produciendo una señal dispersada BLS $P_{\text{BEC}}$ amplificada más de un orden de magnitud sobre el umbral $I \ge I_C$ (`bls_microwave_coupling.py`).

**(c) Modelo matemático**
`[MODELO]` Transducción logarítmica $S_{\text{log}}$, isoterma de adsorción de Langmuir, relación señal-ruido en dB y restricción térmica en agua:

$$S_{\text{log}}(c_a) = \kappa\,\log_{10}\!\left(1 + \frac{c_a}{c_0 + \epsilon_{\text{ruido}}}\right), \qquad \theta_{\text{ads}}(c_a) = \frac{c_a}{K_D + c_a}$$

$$\Delta\omega_{\text{bio}}(c_a) = \gamma_e\,\mu_0\,\Delta H_{\max}\,\theta_{\text{ads}}(c_a), \qquad \text{LOD} = 3\,\frac{\sigma_{\text{ruido}}}{|\partial S_{\text{log}}/\partial c_a|_{c_a \to 0}}$$

$$q_{\text{em,agua}}(\omega) = \frac{1}{2}\,\omega\,\varepsilon_0\,\varepsilon''_{\text{agua}}(\omega)\,|E_{\text{fuga}}|^2 \le q_{\text{bio,max}}$$

* $S_{\text{log}}$: señal normalizada en escala logarítmica [adimensional, `1`].
* $\kappa$: factor de ganancia de transducción [adimensional, `1`].
* $c_a, c_0, \epsilon_{\text{ruido}}$: concentración de analito, referencia y piso de ruido [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: c_a, c_0, \epsilon_{\text{ruido}}]`.
* $\theta_{\text{ads}}$: fracción de sitios receptores ocupados [adimensional, `1`]; $K_D$: constante de disociación [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: K_D]`.
* $\Delta\omega_{\text{bio}}$: corrimiento angular de resonancia magnónica [$\text{rad}\cdot\text{s}^{-1}$]; $\gamma_e \approx 1{,}76086 \times 10^{11}\ \text{rad}\cdot\text{s}^{-1}\cdot\text{T}^{-1}$: razón giromagnética electrónica `[HECHO]`.
* $\Delta H_{\max}$: perturbación de campo magnético a saturación superficial [$\text{A}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: \Delta H_{\max}]`.
* $\text{LOD}$: límite de detección [$\text{mol}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: \text{LOD}]`; $\sigma_{\text{ruido}}$: desviación estándar del blanco [adimensional].
* $E_{\text{fuga}}$: campo eléctrico residual que penetra en el medio acuoso [$\text{V}\cdot\text{m}^{-1}$]; $q_{\text{bio,max}}$: límite admisible de densidad de calentamiento celular [$\text{W}\cdot\text{m}^{-3}$], `[NO_CONFIRMADO: q_{\text{bio,max}}]`.

**(d) Algoritmo asociado**

* **Estructura (Calibración Inversa Logarítmica y Validación Térmica):**
  1. Adquirir espectro BLS en barrido de corriente $I \in [0, 2{,}0\ \text{mA}]$ y calcular $\text{SNR}_{\text{dB}}$ (`run_spin_current_bls_sweep`).
  2. Ajustar $(\kappa, c_0, \epsilon_{\text{ruido}}, K_D)$ mediante mínimos cuadrados no lineales (Levenberg–Marquardt) sobre estándares de calibración en escala logarítmica.
  3. Invertir $S_{\text{log}}$ para estimar $\hat{c}_a$ con intervalo de confianza por *bootstrap*, verificando en todo momento $q_{\text{em,agua}} \le q_{\text{bio,max}}$.
* **Complejidad:** Ajuste Levenberg–Marquardt con $N_{\text{cal}}$ puntos y $p = 4$ parámetros: $\mathcal{O}(K_{\text{it}}\,N_{\text{cal}}\,p^2)$ temporal y $\mathcal{O}(N_{\text{cal}})$ espacial.
* **Criterio de convergencia:** Reducción relativa de la norma del gradiente $\|\nabla \mathcal{L}_k\|_2 < 10^{-8}$ y $\text{SNR}_{\text{dB}} \ge \text{SNR}_{\min}$ *(umbral ilustrativo: $\ge 10\ \text{dB}$)*.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Detección ultrasensible de biomarcadores clínicos marcados magnéticamente en muestras líquidas opacas (donde la fluorescencia sufre autofluorescencia).
* **Métricas de validación:** $\text{LOD}$ `[NO_CONFIRMADO: \text{LOD}]`, rango dinámico en décadas de concentración ($\log_{10}(c_{\max}/\text{LOD})$, simbólico), $\text{SNR}_{\text{dB}}$ en banco BLS y $\Delta T_{\text{agua}} < 0{,}5\ \text{K}$ *(umbral ilustrativo de bioseguridad)*.

---

#### Propuesta B.2: Metasuperficie Dieléctrica de Gradiente para Biosensado Optofluídico Sin Espectrómetro y Acoplamiento a Redes Metabólicas

* **Procedencia:** **Extensión derivada** del marco `proyecto-cuantico-multiescala`, apoyada en literatura abierta verificada (Jahani et al., 2021, *Nature Communications* 12:3246, DOI `10.1038/s41467-021-23257-y`, CC BY 4.0; Kim et al., 2026, *Nature Communications* 17:7900, DOI `10.1038/s41467-026-74749-8`, Open Access).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[HECHO]` / `[MODELO]` Monitorizar en tiempo real concentraciones de biomoléculas, vesículas extracelulares o metabolitos secretados por redes celulares sin necesidad de espectrómetro de banco, codificando el desplazamiento espectral de resonancias dieléctricas de alto factor $Q$ en un desplazamiento espacial sobre una cámara CMOS bajo iluminación láser monocromática.

**(b) Rol de la nanotecnología y los metamateriales**
`[HECHO]` / `[MODELO]` Una metasuperficie dieléctrica de gradiente (resonadores sub-longitud de onda de silicio amorfo o $\text{TiO}_2$ cuyas dimensiones varían gradualmente a lo largo de la coordenada espacial $x$) convierte la posición espacial en frecuencia de resonancia $\omega_{\text{res}}(x)$. Al fluir un analito biológico con variación de índice $\Delta n_{\text{bio}}(c_a)$, el mínimo de transmisión/reflexión se desplaza a una nueva coordenada $\Delta x_{\text{res}}$, eliminando las pérdidas óhmicas y el calentamiento de los metales plasmónicos.

**(c) Modelo matemático**
`[MODELO]` Transmisión compleja Lorentziana/Fano dependiente de posición, sensibilidad refractométrica y acoplamiento a la cinética de una red metabólica de $N_M$ especies:

$$T_{\text{meta}}(x, \omega) = \left|t_0 + \frac{A_0\,\gamma_{\text{rad}}}{i\left(\omega - \omega_{\text{res}}(x) - S_\omega\,\Delta n_{\text{bio}}(c_a)\right) + \gamma_{\text{rad}} + \gamma_{\text{abs}}}\right|^2$$

$$\text{FOM} = \frac{S_\lambda}{\text{FWHM}}, \qquad \frac{d\mathbf{c}_{\text{met}}}{dt} = \mathbf{S}_{\text{est}}\,\mathbf{v}(\mathbf{c}_{\text{met}}, \mathbf{u}), \qquad \Delta n_{\text{bio}} = \sum_{i=1}^{N_M} \left(\frac{\partial n}{\partial c_i}\right) c_i$$

* $T_{\text{meta}}(x, \omega)$: transmitancia óptica medida en el píxel $x$ [adimensional, `1`].
* $t_0, A_0$: amplitudes complejas de fondo y acoplamiento resonante [adimensional, `1`].
* $\omega_{\text{res}}(x)$: frecuencia angular de resonancia nominal en la coordenada $x$ [$\text{rad}\cdot\text{s}^{-1}$].
* $\gamma_{\text{rad}}, \gamma_{\text{abs}}$: tasas de decaimiento radiativo y por absorción [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \gamma_{\text{rad}}, \gamma_{\text{abs}}]`.
* $S_\omega, S_\lambda$: sensibilidad espectral por unidad de índice refractivo [$\text{rad}\cdot\text{s}^{-1}\cdot\text{RIU}^{-1}$ y $\text{m}\cdot\text{RIU}^{-1}$].
* $\text{FOM}$: figura de mérito refractométrica [$\text{RIU}^{-1}$]; $\text{FWHM}$: ancho espectral a media altura [$\text{m}$].
* $\mathbf{c}_{\text{met}}$: vector de concentraciones de metabolitos [$\text{mol}\cdot\text{m}^{-3}$]; $\mathbf{S}_{\text{est}}$: matriz estequiométrica [adimensional]; $\mathbf{v}$: vector de flujos metabólicos [$\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$]; $\mathbf{u}$: estímulos externos [varias unidades SI].
* $\partial n / \partial c_i$: incremento específico de índice de refracción [$\text{m}^3\cdot\text{mol}^{-1}$], `[NO_CONFIRMADO: \partial n/\partial c_i]`.

**(d) Algoritmo asociado**

* **Estructura (Decodificación Espacial-Espectral + Estimación de Flujos Metabólicos):**
  1. Adquirir imagen CMOS $I(x, y, t)$ bajo láser monocromático y sustraer referencia en tampón sin analito.
  2. Localizar el centroide sub-píxel $\hat{x}_{\text{res}}(t)$ por ajuste de perfil Fano/Lorentziano y convertir a $\Delta n_{\text{bio}}(t)$ y $S_{\text{log}}(t)$.
  3. Estimar flujos metabólicos $\hat{\mathbf{v}}(t)$ mediante optimización convexa regularizada (análisis de balance de flujos dinámico restringido).
* **Complejidad:** Extracción de centroide en $N_{\text{px}}$ píxeles: $\mathcal{O}(N_{\text{px}})$ por fotograma; estimación de flujos sobre $N_R$ reacciones: $\mathcal{O}(N_R^3)$ (o $\mathcal{O}(N_R^2)$ con dispersión).
* **Criterio de convergencia:** Varianza residual del ajuste Fano $< 10^{-4}$ y residuo de balance estequiométrico $\|\dot{\mathbf{c}}_{\text{met}} - \mathbf{S}_{\text{est}}\hat{\mathbf{v}}\|_2 < \text{tol}_{\text{FBA}}$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Diagnóstico *point-of-care* libre de marcadores (proteínas, ADN, vesículas extracelulares) y monitorización continua de biorreactores de biología sintética.
* **Métricas de validación:** Referentes experimentales verificados en literatura (`[HECHO]`): $S_\lambda = 305\ \text{nm/RIU}$, $\text{FOM} = 68\ \text{RIU}^{-1}$ (Jahani et al., 2021) y $\text{FOM} = 67{,}2\ \text{RIU}^{-1}$ con $\text{LOD} = 388\ \text{pM}$ sin espectrómetro (Kim et al., 2026). Para la plataforma integrada con red metabólica: $\text{LOD}$ y $\text{FOM}$ propios quedan `[NO_CONFIRMADO: \text{LOD}_{\text{meta}}, \text{FOM}_{\text{meta}}]`.

---

#### Propuesta B.3: Transducción Magneto-Mecánica de Baja Frecuencia ($f_{\text{bio}} < 10^5\ \text{Hz}$) y Liberación Controlada sin Calentamiento Dieléctrico

* **Procedencia:** **Fuente: repo** (`docs/documento_tecnico_base.md`, restricción física de calentamiento en GHz y banda segura `f_bio < 1e5 Hz`) + **Extensión derivada** (acoplamiento magneto-acústico y liberación controlada en hidrogeles/membranas).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` / `[HIPÓTESIS]` Actuar mecánicamente sobre portadores nanométricos o microestructuras celulares (apertura de canales mecanosensibles o liberación pulsada de fármacos/moléculas señalizadoras desde matrices poliméricas) usando campos magnéticos alternos de baja frecuencia ($f_{\text{bio}} < 10^5\ \text{Hz}$) donde la absorción dieléctrica del agua y el calentamiento por corrientes de Foucault son despreciables.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` Un metamaterial magneto-elástico o matriz de nanopartículas magnéticas anisotrópicas embebidas en un hidrogel biocompatible traduce el torque magnético $\boldsymbol{\tau}_m = \mathbf{m} \times \mathbf{B}(t)$ en deformación elástica localizada, modulando la permeabilidad difusiva $D_{\text{eff}}(t)$ de la matriz sin requerir elevación térmica destructiva.

**(c) Modelo matemático**
`[MODELO]` Dinámica viscoelástica compleja de la matriz acoplada a la ecuación de difusión de liberación controlada y restricción de tasa de absorción específica (SAR):

$$\left(-m_{\text{eff}}\,\omega_{\text{bio}}^2 + i\,\eta_{\text{visc}}\,\omega_{\text{bio}} + k_{\text{el}}\right)\tilde{u}(\omega_{\text{bio}}) = \tilde{F}_{\text{mag}}(\omega_{\text{bio}})$$

$$D_{\text{eff}}(t) = D_0 \exp\!\left(\beta_{\text{mec}}\,|\tilde{u}(\omega_{\text{bio}})|\right), \qquad \frac{M_{\text{rel}}(t)}{M_\infty} = 1 - \frac{8}{\pi^2}\sum_{n=0}^{\infty}\frac{1}{(2n+1)^2}\exp\!\left(-\frac{(2n+1)^2\pi^2}{L_h^2}\int_0^t D_{\text{eff}}(t')\,dt'\right)$$

* $m_{\text{eff}}, \eta_{\text{visc}}, k_{\text{el}}$: masa efectiva [$\text{kg}$], coeficiente de amortiguamiento viscoso [$\text{N}\cdot\text{s}\cdot\text{m}^{-1}$] y rigidez elástica [$\text{N}\cdot\text{m}^{-1}$], `[NO_CONFIRMADO: m_{\text{eff}}, \eta_{\text{visc}}, k_{\text{el}}]`.
* $\omega_{\text{bio}} = 2\pi f_{\text{bio}}$: frecuencia angular de actuación biológica [$\text{rad}\cdot\text{s}^{-1}$], con restricción $f_{\text{bio}} < 10^5\ \text{Hz}$ `[NO_CONFIRMADO: f_{\text{bio}}]`.
* $\tilde{u}(\omega_{\text{bio}}), \tilde{F}_{\text{mag}}(\omega_{\text{bio}})$: amplitud compleja de desplazamiento [$\text{m}$] y fuerza magneto-mecánica [$\text{N}$].
* $D_0, D_{\text{eff}}(t)$: difusividad basal y efectiva modulada [$\text{m}^2\cdot\text{s}^{-1}$]; $\beta_{\text{mec}}$: coeficiente de acoplamiento mecano-difusivo [$\text{m}^{-1}$], `[NO_CONFIRMADO: \beta_{\text{mec}}]`.
* $M_{\text{rel}}(t)/M_\infty$: fracción acumulada de carga liberada [adimensional, `1`]; $L_h$: espesor característico de la matriz [$\text{m}$], `[NO_CONFIRMADO: L_h]`.

**(d) Algoritmo asociado**

* **Estructura (Control de Perfil de Liberación por Pulsos de Frecuencia):**
  1. Calcular la función de respuesta mecánica compleja $H_{\text{mec}}(i\omega_{\text{bio}}) = \tilde{u}/\tilde{F}_{\text{mag}}$ y verificar estabilidad en $\mathbb{C}$ ($\operatorname{Re}(s_{\text{polos}}) < 0$).
  2. Optimizar la envolvente temporal del campo $B(t)$ en banda $f_{\text{bio}} < 10^5\ \text{Hz}$ para minimizar el error cuadrático frente a un perfil terapéutico objetivo $M_{\text{obj}}(t)$ sujeto a $\text{SAR} < \text{SAR}_{\max}$.
* **Complejidad:** Evaluación de la serie truncada a $N_{\text{mod}}$ términos en $N_t$ pasos: $\mathcal{O}(N_t N_{\text{mod}})$ temporal y $\mathcal{O}(N_t)$ espacial; optimización de control de $N_p$ pulsos por programación cuadrática secuencial (SQP): $\mathcal{O}(K_{\text{it}} N_p^3)$.
* **Criterio de convergencia:** Error integrado de liberación $\|M_{\text{rel}} - M_{\text{obj}}\|_2 / \|M_{\text{obj}}\|_2 < 10^{-3}$ y $\Delta T_{\text{tejido}} < 0{,}2\ \text{K}$ *(criterio ilustrativo de seguridad)*.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Liberación pulsada y reversible de fármacos o inductores transcripcionales en cultivos celulares y organoides.
* **Métricas de validación:** Razón de conmutación ON/OFF de liberación ($D_{\text{eff,ON}}/D_{\text{eff,OFF}}$, simbólico `[NO_CONFIRMADO: \beta_{\text{mec}}]`), viabilidad celular *in vitro* ($>95\%$ *objetivo ilustrativo*), y confirmación termográfica de calentamiento nulo ($\Delta T < 0{,}2\ \text{K}$).


---

### Bloque C — Computación Física, Química y Biológica + Algoritmos y Logaritmos

#### Propuesta C.1: Computación Variacional Híbrida con Mitigación de Errores ZNE / IC-ZNE y Regularización Logarítmica

* **Procedencia:** **Fuente: repo** (`src/quantum_core/ansatz_hamiltonian.py`, `src/quantum_core/variational_zne_simulator.py`, `src/algorithms/hybrid_optimizer.py`, `data/fuentes_abiertas_verificadas.csv`), apoyada en literatura abierta verificada (Mohammadipour & Li, 2025, arXiv:`2502.20673`; Koenig et al., 2024, arXiv:`2403.01608`, CC BY 4.0).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` Resolver problemas de estimación de estados fundamentales, ajuste de desintonías Floquet y optimización de observables físicos sobre Hamiltonianos efectivos $\hat{H}(\boldsymbol{\theta}, t)$ mediante circuitos cuánticos variacionales (*Hardware-Efficient Ansatz*, HEA) ejecutados en simulador clásico con ruido realista (canal despolarizante + error de lectura + deriva coherente) mitigado por Extrapolación a Ruido Cero estándar (**sZNE**) y Extrapolación por Circuito Invertido con *Pauli twirling* (**IC-ZNE**). El acceso a hardware cuántico real se bloquea explícitamente como `[NO_CONFIRMADO: backend_cuantico_objetivo]`.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` El Hamiltoniano efectivo parametrizado $\hat{H}(\boldsymbol{\theta}, t)/\hbar$ representa modos colectivos acoplados de un metamaterial magnónico de Bi:YIG sometido a bombeo paramétrico Floquet $\Omega$ con amortiguamiento de Gilbert $\alpha = 10^{-5}$. Los ángulos variacionales $\boldsymbol{\theta}$ codifican la desintonía y la amplitud de acoplamiento optimizadas para alcanzar una fase óptica objetivo $\Delta\phi_{\text{obj}}$.

**(c) Modelo matemático**
`[MODELO]` Hamiltoniano efectivo $2\times 2$ (`ansatz_hamiltonian.py`), funcional de pérdida con regularización logarítmica adimensional (`hybrid_optimizer.py`) y estimador extrapolado ZNE/IC-ZNE (`variational_zne_simulator.py`):

$$\frac{\hat{H}(\boldsymbol{\theta}, t)}{\hbar} = \begin{pmatrix} \frac{1}{2}\left(\omega_0 + \theta_0\right) & \left(g_{\text{eff}} + \theta_1\right)\cos(\Omega t) \\ \left(g_{\text{eff}} + \theta_1\right)\cos(\Omega t) & -\frac{1}{2}\left(\omega_0 + \theta_0\right) \end{pmatrix}$$

$$J_{\text{hib}}(\boldsymbol{\theta}) = \left(\hat{E}_{\text{IC-ZNE}}(\boldsymbol{\theta}) - E_{\text{obj}}\right)^2 + \lambda_{\text{log}} \sum_{j=1}^{p} \ln\!\left(1 + \left(\frac{\theta_j}{\omega_{\text{ref}}}\right)^2\right)$$

$$\hat{E}_{\text{ZNE}} = \sum_{m=1}^{M} c_m\,\bar{E}(\lambda_m), \qquad \sum_{m=1}^{M} c_m = 1, \qquad \sum_{m=1}^{M} c_m\,\lambda_m^k = 0 \quad (k = 1, \dots, M-1)$$

* $\hat{H}(\boldsymbol{\theta}, t)$: Hamiltoniano efectivo parametrizado [$\text{J}$]; $\hbar$: constante de Planck reducida [$1{,}054571817 \times 10^{-34}\ \text{J}\cdot\text{s}$ `[HECHO]`].
* $\omega_0, \Omega, g_{\text{eff}}$: frecuencia basal, frecuencia Floquet y acoplamiento efectivo [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \omega_0, \Omega, g_{\text{eff}}]`.
* $\theta_0, \theta_1$: parámetros variacionales de desintonía y acoplamiento [$\text{rad}\cdot\text{s}^{-1}$]; $\omega_{\text{ref}}$: escala de normalización [$\text{rad}\cdot\text{s}^{-1}$], `[NO_CONFIRMADO: \omega_{\text{ref}}]`.
* $\hat{E}_{\text{IC-ZNE}}, E_{\text{obj}}$: valor esperado mitigado $\langle Z_0 \rangle$ o fase estimada y valor objetivo [adimensional o $\text{rad}$].
* $\lambda_{\text{log}} \ge 0$: peso de regularización logarítmica [adimensional, `1`].
* $\lambda_m \in \{1, 3, 5\}$: factores impares de amplificación de ruido en ZNE [adimensional]; $c_m$: coeficientes de extrapolación de Richardson [adimensional]; $N_{\text{shots}}$: disparos por circuito [adimensional], `[NO_CONFIRMADO: N_{\text{shots}}]`; $n_q$: número de cúbits [adimensional], `[NO_CONFIRMADO: n_q]`; $d_c$: profundidad de capas del ansatz [adimensional], `[NO_CONFIRMADO: d_c]`.

**(d) Algoritmo asociado**

* **Estructura (Bucle Híbrido Variacional con IC-ZNE — `optimize_variational_ic_zne_loop`):**
  1. Preparar el circuito HEA de $n_q$ cúbits y profundidad $d_c$ ($p = 2\,d_c\,n_q$ ángulos variacionales).
  2. Aplicar *Pauli twirling* sobre $N_{\text{tw}}$ realizaciones aleatorias para transformar errores coherentes en ruido estocástico de Pauli y evaluar en factores de ruido $\lambda_m \in \{1, 3, 5\}$ con circuito invertido $U^\dagger U$.
  3. Estimar $\hat{E}_{\text{IC-ZNE}}(\boldsymbol{\theta})$ por extrapolación de Richardson y calcular el gradiente por diferencias finitas centradas o regla *parameter-shift*.
  4. Actualizar $\boldsymbol{\theta}_{k+1} = \boldsymbol{\theta}_k - \eta\,\nabla J_{\text{hib}}(\boldsymbol{\theta}_k)$ y comparar la solución con el régimen `SIMULATION_IDEAL`.
* **Complejidad:** Simulación clásica exacta por evaluación de circuito: temporal $\mathcal{O}(N_{\text{tw}}\,M\,d_c\,n_q\,2^{n_q})$ y espacial $\mathcal{O}(2^{n_q})$ (en CPU sin GPU con $15{,}6\ \text{GB}$ RAM, viable hasta $n_q \le 18\text{–}20$ cúbits en estado puro); bucle externo de optimización: $\mathcal{O}(K_{\text{it}}\,p)$ evaluaciones.
* **Criterio de convergencia:** $\|\boldsymbol{\theta}_k - \boldsymbol{\theta}_{k-1}\|_2 < \text{tol}_x\,\omega_{\text{ref}}$ y $|J_k - J_{k-1}| < \text{tol}_J$, con verificación de recuperación porcentual de error frente a `raw` y `szne` (`compare_optimizer_mitigation_modes`).

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Optimización variacional de parámetros de metamateriales cuánticos y calibración de presupuestos de disparos ($N_{\text{shots}} \in \{2048, 10\,000\}$ *valores ilustrativos de simulación* en `docs/zne_shots_and_mount_margin_comparison.png` y `docs/v14_biyig_tradeoff_and_icznee_comparison.png`).
* **Métricas de validación:** Error absoluto respecto al régimen ideal $|\hat{E}_{\text{IC-ZNE}} - E_{\text{ideal}}|$, porcentaje de recuperación ZNE (`compare_zne_shot_budgets`) y varianza de muestreo $\propto 1/\sqrt{N_{\text{shots}}}$. Todos los parámetros de hardware real ($n_q, d_c, N_{\text{shots}}, T_2, \gamma_k$) se mantienen como `[NO_CONFIRMADO]`.

---

#### Propuesta C.2: Computación por Reservorio Químico-Enzimático (*In Chemico*) Acoplada a Lectura Óptica-Logarítmica y Grafos de Reacción

* **Procedencia:** **Extensión derivada** del marco `proyecto-cuantico-multiescala`, apoyada en literatura abierta verificada (Baltussen et al., 2024, *Nature* 631:549–555, DOI `10.1038/s41586-024-07567-x`, PMCID PMC11254755; Ghosh, Baltussen et al., 2026, *Nature Chemistry* 18:302–308, DOI `10.1038/s41557-025-01981-y`).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[HECHO]` / `[MODELO]` Aprovechar la dinámica no lineal y de memoria desvaneciente (*fading memory*) de redes de reacciones químicas autoorganizadas (tipo reacción de formosa en CSTR, Baltussen et al., 2024) o redes enzimáticas competitivas recursivas (Ghosh et al., 2026) como reservorio físico para clasificación no lineal y predicción de series temporales, acoplando una capa de lectura óptica/espectral logarítmica con entrenamiento lineal regularizado.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` Integrar el microreactor químico/enzimático con una metasuperficie dieléctrica refractométrica (Propuesta B.2) o sustrato nanoscópico SERS/fluorescente para muestrear simultáneamente $M$ observables ópticos proporcionales al vector de concentraciones $\mathbf{c}(t)$ sin necesidad de espectrometría de masas en línea de alto coste.

**(c) Modelo matemático**
`[MODELO]` Dinámica de grafo de reacción en reactor continuo de tanque agitado (CSTR) con entrada $\mathbf{u}(t)$, proyección logarítmica de lectura $\mathbf{x}_{\text{log}}(t)$ y regresión *ridge* de pesos $\mathbf{W}_{\text{out}}$:

$$\frac{d\mathbf{c}}{dt} = \mathbf{S}_{\text{est}}\,\mathbf{r}(\mathbf{c}, T_{\text{loc}}) + \frac{1}{\tau_{\text{res}}}\left(\mathbf{c}_{\text{in}}(\mathbf{u}(t)) - \mathbf{c}(t)\right)$$

$$\mathbf{x}_{\text{log}}(t) = \log_{10}\!\left(\mathbf{1} + \frac{\mathbf{M}_{\text{opt}}\,\mathbf{c}(t)}{c_0 + \epsilon_{\text{ruido}}}\right), \qquad \mathbf{W}_{\text{out}}^* = \arg\min_{\mathbf{W}} \left\|\mathbf{W}\,\mathbf{X}_{\text{log}} - \mathbf{Y}_{\text{obj}}\right\|_F^2 + \lambda_{\text{ridge}}\left\|\mathbf{W}\right\|_F^2$$

* $\mathbf{c}(t), \mathbf{c}_{\text{in}}$: vectores de concentración en el reactor y de alimentación [$\text{mol}\cdot\text{m}^{-3}$].
* $\mathbf{S}_{\text{est}}$: matriz de incidencia estequiométrica del grafo químico [adimensional, `1`]; $\mathbf{r}(\mathbf{c}, T_{\text{loc}})$: vector de velocidades de reacción [$\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$].
* $\tau_{\text{res}} = V_{\text{CSTR}} / Q_{\text{flujo}}$: tiempo de residencia hidráulico [$\text{s}$], `[NO_CONFIRMADO: \tau_{\text{res}}]`.
* $\mathbf{M}_{\text{opt}}$: matriz de observación óptica de la metasuperficie [adimensional, `1`]; $\mathbf{x}_{\text{log}}(t)$: estado de reservorio en escala logarítmica [adimensional, `1`].
* $\mathbf{W}_{\text{out}}^*$: matriz de pesos de lectura entrenada [unidades de $\mathbf{Y}_{\text{obj}}$]; $\lambda_{\text{ridge}} > 0$: regularización $L_2$ [adimensional].

**(d) Algoritmo asociado**

* **Estructura (Entrenamiento de Reservorio Químico con Validación de Propiedad de Estado Eco):**
  1. Inyectar secuencias temporales de entrada $\mathbf{u}(t_k)$ ($k = 1, \dots, N_t$) tras un periodo de lavado (*washout*) $T_w \ge 5\,\tau_{\text{res}}$.
  2. Registrar $\mathbf{x}_{\text{log}}(t_k)$ en la matriz $\mathbf{X}_{\text{log}} \in \mathbb{R}^{M \times N_t}$ y calcular el espectro del Jacobiano local para verificar el máximo exponente de Lyapunov $\lambda_{\max} < 0$ (régimen de borde del caos estable).
  3. Resolver la ecuación normal $\mathbf{W}_{\text{out}}^* = \mathbf{Y}_{\text{obj}}\mathbf{X}_{\text{log}}^T(\mathbf{X}_{\text{log}}\mathbf{X}_{\text{log}}^T + \lambda_{\text{ridge}}\mathbf{I})^{-1}$ mediante descomposición SVD.
* **Complejidad:** Solución SVD / Cholesky en entrenamiento: temporal $\mathcal{O}(M^2 N_t + M^3)$ y espacial $\mathcal{O}(M N_t)$; inferencia en tiempo real: $\mathcal{O}(M\,d_{\text{out}})$ por paso.
* **Criterio de convergencia:** Error cuadrático medio normalizado $\text{NRMSE} < \text{tol}_{\text{NRMSE}}$ en validación cruzada temporal y $\lambda_{\max} < 0$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Clasificación *in chemico* de mezclas moleculares, biosensado inteligente autónomo y predicción de dinámicas no lineales de bajo consumo energético.
* **Métricas de validación:** $\text{NRMSE}$ en predicción temporal, capacidad de memoria (*memory capacity*, MC) y precisión de clasificación (referente experimental verificado en red enzimática: sensado térmico $25\text{–}55\ ^\circ\text{C}$ con precisión de $1{,}3\ ^\circ\text{C}$ `[HECHO]`, Ghosh et al., 2026; métricas del acoplamiento óptico propio: `[NO_CONFIRMADO: \text{NRMSE}_{\text{chem}}, \text{MC}_{\text{chem}}]`).

---

#### Propuesta C.3: Sonda Espectral en Variable Compleja para Análogos Ópticos de Métrica de Gordon (Lense–Thirring) y Límites de Falsación Experimental

* **Procedencia:** **Fuente: repo** (`docs/documento_tecnico_base.md`, `src/chem_bio_meta/gordon_kerr_analog.py`, `src/chem_bio_meta/cavity_phase_sweep.py`, `src/chem_bio_meta/ecsu_ks_fourier_probe.py`, `data/fuentes_abiertas_verificadas.csv`), apoyada en literatura abierta verificada (Smolyaninov & Narimanov, 2010, arXiv:`1007.1130`; Novello & Bittencourt, 2012, arXiv:`1211.5053`; Liberati, Tricella & Visser, 2018, arXiv:`1803.03933`).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[HECHO]` / `[MODELO]` Caracterizar rigurosamente la propagación electromagnética en medios dieléctrico-magnéticos dispersivos modulados (Bi:YIG en cavidad Fabry-Pérot) mediante el formalismo matemático de la **métrica analógica de Gordon** en rotación lenta (aproximación de Lense–Thirring), separando de forma tajante: (i) los efectos ópticos analógicos medibles en laboratorio (`[HECHO]`/`[MODELO]`, que **no** constituyen gravedad real), y (ii) las hipótesis especulativas de torsión (ECSUKS, `ecsu_ks_fourier_probe.py`), mantenidas bajo guardia estricta como `[HIPÓTESIS]` / `[NO_CONFIRMADO]` para establecer cotas numéricas de falsación.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` / `[HIPÓTESIS]` La modulación temporal Floquet de la permeabilidad de Bi:YIG $\mu_{\text{eff}}(t) = \mu_0 + \Delta\mu\cos(\Omega t)$ altera el índice de refracción efectivo $n_{\text{eff}}(t) = \sqrt{\varepsilon_r\,\mu_{\text{eff}}(t)/\mu_0}$ y la velocidad de fase normalizada $c_* = 1/n_{\text{eff}}$. La cavidad Fabry-Pérot ($F > 1000$, $L_{\text{cav}} \in [10, 100]\ \mu\text{m}$) amplifica el desplazamiento de fase acumulado $\Delta\phi$ por un factor $2F/\pi$ hasta superar el umbral Lock-in $\Delta\phi_{\min} \ge 10^{-4}\ \text{rad}$.

**(c) Modelo matemático**
`[HECHO]` / `[MODELO]` Métrica covariante e inversa exacta de Gordon (Liberati, Tricella & Visser, 2018, Ecs. 10, 12 y 13; `gordon_kerr_analog.py`), desplazamiento de fase Fabry-Pérot (`cavity_phase_sweep.py`) y escala gravitacional linealizada estándar en medio (`ecsu_ks_fourier_probe.py`):

$$g_{\mu\nu} = \bar{g}_{\mu\nu} + \left(1 - c_*^2\right) V_\mu V_\nu, \qquad g^{\mu\nu} = \bar{g}^{\mu\nu} - \frac{\left(1 - c_*^2\right) V^\mu V^\nu}{1 + \left(1 - c_*^2\right) V_\alpha V^\alpha}$$

$$\Delta\phi_{\text{FP}} \approx \left(\frac{2 F}{\pi}\right)\left(\frac{2\pi L_{\text{cav}}}{\lambda_0}\right)\left(\frac{1}{2}\sqrt{\varepsilon_r}\,\frac{\Delta\mu}{\mu_0}\right) \ge \Delta\phi_{\min}$$

$$|h_{\text{GR}}| \sim \frac{16\pi G}{v^4 k^2}\,|T_{00}|, \qquad v = \frac{c}{\sqrt{\varepsilon_r\,\mu_r}}$$

* $g_{\mu\nu}, \bar{g}_{\mu\nu}$: tensor métrico efectivo de Gordon y métrica plana esférica $\operatorname{diag}(-1, 1, r^2, r^2\sin^2\theta)$ [adimensional en coordenadas normalizadas].
* $c_* = 1/n_{\text{eff}} \in (0, 1)$: velocidad de fase óptica normalizada [adimensional, `1`]; $V_\mu$: 1-forma de 4-velocidad de Lense–Thirring con $\|V\|^2 = -1 + \mathcal{O}(\tilde{a}^2)$ [adimensional].
* $F$: finura de la cavidad Fabry-Pérot [adimensional, $>1000$ `[HECHO]`]; $L_{\text{cav}}$: longitud de cavidad [$10^{-5}\text{–}10^{-4}\ \text{m}$ `[HECHO]`]; $\lambda_0$: longitud de onda láser de sonda [$5{,}32 \times 10^{-7}\ \text{m}$ `[HECHO]`].
* $\varepsilon_r$: permitividad relativa efectiva [adimensional], `[NO_CONFIRMADO: \varepsilon_r]`; $\Delta\mu/\mu_0$: razón de modulación Floquet [adimensional], `[NO_CONFIRMADO: \Delta\mu]`.
* $\Delta\phi_{\text{FP}}, \Delta\phi_{\min}$: desplazamiento de fase acumulado y umbral Lock-in [$\text{rad}$, $\ge 10^{-4}\ \text{rad}$ `[MODELO]`].
* $|h_{\text{GR}}|$: perturbación métrica gravitacional estándar en mesa [adimensional, $\lesssim 10^{-40}$, despreciable `[HECHO]`]; $G = 6{,}67430 \times 10^{-11}\ \text{m}^3\cdot\text{kg}^{-1}\cdot\text{s}^{-2}$ `[HECHO]`; $T_{00}$: densidad de energía de bombeo [$\text{J}\cdot\text{m}^{-3}$]; $k$: número de onda [$\text{m}^{-1}$]; $v$: velocidad de fase en el medio [$\text{m}\cdot\text{s}^{-1}$].

**(d) Algoritmo asociado**

* **Estructura (Verificación de Signatura Lorentziana y Cota de Detección — `biyig_cavity_gordon_coupling`):**
  1. Para cada razón de modulación $\Delta\mu/\mu_0$, calcular $n_{\text{eff},0}, n_{\text{eff,mod}}$, $c_*$ y construir $g_{\mu\nu}$ y $g^{\mu\nu}$ por Sherman–Morrison.
  2. Diagonalizar $g_{\mu\nu}$ ($4\times 4$) y verificar signatura Lorentziana estricta $(-, +, +, +)$ y residuo de normalización $|\|V\|^2 + 1| = \mathcal{O}(\tilde{a}^2)$.
  3. Evaluar $\Delta\phi_{\text{FP}}$ y la variación del término analógico de arrastre $\Delta g_{t\phi}$, manteniendo la sonda ECSUKS desactivada por defecto (`enable_hypothesis_probe=False`) salvo en modo auditoría de falsación.
* **Complejidad:** Diagonalización de tensor $4\times 4$ en $N_r \times N_\mu$ puntos: temporal $\mathcal{O}(N_r N_\mu)$ (constante por punto) y espacial $\mathcal{O}(N_r + N_\mu)$.
* **Criterio de convergencia:** Error de inversión $\|g_{\mu\alpha} g^{\alpha\nu} - \delta_\mu^\nu\|_\infty < 10^{-12}$ y signatura Lorentziana válida en todo el dominio.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Simulación óptica de laboratorio de fenómenos cinemáticos análogos (arrastre de fase, horizontes ópticos efectivos) y falsación rigurosa de modelos teóricos de acoplamiento materia-espacio-tiempo.
* **Métricas de validación:** Desplazamiento de fase medido en Lock-in $\Delta\phi_{\text{FP}} \ge 10^{-4}\ \text{rad}$ *(umbral del modelo)*, razón mínima detectable $(\Delta\mu/\mu_0)_{\min}$ (`minimum_detectable_modulation_ratio`, simbólico) y verificación de que $|h_{\text{GR}}| \ll 10^{-35}$ descarta cualquier confusión con gravedad real.

---

### Bloque D — Control Adaptativo, Gemelos Digitales y Optimización Inversa Multiescala

#### Propuesta D.1: Diseño Inverso por Método Adjunto de Metasuperficies y Cavidades Fabry-Pérot sobre Bi:YIG con Compromiso Espesor–Pérdidas–Finura

* **Procedencia:** **Fuente: repo** (`src/chem_bio_meta/cavity_phase_sweep.py` — `biyig_thickness_loss_tradeoff`, `docs/especificaciones_compra_proyecto2.md`, `src/bots/calibrate_biyig.py`) + **Extensión derivada** (extensión al diseño inverso topológico de metasuperficies por método adjunto, apoyada en Hughes et al., 2018, arXiv:`1811.01255` / DOI `10.1021/acsphotonics.8b01522`; Li et al., 2022, *Nature Communications* 13:2409, DOI `10.1038/s41467-022-29973-3`, CC BY 4.0).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` Determinar de forma inversa la geometría óptima (espesor de película $d_{\text{Bi:YIG}}$, reflectividad de espejos $R_m$ y distribución espacial de permitividad $\varepsilon(\mathbf{r})$ en metasuperficies) que maximice la sensibilidad de fase $\Delta\phi_{\text{FP}}$ o la figura de mérito refractométrica $\text{FOM}$ sujeta a pérdidas ópticas reales por absorción $\alpha_{\text{opt}}$ y restricciones de fabricación.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` En la cavidad Fabry-Pérot con muestra de Bi:YIG a $\lambda_0 = 532\ \text{nm}$, aumentar el espesor $d$ incrementa el camino óptico por pasada pero degrada la finura efectiva $F_{\text{eff}}(d)$ por absorción $1 - e^{-2\alpha_{\text{opt}} d}$ (`biyig_thickness_loss_tradeoff`). El diseño inverso identifica el espesor óptimo $d^*$ (ilustrativamente $d^* \approx 1{,}14\ \mu\text{m}$ para $\alpha_{\text{opt}} = 500\ \text{m}^{-1}$, `[NO_CONFIRMADO: \alpha_{\text{opt}}]`) y, en 2D/3D, optimiza miles de grados de libertad sub-longitud de onda en metasuperficies con solo dos simulaciones de campo por iteración mediante el método adjunto (Hughes et al., 2018; Li et al., 2022).

**(c) Modelo matemático**
`[MODELO]` Finura efectiva y compromiso espesor–fase (repo: `cavity_phase_sweep.py`) junto con el gradiente adjunto en el dominio de la frecuencia para diseño inverso de $\varepsilon(\mathbf{r})$:

$$R_{\text{eff}}(d) = R_m\left(1 - L_{\text{rt,fija}}\right)e^{-2\alpha_{\text{opt}} d}, \qquad F_{\text{eff}}(d) = \frac{\pi\sqrt{R_{\text{eff}}(d)}}{1 - R_{\text{eff}}(d)}$$

$$\Delta\phi(d) = \left(\frac{2\,F_{\text{eff}}(d)}{\pi}\right)\left(\frac{2\pi d}{\lambda_0}\right)\left(\frac{1}{2}\sqrt{\varepsilon_r}\,\frac{\Delta\mu}{\mu_0}\right)$$

$$\frac{\partial \mathcal{J}}{\partial \varepsilon(\mathbf{r})} = 2\operatorname{Re}\!\left[\omega^2 \mu_0\,\mathbf{E}_{\text{adj}}^T(\mathbf{r})\,\mathbf{E}_{\text{dir}}(\mathbf{r})\right] - \lambda_{\text{log}}\,\frac{2\,\varepsilon(\mathbf{r})/\varepsilon_{\text{ref}}^2}{1 + (\varepsilon(\mathbf{r})/\varepsilon_{\text{ref}})^2}$$

* $R_m, R_{\text{eff}}(d)$: reflectividad de espejo y reflectividad efectiva por vuelta [adimensional, `1`]; $L_{\text{rt,fija}}$: pérdidas fijas por vuelta [adimensional].
* $\alpha_{\text{opt}}$: coeficiente de absorción óptica de Bi:YIG a $532\ \text{nm}$ [$\text{m}^{-1}$], `[NO_CONFIRMADO: \alpha_{\text{opt}}]`; $d$: espesor de película [$\text{m}$].
* $F_{\text{eff}}(d)$: finura efectiva dependiente del espesor [adimensional, `1`], con restricción $F_{\text{eff}} \ge 1000$.
* $\mathcal{J}$: funcional objetivo de diseño inverso [adimensional o $\text{rad}$]; $\mathbf{E}_{\text{dir}}(\mathbf{r}), \mathbf{E}_{\text{adj}}(\mathbf{r})$: campos eléctricos complejos directo y adjunto [$\text{V}\cdot\text{m}^{-1}$].
* $\varepsilon_{\text{ref}}$: permitividad de normalización dimensional [adimensional, `1`].

**(d) Algoritmo asociado**

* **Estructura (Optimización Adjunta + Calibración Óptica Empírica):**
  1. Medir transmitancia óptica de la muestra Bi:YIG y extraer $\alpha_{\text{opt}}$ con `python3 -m src.bots.calibrate_biyig`.
  2. Para la cavidad 1D, maximizar $\Delta\phi(d)$ sujeto a $F_{\text{eff}}(d) \ge 1000$ sobre la malla de espesores (`biyig_thickness_loss_tradeoff`).
  3. Para metasuperficies 2D/3D, resolver la ecuación de Maxwell directa ($\mathbf{A}\mathbf{E}_{\text{dir}} = \mathbf{b}$) y adjunta ($\mathbf{A}^T\mathbf{E}_{\text{adj}} = -\partial\mathcal{J}/\partial\mathbf{E}_{\text{dir}}$), calcular $\nabla_\varepsilon \mathcal{J}$ y actualizar con L-BFGS-B + filtro de binarización fabricable.
* **Complejidad:** 1D analítico: $\mathcal{O}(N_d)$; 2D/3D adjunto: exactamente **2 simulaciones de campo por iteración** independientemente del número $N_{\text{dof}}$ de píxeles de diseño, $\mathcal{O}(K_{\text{it}}\,C_{\text{Maxwell}})$ temporal y $\mathcal{O}(N_{\text{dof}})$ espacial.
* **Criterio de convergencia:** $|\mathcal{J}_k - \mathcal{J}_{k-1}| / \max(1, |\mathcal{J}_k|) < 10^{-6}$, binarización $> 98\%$ y verificación $F_{\text{eff}} \ge 1000$.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Especificación de compra de espejos dieléctricos ($R_m \ge 99{,}85\%$ a $532\ \text{nm}$) y espesor óptimo de películas Bi:YIG (Proyecto 2); síntesis inversa de metasuperficies de biosensado y fotocatálisis.
* **Métricas de validación:** Finura efectiva medida en cavidad ($F_{\text{eff}} \ge 1000$ `[MODELO]`), transmitancia calibrada en `calibrate_biyig` (`[NO_CONFIRMADO: \alpha_{\text{opt}}]`) y desviación $< 5\%$ entre fase predicha y medida en banco óptico *(criterio ilustrativo)*.

---

#### Propuesta D.2: Gemelo Digital Multiescala y Control Adaptativo PID–Lock-in en el Plano Complejo para Estabilidad Sub-Picométrica

* **Procedencia:** **Fuente: repo** (`docs/ficha_especificaciones_laboratorio.md`, `docs/especificaciones_compra_proyecto2.md`, `docs/arquitectura_agentes.md`, `src/bots/check_datasheet.py`, `src/bots/repo_auditor.py`, `src/bots/run_all_benchmarks.py`) + **Extensión derivada** (formulación en variable compleja del lazo PID–Lock-in y estimación de estado por filtro de Kalman extendido).

**(a) Objetivo científico y mecanismo físico-químico-biológico**
`[MODELO]` Mantener la cavidad Fabry-Pérot bloqueada en el flanco de máxima sensibilidad ($\Delta L_{\text{FWHM}} = \lambda_0 / (2F) = 266\ \text{pm}$ para $F = 1000$) con deriva residual en banda Lock-in $\delta L_{\text{rms}} \le 100\ \text{fm rms}$ (y $\le 10\ \text{fm rms}$ para $F = 10\,000$), integrando en un **gemelo digital** las ecuaciones termo-mecánicas, el controlador PID piezoeléctrico, la detección síncrona a $\Omega$ y la auditoría automatizada de márgenes de componentes.

**(b) Rol de la nanotecnología y los metamateriales**
`[MODELO]` La respuesta óptica ultranarrow de la cavidad sobre Bi:YIG convierte desplazamientos sub-picométricos de los espejos en señal de error óptica. El espaciador de expansión ultra-baja (**ULE/Zerodur**, $\alpha_{\text{th}} \approx 3{,}0 \times 10^{-8}\ \text{K}^{-1}$ `[NO_CONFIRMADO: \alpha_{\text{th}}]`) y el actuador piezoeléctrico ($d_{\text{piezo}} \approx 10\ \text{nm/V}$ `[NO_CONFIRMADO: d_{\text{piezo}}]`) ejecutan el control físico mientras el gemelo digital predice derivas térmicas lentas ($<1\ \text{Hz}$) y verifica en tiempo real la integridad dimensional.

**(c) Modelo matemático**
`[MODELO]` Margen térmico y eléctrico de cavidad (repo: `ficha_especificaciones_laboratorio.md`), función de transferencia en lazo cerrado en el plano complejo $s \in \mathbb{C}$ y estimador de estado en tiempo discreto:

$$\Delta L_{\text{FWHM}} = \frac{\lambda_0}{2F}, \qquad \Delta T_{\max} = \frac{\delta L_{\max}}{\alpha_{\text{th}}\,L_{\text{sp}}}, \qquad V_{\text{noise,max}} = \frac{\delta L_{\max}}{d_{\text{piezo}}}$$

$$T_{\text{CL}}(s) = \frac{C_{\text{PID}}(s)\,G_{\text{piezo}}(s)}{1 + C_{\text{PID}}(s)\,G_{\text{piezo}}(s)\,H_{\text{opt}}(s)}, \qquad C_{\text{PID}}(s) = K_p + \frac{K_i}{s} + \frac{K_d\,s}{1 + \tau_f s}$$

$$\hat{\mathbf{x}}_{k|k} = \hat{\mathbf{x}}_{k|k-1} + \mathbf{K}_k\left(\mathbf{y}_k - \mathbf{h}(\hat{\mathbf{x}}_{k|k-1})\right), \qquad \operatorname{Re}\!\left(s_m(T_{\text{CL}})\right) < -\sigma_{\min} < 0$$

* $\Delta L_{\text{FWHM}}$: ancho a media altura mecánico de resonancia [$\text{m}$] ($266\ \text{pm}$ a $F=1000$, $26{,}6\ \text{pm}$ a $F=10\,000$ `[MODELO]`).
* $\delta L_{\max}$: deriva mecánica residual máxima admisible [$\text{m}$] ($\le 10^{-13}\ \text{m}$ a $F=1000$).
* $\alpha_{\text{th}}$: coeficiente de expansión térmica lineal del espaciador [$\text{K}^{-1}$], `[NO_CONFIRMADO: \alpha_{\text{th}}]`; $L_{\text{sp}}$: longitud efectiva del espaciador [$\text{m}$], `[NO_CONFIRMADO: L_{\text{sp}}]`.
* $\Delta T_{\max}$: fluctuación térmica rms máxima en banda [$\text{K}$]; $d_{\text{piezo}}$: ganancia piezoeléctrica [$\text{m}\cdot\text{V}^{-1}$], `[NO_CONFIRMADO: d_{\text{piezo}}]`; $V_{\text{noise,max}}$: ruido eléctrico máximo del driver [$\text{V}_{\text{rms}}$].
* $T_{\text{CL}}(s), C_{\text{PID}}(s), G_{\text{piezo}}(s), H_{\text{opt}}(s)$: funciones de transferencia en el plano complejo $s = \sigma + i\omega \in \mathbb{C}$ [adimensional o $\text{m}\cdot\text{V}^{-1}$, $\text{V}\cdot\text{m}^{-1}$].
* $K_p, K_i, K_d, \tau_f$: ganancias proporcional, integral [$\text{s}^{-1}$], derivativa [$\text{s}$] y constante de filtro [$\text{s}$].
* $\hat{\mathbf{x}}_{k|k}, \mathbf{y}_k, \mathbf{K}_k$: estado estimado (longitud de cavidad, deriva térmica, fase), medición Lock-in y matriz de ganancia de Kalman.

**(d) Algoritmo asociado**

* **Estructura (Gemelo Digital + Auditoría de Componentes + Control Adaptativo):**
  1. Validar hojas de datos de proveedores contra márgenes de diseño mediante `python3 -m src.bots.check_datasheet --strict`.
  2. Identificar polos y ceros de $G_{\text{piezo}}(s)$ en banco; sintonizar $(K_p, K_i, K_d)$ garantizando margen de fase $> 45^\circ$ y $\operatorname{Re}(s_m) < -\sigma_{\min}$.
  3. Ejecutar bucle de estimación EKF en tiempo discreto para desacoplar deriva térmica DC ($<1\ \text{Hz}$) de la modulación Floquet a $\Omega$, registrando métricas con `run_all_benchmarks.py` y `repo_auditor.py`.
* **Complejidad:** Paso de filtro de Kalman extendido con dimensión de estado $n_x \le 6$: temporal $\mathcal{O}(n_x^3)$ (microsegundos por muestra en CPU) y espacial $\mathcal{O}(n_x^2)$; verificación de estabilidad espectral: $\mathcal{O}(n_{\text{ord}}^3)$.
* **Criterio de convergencia:** Estabilidad asintótica $\max_m \operatorname{Re}(s_m) < -\sigma_{\min}$, $\delta L_{\text{rms}} \le 100\ \text{fm rms}$ ($F=1000$) y veredicto `PASS` en `check_datasheet` y `repo_auditor`.

**(e) Aplicaciones y métricas de validación**

* **Aplicaciones:** Estabilización activa de interferómetros Fabry-Pérot de alta finura, control de calidad de compras de laboratorio y gemelo digital auditable para experimentos multiescala.
* **Métricas de validación:** $\Delta T_{\max} \le 333{,}33\ \mu\text{K rms}$ para ULE/Zerodur ($L_{\text{sp}} = 10\ \text{mm}$, $F=1000$, valor del modelo en `especificaciones_compra_proyecto2.md`), ruido de driver $\le 10\ \mu\text{V}_{\text{rms}}$, paso piezoeléctrico $\le 13{,}3\ \text{pm}$ y código de salida `0` (`CUMPLE`) en `check_datasheet`. Valores reales de hardware comercial: `[NO_CONFIRMADO: proveedor, \alpha_{\text{th}}, d_{\text{piezo}}, \delta L_{\text{rms}}]`.

---

## 4. Compendio de Ecuaciones y Algoritmo Maestro

### 4.1 Compendio Ordenado de Ecuaciones Clave

| Dominio | Ecuación Consolidada | Procedencia y Evidencia |
| :--- | :--- | :--- |
| **Condensado ODLRO (Bi:YIG)** | $\Psi(\mathbf{r}, t) = \sqrt{\rho(\mathbf{r}, t)}\,e^{i\theta(\mathbf{r}, t)}$ | Repo (`documento_tecnico_base.md`) `[MODELO]` |
| **Susceptibilidad Compleja** | $\tilde{\chi}(\omega) = \dfrac{\chi_0\,\omega_0^2}{(\omega_0^2 - \omega^2) - i(2\alpha\omega^2)}$ | Repo (`coupled_models.py`) `[MODELO]` |
| **Disipación Electromagnética** | $q_{\text{em}} = \frac{1}{2}\omega\varepsilon_0\varepsilon''(\omega)E_{\text{loc}}^2$ | Repo (`coupled_models.py`) `[MODELO]` |
| **Métrica Analógica de Gordon** | $g_{\mu\nu} = \bar{g}_{\mu\nu} + (1 - c_*^2)V_\mu V_\nu,\quad c_* = n_{\text{eff}}^{-1}$ | Repo (`gordon_kerr_analog.py`) `[HECHO]`/`[MODELO]` |
| **Fase en Cavidad Fabry-Pérot** | $\Delta\phi_{\text{FP}} = \left(\dfrac{2F_{\text{eff}}}{\pi}\right)\left(\dfrac{2\pi L_{\text{cav}}}{\lambda_0}\right)\left(\frac{1}{2}\sqrt{\varepsilon_r}\dfrac{\Delta\mu}{\mu_0}\right)$ | Repo (`cavity_phase_sweep.py`) `[MODELO]` |
| **Reacción-Difusión con Arrastre** | $\partial_t c_i = \nabla\cdot(D_i\nabla c_i - \mu_{\text{dep},i} c_i\nabla|E_{\text{loc}}|^2) + \sum_r \nu_{ir}k_r\prod_j c_j^{\alpha_{jr}}$ | Repo (`coupled_models.py`) + Ext. A.3 `[MODELO]` |
| **Cinética Logarítmica de Eyring** | $\ln(k_{\text{mod}}/k_0) = -\Delta G_{\text{mag}}(\Omega,\Delta\mu)/(R\,T_{\text{loc}})$ | Repo (`coupled_models.py`) `[HIPÓTESIS]` |
| **Transducción Biosensor y SNR** | $S_{\text{log}} = \kappa\log_{10}\!\left(1 + \dfrac{c_a}{c_0+\epsilon_{\text{ruido}}}\right),\quad \text{SNR}_{\text{dB}} = 10\log_{10}\!\left(\dfrac{P_{\text{sig}}}{P_{\text{th}}+P_{\text{las}}+P_{\text{mec}}}\right)$ | Repo (`coupled_models.py`) `[MODELO]` |
| **Dinámica Cuántica Abierta** | $\dot{\hat{\rho}} = -\frac{i}{\hbar}[\hat{H}(\boldsymbol{\theta},t),\hat{\rho}] + \sum_k \gamma_k(\hat{L}_k\hat{\rho}\hat{L}_k^\dagger - \frac{1}{2}\{\hat{L}_k^\dagger\hat{L}_k,\hat{\rho}\})$ | Repo (parámetros SI) + Ext. `[HECHO]`/`[MODELO]` |
| **Funcional Híbrido Logarítmico** | $J(\boldsymbol{\theta}) = (\hat{E}_{\text{IC-ZNE}}(\boldsymbol{\theta}) - E_{\text{obj}})^2 + \lambda_{\text{log}}\sum_j \ln(1 + (\theta_j/\omega_{\text{ref}})^2)$ | Repo (`hybrid_optimizer.py`) `[MODELO]` |
| **Gradiente Adjunto Inverso** | $\partial \mathcal{J}/\partial \varepsilon(\mathbf{r}) = 2\operatorname{Re}[\omega^2\mu_0\,\mathbf{E}_{\text{adj}}^T\mathbf{E}_{\text{dir}}] - \partial\mathcal{R}_{\text{log}}/\partial\varepsilon$ | Extensión D.1 (Hughes et al. 2018) `[MODELO]` |
| **Estabilidad Térmica y Control** | $\Delta T_{\max} = \delta L_{\max}/(\alpha_{\text{th}}L_{\text{sp}}),\quad \operatorname{Re}(s_m(T_{\text{CL}})) < -\sigma_{\min}$ | Repo (ficha de laboratorio) + Ext. D.2 `[MODELO]` |

### 4.2 Algoritmo Maestro Integrador (`Maestro_Multiescala`)

*Procedencia: coherente con la especificación `Maestro_Multiescala` del proyecto y los módulos de `src/` (`ORQ-01`, `QMETA-02`, `CHEMBIO-03`, `ALGMATH-04`, `BOT-GITHUB-05`).*

```text
ALGORITMO Maestro_Multiescala(Parametros_Iniciales, Tolerancias, Modo_Ejecucion):
  Entrada:
    Parametros_Iniciales : tabla SI desde data/parametros_simbolicos.csv
    Tolerancias          : {tol_x, tol_J, tol_CFL, tol_mass, delta_T_max, q_bio_max}
    Modo_Ejecucion       : "SIMULATION_IDEAL" | "SIMULATION_NOISY_ZNE" | "SIMULATION_IC_ZNE"
                           (hardware real bloqueado: [NO_CONFIRMADO: backend_cuantico_objetivo])
  Salida:
    theta_opt, metricas_SI, residuos_conservacion, lista_NO_CONFIRMADO, veredicto_auditoria

  1. [ORQ-01 / BOT-GITHUB-05] Validar esquema SI, rangos fisicos y ausencia de nulos:
       - Cargar Parametros_Iniciales; registrar todo valor faltante en lista_NO_CONFIRMADO.
       - Ejecutar repo_auditor.py (UNIDADES_SI, EVIDENCIA, ECUACIONES, LIMPIEZA_REPO).
       - Si veredicto == BLOCK -> abortar con informe de hallazgos.

  2. Inicializar vector de diseno/control theta_0 (geometria, bombeo Omega, angulos HEA)
     y escalas de normalizacion (omega_ref, c_0, lambda_log).

  3. PARA k = 1, 2, ..., K_max HACER:
     3.1 [QMETA-02] Resolver capa nano/metamaterial y cuantica:
           - Calcular chi(omega), eps(omega), E_loc, q_em y F_eff(d), Delta_phi_FP.
           - Si aplica analogo optico: construir g_{mu nu} de Gordon y verificar signatura (-,+,+,+).
           - Si aplica circuito variacional: evaluar E_est(theta_{k-1}) en Modo_Ejecucion
             (con Pauli twirling + IC-ZNE si Modo_Ejecucion == "SIMULATION_IC_ZNE").

     3.2 [CHEMBIO-03] Resolver acoplamiento quimico-biologico:
           - Verificar limite termico en agua: q_em_agua <= q_bio_max y f_bio < 1e5 Hz.
           - Integrar reaccion-difusion verificando CFL_d <= 1/(2d) y conservacion de masa.
           - Evaluar cinetica logaritmica ln(k_mod/k_0) y transduccion S_log(c_a), SNR_dB.

     3.3 [ALGMATH-04] Evaluar funcional objetivo, restricciones en C y gradiente:
           - Calcular J_k = J_fisica(theta_{k-1}) + R_log(theta_{k-1}).
           - Verificar estabilidad espectral Re(s_m) < -sigma_min (lazo PID-Lock-in / reservorio).
           - Obtener gradiente nabla_theta J_k (metodo adjunto para campos, diferencias centradas
             o parameter-shift para circuitos variacionales).

     3.4 Actualizar parametros mediante paso proyectado / L-BFGS-B:
           theta_k = Proyectar_Restricciones_SI(theta_{k-1} - eta_k * H_k^{-1} * nabla_theta J_k)

     3.5 Comprobar convergencia:
           SI ||theta_k - theta_{k-1}||_2 < tol_x * omega_ref Y |J_k - J_{k-1}| < tol_J:
             DETENER bucle (convergencia alcanzada).

  4. [BOT-GITHUB-05] Emitir informe reproducible:
       - Ejecutar bateria de pruebas (pytest -q) y benchmarks (run_all_benchmarks.py).
       - Devolver (theta_opt, metricas_SI, residuos_conservacion, lista_NO_CONFIRMADO, PASS/BLOCK).
```

### 4.3 Inventario Consolidado de Variables Simbólicas, Unidades SI y Estado `[NO_CONFIRMADO]`

*Fuente: repo (`data/parametros_simbolicos.csv` — 37 variables canónicas) + extensiones del catálogo A–D.*

| Variable / Símbolo | Unidad SI / Adim. | Estado de Evidencia | Valor de Referencia o Nota |
| :--- | :--- | :--- | :--- |
| $\alpha$ (Gilbert Bi:YIG) | `1` | `[HECHO]` | $\approx 10^{-5}$ (repo) |
| $F$, $L_{\text{cav}}$, $C_{\text{BLS}}$ | `1`, $\text{m}$, `1` | `[HECHO]` | $F > 1000$; $L_{\text{cav}} \in [10^{-5}, 10^{-4}]\ \text{m}$; $C_{\text{BLS}} > 10^{10}$ |
| $\lambda_0$, $\tau$, $n_0$, $g_{\text{BEC}}$ | $\text{m}$, $\text{s}$, $\text{m}^{-3}$, $\text{J}\cdot\text{m}^3$ | `[HECHO]` | $5{,}32\times 10^{-7}\ \text{m}$; $1{,}3\times 10^{-7}\ \text{s}$; $8\times 10^{24}\ \text{m}^{-3}$; $7\times 10^{-52}\ \text{J}\cdot\text{m}^3$ |
| $d_{\text{Bi:YIG}}$, $\mu_0 H_a$, $\mu_0 M_s$, $I_C$, $k_{\min}$ | $\text{m}$, $\text{T}$, $\text{T}$, $\text{A}$, $\text{m}^{-1}$ | `[HECHO]` | $2{,}0\times 10^{-8}\ \text{m}$; $0{,}167\ \text{T}$; $0{,}175\ \text{T}$; $1{,}3\times 10^{-3}\ \text{A}$; $7{,}6\times 10^{6}\ \text{m}^{-1}$ |
| $c_i$, $D_i$, $E_{\text{loc}}$, $\varepsilon(\omega)$, $S_{\text{log}}$, $\lambda_{\text{log}}$, $\Delta\phi_{\min}$ | SI / `1` | `[MODELO]` | Simbólicos ($\Delta\phi_{\min} \ge 10^{-4}\ \text{rad}$) |
| $\mu_0$, $\Delta\mu$, $\Omega$, $\omega_{\text{ref}}$, $\varepsilon_r$ | $\text{H}\cdot\text{m}^{-1}$, $\text{rad}\cdot\text{s}^{-1}$, `1` | `[NO_CONFIRMADO]` | Parámetros Floquet y dieléctricos efectivos del banco |
| $k_r$, $k_0$, $T_{\text{loc}}$, $\Delta G_{\text{mag}}$, $\alpha_{\text{opt}}$ | $\text{s}^{-1}$, $\text{K}$, $\text{J}\cdot\text{mol}^{-1}$, $\text{m}^{-1}$ | `[NO_CONFIRMADO]` | Cinética interfacial y absorción óptica real a $532\ \text{nm}$ |
| $c_a$, $c_0$, $\epsilon_{\text{ruido}}$, $\text{LOD}$, $f_{\text{bio}}$, $q_{\text{bio,max}}$ | $\text{mol}\cdot\text{m}^{-3}$, $\text{Hz}$, $\text{W}\cdot\text{m}^{-3}$ | `[NO_CONFIRMADO]` | Calibración experimental del biosensor y bio-interfaz |
| $T_2$, $\gamma_k$, $n_q$, $d_c$, $N_{\text{shots}}$, $\text{backend}_{\text{QPU}}$ | $\text{s}$, $\text{s}^{-1}$, `1` | `[NO_CONFIRMADO]` | Hardware cuántico real (actualmente solo simulación clásica) |
| $\alpha_{\text{th}}$, $L_{\text{sp}}$, $d_{\text{piezo}}$, $\delta L_{\text{rms}}$, $\eta_{\text{BLS}}$, $\kappa_{\text{mw}}$ | $\text{K}^{-1}$, $\text{m}$, $\text{m}\cdot\text{V}^{-1}$, `1` | `[NO_CONFIRMADO]` | Hojas de datos comerciales de cavidad y acoplamiento RF/BLS |
| $\eta_{\text{hc}}$, $E_{\text{sat}}$, $E_a$, $\mu_{\text{dep}, i}$, $K_D$, $\beta_{\text{mec}}$, $\tau_{\text{res}}$ | SI / `1` | `[NO_CONFIRMADO]` | Parámetros de las extensiones derivadas (Bloques A, B, C) |

---

## 5. Hoja de Ruta, Riesgos Técnicos y Validación

### 5.1 Plan de Validación Progresiva en Tres Fases (y Articulación con el *Roadmap* a 5 Años)

*Procedencia: base de presupuesto trienal (340.000 USD) y roadmap de 5 años del repo (`docs/documento_tecnico_base.md`) + desglose progresivo in silico $\to$ banco óptico/in vitro $\to$ prototipo integrado.*

1. **Fase 1 — Validación *In Silico* y Auditoría Computacional (Meses 1–6; ejecutable en CPU sin GPU, $\le 15{,}6\ \text{GB}$ RAM):**
   * `[HECHO]` / `[MODELO]` Verificación numérica de todos los modelos acoplados (`pytest -q`, `repo_auditor.py`, `run_all_benchmarks.py`), barridos paramétricos de cavidad Fabry-Pérot (`cavity_phase_sweep.py`), simulación variacional con IC-ZNE hasta $n_q \le 18$ cúbits en CPU, y optimización inversa 1D/2D de metasuperficies y espesor Bi:YIG.
   * **Puerta de salida Fase 1:** $100\%$ de pruebas unitarias en verde, veredicto `PASS` en auditoría pre-commit, y validación de presupuestos de proveedores con `check_datasheet --strict`.

2. **Fase 2 — Banco Óptico-Nano (Bi:YIG/Fabry-Pérot/BLS) e *In Vitro* de Biosensado Pasivo (Año 1–Año 2; Proyectos 1 y 2 del repo):**
   * `[MODELO]` / `[HIPÓTESIS]` **Año 1 (Proyecto 1):** Montaje del sensor magnónico con espectroscopía BLS (contraste $>10^{10}$, $\lambda_0 = 532\ \text{nm}$, aislamiento vibratorio activo) para confirmar $\eta_{\text{BLS}}$, $\kappa_{\text{mw}}$, $I_C$ y transducción pasiva $S_{\text{log}}$ en muestras acuosas controladas (verificando $\Delta T_{\text{agua}} < 0{,}5\ \text{K}$).
   * **Año 2 (Proyecto 2):** Calibración de absorción real $\alpha_{\text{opt}}$ en Bi:YIG (`calibrate_biyig`), ensamblaje de cavidad Fabry-Pérot con espaciador ULE/Zerodur y espejos $R \ge 99{,}85\%$, bloqueo PID–Lock-in ($\delta L_{\text{rms}} \le 100\ \text{fm rms}$) y validación del análogo óptico de métrica de Gordon (`gordon_kerr_analog.py`).

3. **Fase 3 — Prototipo Integrado, Gemelo Digital y Exploración Avanzada (Años 3–5; Proyecto 3 del repo y convergencia A–D):**
   * `[HIPÓTESIS]` Integración del gemelo digital en lazo cerrado (Propuesta D.2) con módulos experimentales de catálisis controlada (Bloque A), biosensado optofluídico sin espectrómetro (Propuesta B.2), reservorio químico-óptico (Propuesta C.2) y evaluación experimental de cotas de falsación para acoplamientos gravitomagnéticos analógicos (Proyecto 3).
   * `[HECHO]` *(Fuente: repo, `docs/documento_tecnico_base.md`)* Presupuesto trienal de referencia para la infraestructura física Bi:YIG/BLS/RF: **340.000 USD** ($45.000 Bi:YIG/GGG, $115.000 óptica/BLS, $70.000 RF/Floquet, $90.000 personal, $20.000 criogenia ligera/contingencias). Las ampliaciones de fotocatálisis, optofluídica y reservorio químico requerirán partidas modulares adicionales `[NO_CONFIRMADO: presupuesto_extensiones_ABCD]`.

### 5.2 Matriz de Riesgos Técnicos, Cuellos de Botella y Mitigaciones

| Riesgo / Cuello de Botella | Tipo | Severidad | Mitigación Técnica y Criterio de Control |
| :--- | :--- | :--- | :--- |
| Absorción óptica $\alpha_{\text{opt}}$ en Bi:YIG a $532\ \text{nm}$ mayor a la esperada, colapsando $F_{\text{eff}} < 1000$ | Experimental | Alta | Medir transmitancia antes de fabricar la cavidad con `calibrate_biyig`; optimizar espesor $d^*$ o desplazar $\lambda_0$ al infrarrojo cercano ($1064\text{–}1550\ \text{nm}$, donde Bi:YIG presenta menor absorción `[MODELO]`). |
| Deriva térmica/mecánica de la cavidad Fabry-Pérot superando $\Delta L_{\text{FWHM}} = 266\ \text{pm}$ | Experimental | Alta | Uso obligatorio de espaciador ULE/Zerodur, lazo PID piezoeléctrico sub-nanométrico ($<13{,}3\ \text{pm}$) y detección Lock-in a $\Omega$; verificación previa con `check_datasheet`. |
| Calentamiento dieléctrico en medios biológicos acuosos bajo RF/GHz | Físico-Biológico | Crítica | Restricción dura del marco: prohibir bombeo GHz directo sobre células; limitar interfaces vivas a biosensado pasivo (B.1, B.2) o banda $f_{\text{bio}} < 10^5\ \text{Hz}$ (B.3). |
| Explosión exponencial $\mathcal{O}(2^{n_q})$ en simulación cuántica sobre CPU sin GPU ($\le 15{,}6\ \text{GB}$ RAM) | Computacional | Media | Restringir simulación de vector de estado a $n_q \le 18$, usar redes tensoriales (MPS) para baja entrelazamiento y separar estrictamente simulación clásica de hardware QPU `[NO_CONFIRMADO]`. |
| Confusión entre análogos ópticos (métrica de Gordon) y gravedad real o hipótesis no verificadas (ECSUKS) | Epistemológico / Rigor | Alta | Guardia de código `enable_hypothesis_probe=False`, etiquetado obligatorio `[HECHO]`/`[MODELO]`/`[HIPÓTESIS]`/`[NO_CONFIRMADO]` y auditoría automática en `repo_auditor.py`. |

### 5.3 Criterios de Reproducibilidad y Auditoría Continua

`[HECHO]` / `[MODELO]` Toda entrega de código, datos o documentación del proyecto debe superar cuatro controles automatizados antes de integrarse en la rama principal:

1. **Coherencia dimensional y pruebas unitarias:** `PYTHONPATH=. pytest -q` (44 pruebas cubriendo SI, ZNE/IC-ZNE, BLS, Fabry-Pérot, métrica de Gordon, hojas de datos y calibración).
2. **Auditoría pre-commit de higiene y evidencias:** `python3 src/bots/repo_auditor.py` verificando `UNIDADES_SI`, `EVIDENCIA`, `ECUACIONES` y `LIMPIEZA_REPO` con veredicto obligatorio `PASS`.
3. **Batería unificada de benchmarks:** `python3 -m src.bots.run_all_benchmarks` con semilla determinista (`SIM_SEED=42`).
4. **Cumplimiento legal y de ciencia abierta:** Código fuente bajo **MIT**, documentación y tablas bajo **CC BY 4.0**, cero texto completo copiado de artículos externos (`FORBIDDEN_FULLTEXT_COLS` en `repo_auditor.py`) y atribución íntegra de todas las fuentes con DOI/arXiv y licencia verificada.

---

### 5.4 Bibliografía Verificada (Fuentes Abiertas y Revisadas por Pares)

#### A. Fuentes verificadas cargadas en el repositorio (`data/fuentes_abiertas_verificadas.csv`)

1. Borisenko, I. V., Divinskiy, B., Demidov, V. E., Li, G., Nattermann, T., Pokrovsky, V. L., & Demokritov, S. O. (2020). *Direct evidence of spatial stability of Bose-Einstein condensate of magnons*. **Nature Communications**, 11, 1691. DOI: `10.1038/s41467-020-15468-6`. Licencia: **CC BY 4.0**.
2. Divinskiy, B., Merbouche, H., Demidov, V. E., Nikolaev, K. O., Soumah, L., Gouere, D., Lebrun, R., Cros, V., Ben Youssef, J., Bortolotti, P., Anane, A., & Demokritov, S. O. (2021). *Evidence for spin current driven Bose-Einstein condensation of magnons*. **Nature Communications**, 12, 6541. DOI: `10.1038/s41467-021-26790-y`. Licencia: **CC BY 4.0**.
3. Bozhko, D. A., Serga, A. A., Clausen, P., Vasyuchka, V. I., Heussner, F., Melkov, G. A., Pomyalov, A., L'vov, V. S., & Hillebrands, B. (2015). *Supercurrent in a room temperature Bose-Einstein magnon condensate*. arXiv:`1503.00482`. Licencia: arXiv non-exclusive distribution 1.0.
4. Smolyaninov, I. I., & Narimanov, E. E. (2010). *Metric Signature Transitions in Optical Metamaterials*. arXiv:`1007.1130`. Licencia: arXiv non-exclusive distribution 1.0.
5. Novello, M., & Bittencourt, E. (2012). *Gordon Metric Revisited*. arXiv:`1211.5053`. Licencia: arXiv non-exclusive distribution 1.0.
6. Liberati, S., Tricella, G., & Visser, M. (2018). *Towards a Gordon form of the Kerr spacetime*. arXiv:`1803.03933`. Licencia: arXiv perpetual non-exclusive license.
7. Koenig, K. F., Reinecke, F., Hahn, W., & Wellens, T. (2024). *Inverted-circuit zero-noise extrapolation for quantum gate error mitigation*. arXiv:`2403.01608`. Licencia: **CC BY 4.0**.
8. Mohammadipour, P., & Li, X. (2025). *Direct Analysis of Zero-Noise Extrapolation: Polynomial Methods, Error Bounds, and Simultaneous Physical-Algorithmic Error Mitigation*. arXiv:`2502.20673`. Licencia: arXiv perpetual non-exclusive license.

#### B. Referencias adicionales verificadas para las extensiones interdisciplinares (Bloques A–D)

9. Liu, S., Wu, Z., Zhu, Z., Feng, K., Zhou, Y., Hu, X., et al. (2025). *Quantifying the distinct role of plasmon enhancement mechanisms in prototypical antenna-reactor photocatalysts*. **Nature Communications**, 16, 2245. DOI: `10.1038/s41467-025-57569-0`. Licencia: **CC BY-NC-ND 4.0**.
10. Yin, T., Yuan, H., Wang, Q., Shen, Z., Yin, S., Wang, F., et al. (2026). *Concentrating and directing energy flow in plasmonic heterostructures for stable and efficient light-driven methane dry reforming*. **Nature Communications**, 17, 2672. DOI: `10.1038/s41467-026-69581-z`. (Open Access).
11. Jahani, Y., Arvelo, E. R., Yesilkoy, F., Koshelev, K., Cianciaruso, C., De Palma, M., et al. (2021). *Imaging-based spectrometer-less optofluidic biosensors based on dielectric metasurfaces for detecting extracellular vesicles*. **Nature Communications**, 12, 3246. DOI: `10.1038/s41467-021-23257-y`. Licencia: **CC BY 4.0**.
12. Kim, H., Yun, H., Jeong, S., Ryu, M., Jang, J., Jung, C., et al. (2026). *Direct imaging-based gradient metasurface sensor enabling spectrometer-free ultrasensitive biomolecule detection*. **Nature Communications**, 17, 7900. DOI: `10.1038/s41467-026-74749-8`. (Open Access).
13. Baltussen, M. G., de Jong, T. J., Duez, Q., Robinson, W. E., & Huck, W. T. S. (2024). *Chemical reservoir computation in a self-organizing reaction network*. **Nature**, 631, 549–555. DOI: `10.1038/s41586-024-07567-x` (PMCID: PMC11254755, Open Access).
14. Ghosh, S., Baltussen, M. G., et al. (2026). *A recursive enzymatic competition network capable of multitask molecular information processing*. **Nature Chemistry**, 18, 302–308. DOI: `10.1038/s41557-025-01981-y`.
15. Hughes, T. W., Minkov, M., Williamson, I. A. D., & Fan, S. (2018). *Adjoint method and inverse design for nonlinear nanophotonic devices*. arXiv:`1811.01255` / DOI: `10.1021/acsphotonics.8b01522`. Licencia: arXiv non-exclusive license.
16. Li, Z., Pestourie, R., Park, J.-S., Huang, Y.-W., Johnson, S. G., & Capasso, F. (2022). *Inverse design enables large-scale high-performance meta-optics reshaping virtual reality*. **Nature Communications**, 13, 2409. DOI: `10.1038/s41467-022-29973-3`. Licencia: **CC BY 4.0**.

---

*Crédito de autoría y licencia: Lázaro López Paz, innovador — El Prat de Llobregat, Barcelona, España (con asistencia de IA), ORCID `0000-0001-8601-1963`. Documento bajo licencia **CC BY 4.0** (`LICENSE-DOCS.md`); código fuente asociado bajo licencia **MIT** (`LICENSE`).*
