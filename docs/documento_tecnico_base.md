---
title: "Documento técnico base — Proyecto Cuántico-Multiescala"
subtitle: "Nanotecnología, metamateriales, química, biología y control algorítmico"
author:
  - "Lázaro López Paz"
  - "El Prat de Llobregat, Barcelona, España, con asistencia de IA"
date: "2026-12-29"
license: "CC BY 4.0"
lang: es
---

# 1. Portada y resumen ejecutivo

**Título:** Proyecto Cuántico-Multiescala: acoplamiento entre nanotecnología, metamateriales programables, química reactiva, biología y control algorítmico.

**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. ORCID: [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963). Sin afiliación institucional.

**Licencia:** CC BY 4.0.

**Versión del repositorio:** 0.9.1. **Fecha de esta redacción:** 2026-12-29 (hora de El Cairo, UTC+2).

**Papel de este archivo.** `docs/documento_tecnico_base.md` es la memoria técnica canónica del repositorio y cumple el papel de documento maestro. No existe en el repositorio un archivo titulado «Documento Maestro v5.0», ni una definición de «capas A/B/C». No se crea un archivo paralelo. Los bloques A, B, C y D de la sección 3 son ejes de propuestas, no capas físicas. Las secciones A, B y C de `docs/especificaciones_compra_proyecto2.md` (espejos, espaciador y piezoeléctrico) son otra clasificación y se conservan allí.

**Nivel de evidencia del documento:** E2 (predicción de modelo o algoritmo). Algunas comprobaciones numéricas ya presentes en el código pueden ser E3 solo para esos módulos. Ninguna propuesta de este documento es E4 o superior. La simulación no se presenta como experimento.

**Procedencia.**

- Del repositorio, y se conserva: núcleo Bi:YIG+Floquet, métrica de Gordon, cavidad Fabry-Pérot, cinética logarítmica de Eyring, susceptibilidad compleja, SNR logarítmica, límite térmico de biointerfaces, agentes ORQ-01 a BOT-GITHUB-05 y la tabla `data/parametros_simbolicos.csv`.
- De los prompts redactados por Lázaro López Paz, reunidos en `docs/prompts_maestros.md`: la estructura 1 a 5, los bloques A a D, las etiquetas de evidencia y el algoritmo maestro.
- Extensión de esta redacción: las propuestas numeradas, formuladas con física y matemática estándar (reacción-difusión, Drude-Lorentz, Kramers-Kronig, Lindblad, Hill, Arrhenius, Eyring, Michaelis-Menten, VQE, Kalman y control adjunto). No se copia texto literal de terceros. Las fuentes abiertas ya registradas están en `data/fuentes_abiertas_verificadas.csv` y se citan solo como referencia del núcleo experimental, sin reproducir su texto.

## Resumen ejecutivo

`[MODELO]` **Tesis de acoplamiento multiescala.** Un metamaterial o una nanoestructura fija un campo local. Ese campo modifica el transporte y la cinética química. La química, a su vez, cambia el estado de una interfaz biológica o de un registro cuántico simulado. Un bucle algorítmico estima el estado, evalúa un funcional y corrige los parámetros de diseño. La cadena se escribe

$$
\text{campo / metamaterial}
\;\longleftrightarrow\;
\text{transporte y cinética}
\;\longleftrightarrow\;
\text{dinámica bio o cuántica}
\;\longleftrightarrow\;
\text{estimación y control}.
$$

`[HECHO]` El núcleo experimental de referencia del repositorio es el granate de hierro e itrio dopado con bismuto (**Bi:YIG**) sobre **GGG**: amortiguamiento de Gilbert ultrabajo, propagación coherente de magnones y condensación de Bose-Einstein de magnones bajo bombeo. Esos hechos están anclados en parámetros marcados `[HECHO]` del CSV y en las fuentes abiertas verificadas del repositorio.

`[HIPÓTESIS]` La modulación Floquet de la permeabilidad efectiva y la métrica análoga de Gordon son el puente entre ese núcleo magnónico y el diseño de respuesta compleja. No están validadas aquí como experimento nuevo.

**Visión.** Disponer de un marco único, trazable y reproducible en simulación, que permita proponer, discretizar y auditar acoplamientos nano-químico-bio-algorítmicos sin inventar datos. El impacto esperado es metodológico: un documento, un CSV y un auditor que obligan a declarar unidades, evidencia e incertidumbre. La realización experimental queda en `PENDIENTE DE VERIFICACIÓN`.

# 2. Arquitectura conceptual e integración multiescala

## 2.1 Cadena de acoplamiento

`[MODELO]` El campo electromagnético en un medio lineal se describe por la permitividad y la permeabilidad complejas $\varepsilon(\omega)$ y $\mu(\omega)$. El campo local $E_{\text{loc}}$ deposita potencia y modifica la temperatura local $T_{\text{loc}}$. La temperatura y, si el mecanismo lo permite, una barrera efectiva cambian la constante cinética. La concentración $c_i$ evoluciona por reacción-difusión. En la interfaz biológica, la concentración se lee con una transducción logarítmica $S_{\text{log}}$, siempre que la frecuencia de excitación no caliente el medio acuoso. El algoritmo observa esas salidas, estima parámetros y propone un nuevo diseño.

`[HECHO]` Límite ya registrado en el repositorio: el bombeo directo en GHz induce calentamiento dieléctrico en medios acuosos celulares. Una interfaz biológica viable se restringe a biosensado magnético pasivo o a transducción magneto-mecánica de baja frecuencia, con [NO_CONFIRMADO: $f_{\text{bio}} < 10^{5}\,\mathrm{Hz}$].

## 2.2 Núcleo Bi:YIG+Floquet conservado

`[HECHO]` Bi:YIG sobre GGG presenta amortiguamiento de Gilbert ultrabajo ($\alpha \approx 10^{-5}$), propagación coherente de magnones y condensación de Bose-Einstein de magnones mediante bombeo paramétrico.

`[MODELO]` Parámetro de orden complejo del condensado:

$$
\Psi(\mathbf{r}, t) = \sqrt{\rho(\mathbf{r}, t)}\,e^{i\theta(\mathbf{r}, t)}
$$

- $\Psi$: parámetro de orden [$\mathrm{m}^{-3/2}$].
- $\rho$: densidad del condensado [$\mathrm{m}^{-3}$], [NO_CONFIRMADO: $\rho_0$].
- $\theta$: fase [$\mathrm{rad}$].

`[HIPÓTESIS]` Bombeo Floquet y métrica efectiva análoga a la de Gordon:

$$
\mu_{\text{eff}}(t) = \mu_0 + \Delta\mu\cos(\Omega t),
\qquad
ds^2 = c^2\,dt^2 - n_{\text{eff}}^2(t)\,dr^2
$$

- $\mu_0$: permeabilidad base [$\mathrm{H\cdot m^{-1}}$], [NO_CONFIRMADO: $\mu_0$].
- $\Delta\mu$: amplitud Floquet [$\mathrm{H\cdot m^{-1}}$], [NO_CONFIRMADO: $\Delta\mu$].
- $\Omega$: frecuencia angular de bombeo [$\mathrm{rad\cdot s^{-1}}$], [NO_CONFIRMADO: $\Omega$].
- $n_{\text{eff}}$: índice efectivo [adimensional].
- $c$: velocidad de la luz en el vacío [$\mathrm{m\cdot s^{-1}}$].

`[MODELO]` Cavidad Fabry-Pérot con $F > 1000$ y $L_{\text{cav}} \in [10^{-5},\,10^{-4}]\ \mathrm{m}$, y umbral de fase de detección síncrona $\Delta\phi \gtrsim 10^{-4}\ \mathrm{rad}$.

`[HIPÓTESIS]` Tres líneas del programa previo, conservadas como núcleo y no renombradas como capas: (1) sensor de magnones con espectroscopía BLS, (2) modulador de métrica Floquet y (3) generador gravitomagnético analógico. El presupuesto trienal de referencia ya escrito en este documento es 340.000 USD. No se reinterpreta aquí como coste verificado de las propuestas nuevas.

## 2.3 Escalas logarítmicas

`[HECHO]` El logaritmo convierte productos en sumas y compara órdenes de magnitud.

- Cinética. La forma de Eyring ya usada en el repositorio es

$$
\ln\!\left(\frac{k_{\text{mod}}}{k_0}\right) = -\frac{\Delta G_{\text{mag}}(\Omega, \Delta\mu)}{R T}
$$

  - $k_{\text{mod}}$, $k_0$: constantes de velocidad [$\mathrm{s}^{-1}$], `[NO_CONFIRMADO: k_0]`.
  - $\Delta G_{\text{mag}}$: variación de barrera [$\mathrm{J\cdot mol^{-1}}$], [NO_CONFIRMADO: $\Delta G_{\text{mag}}$].
  - $R$: constante de los gases [$\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$].
  - $T$: temperatura [$\mathrm{K}$], `[NO_CONFIRMADO: T]`.

- Orden espacial y temporal. Se usan $\log_{10}(L/L_{\text{ref}})$ y $\log_{10}(t/t_{\text{ref}})$, con referencias simbólicas.
- Entropía. $S = -k_{\mathrm{B}}\sum_i p_i\ln p_i$.
- Ganancia. $\mathrm{SNR}_{\mathrm{dB}} = 10\log_{10}(P_{\text{sig}}/(P_{\text{th}}+P_{\text{las}}+P_{\text{mec}}))$.
- Complejidad. El coste se expresa como $O(\cdot)$ y, si hace falta comparar tamaños, como $\log$ del número de grados de libertad.
- Biosensor. La transducción del código es

$$
S_{\text{log}} = \kappa\,\log_{10}\!\left(1 + \frac{c_a}{c_0 + \epsilon_{\text{ruido}}}\right)
$$

## 2.4 Matemáticas complejas

`[HECHO]` Una respuesta lineal causal cumple relaciones de Kramers-Kronig. La estabilidad lineal exige que los polos estén en el semiplano izquierdo, $\mathrm{Re}(s) < 0$.

`[MODELO]` Susceptibilidad compleja ya implementada:

$$
\tilde{\chi}(\omega) = \chi'(\omega) + i\chi''(\omega)
$$

Lorentz, para un oscilador:

$$
\varepsilon(\omega) = \varepsilon_\infty + \frac{f_j\,\omega_j^2}{\omega_j^2 - \omega^2 - i\gamma_j\omega}
$$

Kramers-Kronig:

$$
\varepsilon'(\omega) - 1 = \frac{2}{\pi}\,\mathrm{P}\!\int_0^{\infty}\frac{\omega'\,\varepsilon''(\omega')}{\omega'^2 - \omega^2}\,d\omega'
$$

Propagación armónica:

$$
\nabla^2 \mathbf{E} + k_0^2\, n^2(\omega)\,\mathbf{E} = 0,
\qquad
n^2(\omega) = \varepsilon_r(\omega)\,\mu_r(\omega)
$$

El estado cuántico simulado vive en un espacio de Hilbert de dimensión $2^{n_q}$, con `[NO_CONFIRMADO: n_q]`. Los tensores aparecen como la matriz estequiométrica $\mathbf{S}$ y como el laplaciano de un grafo metabólico. El backend real es `[NO_CONFIRMADO: backend_cuantico_objetivo]`: el trabajo es simulación híbrida.

# 3. Catálogo de propuestas

Todas las propuestas son `[MODELO]` o `[HIPÓTESIS]`. Los valores son simbólicos o `[NO_CONFIRMADO]`. Ninguna métrica de esta sección es un resultado experimental.

## Bloque A — Metamateriales químico-reactivos y nanoplataformas catalíticas

### A1. Reacción-difusión bajo campo local confinado

- **Objetivo y mecanismo.** `[MODELO]` Dirigir una cinética de primer orden mediante el campo confinado en una nanoestructura, a través del calentamiento local o de un cambio de barrera. Mecanismo: absorción dieléctrica y reacción-difusión.
- **Rol nano/metamaterial.** La metasuperficie concentra $E_{\text{loc}}$ y fija la escala espacial del gradiente.
- **Modelo.**

$$
\partial_t c_i = \nabla\cdot\!\left(D_i\nabla c_i\right) - k_r\,c_i
$$

$$
q_{\text{em}} = \frac{1}{2}\,\omega\,\varepsilon_0\,\varepsilon''(\omega)\,|E_{\text{loc}}|^2
$$

  - $c_i$: concentración [$\mathrm{mol\cdot m^{-3}}$].
  - $D_i$: difusividad [$\mathrm{m^2\cdot s^{-1}}$].
  - $k_r$: constante de primer orden [$\mathrm{s}^{-1}$], `[NO_CONFIRMADO: k_r]`.
  - $q_{\text{em}}$: densidad de potencia disipada [$\mathrm{W\cdot m^{-3}}$].
  - $E_{\text{loc}}$: campo local [$\mathrm{V\cdot m^{-1}}$].
  - $\varepsilon''$: parte imaginaria de la permitividad relativa [adimensional].

- **Algoritmo.** Paso explícito ya presente en `reaction_diffusion_step_1d`: laplaciano de tres puntos y Euler hacia delante, con Neumann nula. Estabilidad: $D_i\Delta t/\Delta x^2 \le 1/2$. Coste temporal $O(N_t N_x)$, espacial $O(N_x)$. Convergencia de malla: reducir $\Delta x$ hasta que el cambio relativo de $c_i$ quede por debajo de una tolerancia simbólica.
- **Aplicaciones y métricas.** Perfil $c_i(x,t)$ y residuo de conservación de masa. Valores simbólicos. Evidencia E2.

### A2. Cinética de Arrhenius y Eyring modulada

- **Objetivo y mecanismo.** `[HIPÓTESIS]` Relacionar $T_{\text{loc}}$ y una barrera efectiva con la velocidad de reacción, en escala logarítmica.
- **Rol nano/metamaterial.** El metamaterial no crea una constante nueva: cambia $T_{\text{loc}}$ o la barrera. La magnitud de ese cambio es [NO_CONFIRMADO: $\Delta G_{\text{mag}}$].
- **Modelo.**

$$
k(T_{\text{loc}}) = A\,\exp\!\left(-\frac{E_a}{R T_{\text{loc}}}\right)
$$

$$
k = \frac{k_{\mathrm{B}} T_{\text{loc}}}{h}\exp\!\left(-\frac{\Delta G^{\ddagger}}{R T_{\text{loc}}}\right)
$$

  - $A$: factor preexponencial, unidad según el orden.
  - $E_a$: energía de activación [$\mathrm{J\cdot mol^{-1}}$], simbólica.
  - $\Delta G^{\ddagger}$: energía libre de activación [$\mathrm{J\cdot mol^{-1}}$], simbólica.
  - $T_{\text{loc}}$: [NO_CONFIRMADO: $T_{\text{loc}}$].

- **Algoritmo.** Evaluar $\ln k$ en una malla de $T_{\text{loc}}$. Ajuste lineal de $\ln k$ frente a $1/T_{\text{loc}}$ solo si existieran medidas; mientras no existan, el ajuste queda como procedimiento. Coste $O(N_T)$. Convergencia: residuo del ajuste simbólico.
- **Aplicaciones y métricas.** Pendiente de Arrhenius y comparación con la forma de Eyring del núcleo. Sin cifras nuevas. Evidencia E1/E2.

### A3. Catálisis de superficie tipo Michaelis-Menten

- **Objetivo y mecanismo.** `[MODELO]` Describir la saturación de sitios activos en una nanoplataforma catalítica.
- **Rol nano/metamaterial.** La nanoestructura fija el área específica y la densidad de sitios, ambas simbólicas.
- **Modelo.**

$$
v = v_{\max}\frac{c_i}{K_M + c_i},
\qquad
\theta_{\text{sup}} = \frac{K_{\text{ads}} c_i}{1 + K_{\text{ads}} c_i}
$$

  - $v$: velocidad [$\mathrm{mol\cdot m^{-3}\cdot s^{-1}}$] en volumen, o por área si se normaliza.
  - $v_{\max}$: velocidad máxima, `[NO_CONFIRMADO: v_max]`.
  - $K_M$: constante de Michaelis [$\mathrm{mol\cdot m^{-3}}$], `[NO_CONFIRMADO: K_M]`.
  - $\theta_{\text{sup}}$: cobertura [adimensional].
  - $K_{\text{ads}}$: constante de adsorción [$\mathrm{m^3\cdot mol^{-1}}$], simbólica.

- **Algoritmo.** Integrar el balance de $c_i$ con el término $-v$. Si se usa Euler, respetar positividad. Coste $O(N_t)$. Convergencia: $|v_{k}-v_{k-1}|$ por debajo de tolerancia relativa.
- **Aplicaciones y métricas.** Curva $v(c_i)$ y cobertura. Parámetros simbólicos. Evidencia E2.

## Bloque B — Interfaz nano-bio-metamaterial

### B1. Biosensor logarítmico pasivo

- **Objetivo y mecanismo.** `[MODELO]` Leer un analito con la transducción logarítmica ya implementada, sin bombeo de GHz sobre medio acuoso.
- **Rol nano/metamaterial.** Bi:YIG actúa como transductor magnético pasivo. El contraste BLS de referencia del CSV es un `[HECHO]` del núcleo, no una calibración de este biosensor.
- **Modelo.**

$$
S_{\text{log}} = \kappa\,\log_{10}\!\left(1 + \frac{c_a}{c_0 + \epsilon_{\text{ruido}}}\right)
$$

$$
\theta_H = \frac{c_a^{n_H}}{K_d^{n_H} + c_a^{n_H}}
$$

  - $c_a$: analito [$\mathrm{mol\cdot m^{-3}}$], `[NO_CONFIRMADO: c_a]`.
  - $c_0$: referencia [$\mathrm{mol\cdot m^{-3}}$], `[NO_CONFIRMADO: c_0]`.
  - $\epsilon_{\text{ruido}}$: piso de ruido [$\mathrm{mol\cdot m^{-3}}$], [NO_CONFIRMADO: $\epsilon_{\text{ruido}}$].
  - $\kappa$: ganancia [adimensional].
  - $n_H$: coeficiente de Hill [adimensional], simbólico.
  - $K_d$: constante de disociación [$\mathrm{mol\cdot m^{-3}}$], simbólica.
  - LOD: [NO_CONFIRMADO: $\text{LOD}$].

- **Algoritmo.** Evaluar $S_{\text{log}}$ y, si hay curva de unión, $\theta_H$. Coste $O(N_c)$ en una malla de concentraciones. Convergencia: no aplica iteración; se exige denominador positivo.
- **Aplicaciones y métricas.** Pendiente logarítmica y LOD simbólico. Evidencia E2.

### B2. Liberación controlada por difusión

- **Objetivo y mecanismo.** `[MODELO]` Liberar una especie desde un reservorio nanoestructurado por difusión y una cinética de salida de primer orden.
- **Rol nano/metamaterial.** La geometría fija la longitud de difusión y la superficie de salida, ambas simbólicas.
- **Modelo.**

$$
\frac{M(t)}{M_\infty} = 1 - \exp(-k_{\text{lib}} t)
$$

$$
\partial_t c_i = D_i\nabla^2 c_i
$$

  - $M(t)/M_\infty$: fracción liberada [adimensional].
  - $k_{\text{lib}}$: constante de liberación [$\mathrm{s}^{-1}$], `[NO_CONFIRMADO: k_lib]`.

- **Algoritmo.** Resolver la difusión con el mismo esquema estable de A1 y acumular el flujo de frontera. Coste $O(N_t N_x)$. Convergencia: la fracción liberada tiende a 1 si el modelo cerrado lo permite; se detiene cuando el incremento relativo es menor que la tolerancia.
- **Aplicaciones y métricas.** Fracción liberada frente al tiempo. Sin dosis experimentales. Evidencia E2.

### B3. Guiado mecánico o acústico de baja frecuencia

- **Objetivo y mecanismo.** `[HIPÓTESIS]` Acoplar una interfaz biológica mediante estímulo mecánico o acústico de baja frecuencia, respetando el límite térmico ya registrado.
- **Rol nano/metamaterial.** Un elemento piezoeléctrico o una cavidad acústica fija la frecuencia y la amplitud, ambas `[NO_CONFIRMADO]`.
- **Modelo.**

$$
\rho_m \partial_t^2 u = \nabla\cdot\boldsymbol{\sigma} + \mathbf{f}_{\text{ext}},
\qquad
f_{\text{bio}} < f_{\text{lim}}
$$

  - $u$: desplazamiento [$\mathrm{m}$].
  - $\rho_m$: densidad de masa [$\mathrm{kg\cdot m^{-3}}$], simbólica.
  - $\boldsymbol{\sigma}$: tensor de tensiones [$\mathrm{Pa}$].
  - $f_{\text{lim}}$: [NO_CONFIRMADO: $f_{\text{bio}} < 10^{5}\,\mathrm{Hz}$].

- **Algoritmo.** Discretizar la ecuación de ondas elástica con diferencias centradas en tiempo. Estabilidad tipo CFL: $c_s\Delta t/\Delta x \le 1$. Coste $O(N_t N_x)$. Convergencia: energía discreta acotada y residuo de la ecuación.
- **Aplicaciones y métricas.** Amplitud de desplazamiento y comprobación de que la frecuencia queda bajo el límite marcado. Evidencia E1.

## Bloque C — Computación física, química y biológica

### C1. Redes de reacción como dinámica de concentraciones

- **Objetivo y mecanismo.** `[MODELO]` Usar una red de reacciones para evolucionar un vector de concentraciones y, si el atractor es estable, leer una salida.
- **Rol nano/metamaterial.** El medio nanoestructurado puede compartimentar volúmenes y fijar difusividades efectivas.
- **Modelo.**

$$
\dot{\mathbf{c}} = \mathbf{S}\,\mathbf{v}(\mathbf{c})
$$

  - $\mathbf{c}$: vector de concentraciones [$\mathrm{mol\cdot m^{-3}}$].
  - $\mathbf{S}$: matriz estequiométrica [adimensional].
  - $\mathbf{v}$: vector de velocidades [$\mathrm{mol\cdot m^{-3}\cdot s^{-1}}$].

- **Algoritmo.** Integrar con un método implícito si el sistema es rígido. Coste por paso: resolución lineal del orden del número de especies, $O(N_s^3)$ en el caso denso. Convergencia: residuo de $\mathbf{S}\mathbf{v}$ en el estado estacionario y conservación de los invariantes $\boldsymbol{\ell}^\top\mathbf{c}$.
- **Aplicaciones y métricas.** Residuo de conservación y distancia al atractor. Evidencia E2.

### C2. Optimización variacional simulada del Hamiltoniano Floquet

- **Objetivo y mecanismo.** `[MODELO]` Minimizar un coste variacional sobre el Hamiltoniano efectivo 2×2 ya implementado, en simulación clásica. No se afirma ventaja cuántica.
- **Rol nano/metamaterial.** El núcleo Bi:YIG+Floquet fija la forma de $\hat{H}(\boldsymbol{\theta}, t)$.
- **Modelo.**

$$
E(\boldsymbol{\theta}) = \langle \psi(\boldsymbol{\theta}) | \hat{H}(\boldsymbol{\theta}, t) | \psi(\boldsymbol{\theta}) \rangle
$$

$$
\dot{\rho} = -\frac{i}{\hbar}[\hat{H},\rho] + \sum_k \gamma_k\left(L_k\rho L_k^\dagger - \frac{1}{2}\{L_k^\dagger L_k,\rho\}\right)
$$

  - $\boldsymbol{\theta}$: parámetros variacionales [$\mathrm{rad\cdot s^{-1}}$ en el código actual].
  - $\gamma_k$: tasa de salto [$\mathrm{s}^{-1}$], [NO_CONFIRMADO: $\gamma_k$].
  - $T_2$: `[NO_CONFIRMADO: T_2]`.
  - $n_q$, $d_c$, $N_{\text{shots}}$: `[NO_CONFIRMADO]`.

- **Algoritmo.** Descenso por gradiente numérico de `optimize_hybrid_loop`, con regularización logarítmica $\lambda_{\text{log}}\sum\log(1+(\theta_j/\omega_{\text{ref}})^2)$. Coste $O(N_{\text{iter}}\,\dim\boldsymbol{\theta})$ evaluaciones del coste, más el coste del circuito simulado. Convergencia: $\|\boldsymbol{\theta}_k-\boldsymbol{\theta}_{k-1}\| < \mathrm{tol}_x$ y $|J_k-J_{k-1}| < \mathrm{tol}_J$. Backend: simulación clásica.
- **Aplicaciones y métricas.** Coste final y número de iteraciones de una ejecución de simulación. No se reportan aquí cifras nuevas. Evidencia E2/E3 solo si se reutiliza una ejecución ya verificada del código.

### C3. Grafos metabólicos y entropía

- **Objetivo y mecanismo.** `[MODELO]` Representar una red metabólica como grafo y usar su laplaciano y la entropía de un flujo normalizado como descriptores.
- **Rol nano/metamaterial.** Solo como soporte físico de compartimentos; el grafo es la abstracción.
- **Modelo.**

$$
\mathbf{L} = \mathbf{D}_{\text{g}} - \mathbf{A}_{\text{g}},
\qquad
S = -k_{\mathrm{B}}\sum_i p_i\ln p_i
$$

  - $\mathbf{A}_{\text{g}}$: matriz de adyacencia [adimensional].
  - $\mathbf{D}_{\text{g}}$: matriz de grados [adimensional].
  - $p_i$: probabilidad o fracción de flujo [adimensional].
  - $S$: entropía [$\mathrm{J\cdot K^{-1}}$] si se incluye $k_{\mathrm{B}}$; si se omite, queda en nats.

- **Algoritmo.** Construir $\mathbf{L}$ y calcular su espectro. Coste $O(N_v^3)$ para el espectro denso, o menor si el grafo es disperso y solo se piden pocos modos. Convergencia: tolerancia del solver espectral.
- **Aplicaciones y métricas.** Hueco espectral y entropía del flujo. Valores simbólicos. Evidencia E2.

## Bloque D — Control adaptativo, gemelos digitales y optimización inversa

### D1. Estimación de estado tipo Kalman

- **Objetivo y mecanismo.** `[MODELO]` Estimar el estado oculto de un gemelo digital linealizado a partir de observaciones ruidosas.
- **Rol nano/metamaterial.** Los parámetros del metamaterial entran en la matriz de transición o en la de observación.
- **Modelo.**

$$
\mathbf{x}_{k} = \mathbf{F}\mathbf{x}_{k-1} + \mathbf{w}_{k},
\qquad
\mathbf{y}_{k} = \mathbf{H}\mathbf{x}_{k} + \mathbf{v}_{k}
$$

$$
\mathbf{K}_{k} = \mathbf{P}_{k|k-1}\mathbf{H}^{\top}\left(\mathbf{H}\mathbf{P}_{k|k-1}\mathbf{H}^{\top} + \mathbf{R}_{\text{obs}}\right)^{-1}
$$

  - $\mathbf{x}$: estado, unidades según la variable estimada.
  - $\mathbf{y}$: observación.
  - $\mathbf{K}_k$: ganancia de Kalman.
  - $\mathbf{P}$: covarianza del estado.
  - $\mathbf{R}_{\text{obs}}$: covarianza de observación.

- **Algoritmo.** Predicción y corrección. Coste $O(n_x^3)$ por paso si la inversión es densa. Convergencia: la covarianza se estabiliza si el par es detectable y estabilizable; si no, se declara no convergente.
- **Aplicaciones y métricas.** Innovación y traza de $\mathbf{P}$. Sin datos de sensor nuevos. Evidencia E2.

### D2. Control óptimo adjunto

- **Objetivo y mecanismo.** `[MODELO]` Ajustar $\boldsymbol{\theta}$ minimizando un funcional con restricción dinámica, usando el estado adjunto.
- **Rol nano/metamaterial.** $\boldsymbol{\theta}$ incluye parámetros de diseño del metamaterial y de la ruta bioquímica, todos simbólicos.
- **Modelo.**

$$
J(\boldsymbol{\theta}) = \frac{1}{2}\int_0^{T_f}\|\mathbf{y} - \mathbf{y}^{\star}\|^2\,dt + \lambda_{\text{log}}\sum_j \log\!\left(1 + \left(\frac{\theta_j}{\omega_{\text{ref}}}\right)^2\right)
$$

  - $J$: funcional [adimensional si las salidas se normalizan].
  - $\mathbf{y}^{\star}$: objetivo.
  - $\lambda_{\text{log}}$: peso de regularización [adimensional].
  - $\omega_{\text{ref}}$: [NO_CONFIRMADO: $\omega_{\text{ref}}$].
  - $T_f$: horizonte [$\mathrm{s}$], simbólico.

- **Algoritmo.** Resolver el estado hacia delante, el adjunto hacia atrás y actualizar $\boldsymbol{\theta}$ con el gradiente. Coste $O(N_{\text{iter}} N_t N_x)$. Convergencia: las dos tolerancias del algoritmo maestro.
- **Aplicaciones y métricas.** Valor de $J$ y norma del gradiente. Evidencia E2.

### D3. Diseño inverso y gemelo digital del núcleo Floquet

- **Objetivo y mecanismo.** `[HIPÓTESIS]` Invertir la respuesta compleja y la métrica de Gordon para proponer $\Delta\mu$ y $\Omega$, sin tratarlos como medidos.
- **Rol nano/metamaterial.** El gemelo digital es el modelo de Bi:YIG, cavidad y modulación ya presente en el código.
- **Modelo.**

$$
n_{\text{eff}}^2(t) = \varepsilon_r\,\frac{\mu_0 + \Delta\mu\cos(\Omega t)}{\mu_0}
$$

$$
\boldsymbol{\theta}^{\star} = \arg\min_{\boldsymbol{\theta}} J(\boldsymbol{\theta})
\quad\text{sujeto a}\quad
\mathrm{Re}(s) < 0
\ \text{y residuos de conservación.}
$$

  - $\varepsilon_r$: [NO_CONFIRMADO: $\varepsilon_r$].
  - $\Delta\mu$, $\Omega$, $\mu_0$: `[NO_CONFIRMADO]`.

- **Algoritmo.** Maestro_Multiescala, sección 4. Coste dominado por la simulación directa en cada evaluación de $J$. Convergencia: tolerancias $\mathrm{tol}_x$ y $\mathrm{tol}_J$, ambas simbólicas.
- **Aplicaciones y métricas.** Residuo de la respuesta objetivo y lista de parámetros no confirmados. Evidencia E2.

# 4. Formulación matemática y algorítmica consolidada

## 4.1 Compendio

1. Reacción-difusión: $\partial_t c_i = \nabla\cdot(D_i\nabla c_i) + R_i$.
2. Disipación: $q_{\text{em}} = \frac12\omega\varepsilon_0\varepsilon''(\omega)|E_{\text{loc}}|^2$.
3. Arrhenius: $k = A\exp(-E_a/(R T_{\text{loc}}))$.
4. Eyring logarítmico: $\ln(k_{\text{mod}}/k_0) = -\Delta G_{\text{mag}}/(R T)$.
5. Michaelis-Menten: $v = v_{\max} c_i/(K_M + c_i)$.
6. Biosensor: $S_{\text{log}} = \kappa\log_{10}(1 + c_a/(c_0+\epsilon_{\text{ruido}}))$.
7. Hill: $\theta_H = c_a^{n_H}/(K_d^{n_H}+c_a^{n_H})$.
8. Red de reacción: $\dot{\mathbf{c}} = \mathbf{S}\mathbf{v}(\mathbf{c})$.
9. Lorentz y Kramers-Kronig: sección 2.4.
10. Gordon-Floquet: $\mu_{\text{eff}}(t) = \mu_0 + \Delta\mu\cos(\Omega t)$.
11. Lindblad: sección C2.
12. VQE: $E(\boldsymbol{\theta}) = \langle\psi(\boldsymbol{\theta})|\hat{H}|\psi(\boldsymbol{\theta})\rangle$.
13. Kalman: sección D1.
14. Funcional: sección D2.
15. SNR: $\mathrm{SNR}_{\mathrm{dB}} = 10\log_{10}(P_{\text{sig}}/(P_{\text{th}}+P_{\text{las}}+P_{\text{mec}}))$, con `[NO_CONFIRMADO: P_th]` y `[NO_CONFIRMADO: P_mec]` donde el repositorio ya los dejó sin medir.

## 4.2 Algoritmo maestro

```text
ALGORITMO Maestro_Multiescala(Parametros_Iniciales, Tolerancias):
  1. Validar unidades SI y rangos físicos de Parametros_Iniciales.
     Marcar faltantes como [NO_CONFIRMADO].
  2. Resolver el acoplamiento directo:
     campos/metamaterial <-> transporte químico <-> dinámica bio/cuántica.
  3. Transformar observables a escala logarítmica y dominio complejo donde aplique.
  4. Evaluar J(theta) y las restricciones de estabilidad y conservación.
  5. Actualizar theta hasta que
     ||theta_k - theta_{k-1}|| < tol_x y |J_k - J_{k-1}| < tol_J.
  6. Emitir métricas, residuos de conservación y la lista [NO_CONFIRMADO].
```

`[MODELO]` Coste: el de la simulación directa multiplicado por el número de evaluaciones. Convergencia: las dos tolerancias, que son simbólicas. Si un parámetro falta, el algoritmo no lo rellena.

# 5. Hoja de ruta, riesgos técnicos y validación

## 5.1 Fases

| Fase | Contenido | Evidencia máxima esperable |
| :--- | :--- | :--- |
| 1. In silico | Discretizar A1–D3, auditar unidades y dejar la lista `[NO_CONFIRMADO]` | E2, o E3 si la simulación se reproduce con semilla y entorno declarados |
| 2. Banco óptico-nano o in vitro | Medir solo lo que el banco permita: fase de cavidad, BLS, temperatura local | E4 únicamente con medida documentada |
| 3. Prototipo integrado | Acoplar sensor, control y registro | E4/E5 solo tras réplica; hoy `PENDIENTE DE VERIFICACIÓN` |

## 5.2 Riesgos

- Calentamiento dieléctrico en medio acuoso si se excita en GHz.
- Parámetros Floquet $\mu_0$, $\Delta\mu$ y $\Omega$ no confirmados.
- Backend cuántico real no confirmado.
- Confundir una simulación con una medida.
- El PR #1 de licencias está abierto y no forma parte de este trabajo. La licencia dual vigente en `main` se conserva: MIT para código y CC BY 4.0 para documentación y datos.

## 5.3 Reproducibilidad

- Declarar unidades SI, semilla y versión del código.
- No sustituir un `[NO_CONFIRMADO]` por una cifra.
- Reutilizar resultados ya verificados en lugar de repetir la misma prueba sin necesidad.
- Separar simulación y experimento en el informe.

## 5.4 Validación progresiva

1. In silico: el auditor debe dar PASS y las pruebas deben quedar en verde.
2. Banco óptico-nano o in vitro: calibrar LOD, $T_{\text{loc}}$ y estabilidad de cavidad. Hoy no hay medida nueva.
3. Prototipo integrado: solo después de la fase 2. No se declara fabricado.

**Cierre.** Este documento reúne el núcleo Bi:YIG+Floquet y doce propuestas, tres por bloque. Todo parámetro no medido permanece simbólico o `[NO_CONFIRMADO]`.
