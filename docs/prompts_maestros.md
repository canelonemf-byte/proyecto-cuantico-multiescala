---
title: "Biblioteca canónica de prompts — Proyecto Cuántico-Multiescala"
author: "Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA"
license: "CC BY 4.0"
lang: es
---

# Biblioteca canónica de prompts

**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. ORCID: [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963).

**Licencia de este documento:** CC BY 4.0.

**Nota de procedencia:** prompts redactados por Lázaro López Paz. Esta biblioteca los reúne, deduplica y alinea con la notación de `data/parametros_simbolicos.csv`. No sustituye al documento técnico: la memoria científica está en `docs/documento_tecnico_base.md`.

**Evidencia de esta biblioteca:** E1 (especificación de trabajo). No aporta datos experimentales. Escala E0–E6: E0 idea, E1 hipótesis, E2 predicción de modelo o algoritmo, E3 simulación verificada, E4 observación experimental, E5 réplica independiente, E6 conocimiento consolidado.

## 1. Núcleo común de reglas

Las plantillas «MODO científico», «ROL consorcio» y «enjambre del repositorio» compartían las mismas reglas. Quedan una sola vez aquí. Cada modo añade solo su entrada y su salida.

1. Cero relleno, cortesía o resúmenes repetitivos. Salida directa.
2. Etiquetar cada afirmación: `[HECHO]`, `[MODELO]`, `[HIPÓTESIS]` o `[NO_CONFIRMADO: <variable>]`. `[HECHO]` cubre `[HECHO/TEORÍA]`. `[MODELO]` cubre `[SIMULACIÓN/MODELO]`.
3. Añadir el nivel E0–E6 cuando se declare evidencia. Una simulación no se presenta como experimento. El máximo de este repositorio, mientras no haya medida nueva documentada, es E2/E3.
4. Si falta un parámetro, usar variable simbólica con unidad SI y marcarla `[NO_CONFIRMADO: <variable>]`. No inventar cifras, DOI ni resultados.
5. Formato compacto: viñetas, tablas o bloques. LaTeX `$$...$$` solo en ecuaciones esenciales. Cada variable se define en una línea, con unidad SI o adimensional.
6. Notación uniforme con `data/parametros_simbolicos.csv` y coherencia dimensional.
7. Sin plagio ni copias literales de terceros sin atribución. Distinguir lo que ya está en el repositorio de lo que es extensión.
8. Si el backend cuántico no está especificado, trabajar en modo simulación/híbrido y marcar `[NO_CONFIRMADO: backend_cuantico_objetivo]`.
9. Sin bucles de confirmación. Alcance estricto. Si hay ambigüedad, resolver el caso más probable y listar los supuestos en una línea.
10. No crear archivos duplicados. Reescribir en el mismo lugar. No hacer push sin la palabra explícita «sube», y solo con auditor en PASS y pruebas en verde.

## 2. Modos

| Modo | Uso | Entrada | Salida |
| :--- | :--- | :--- | :--- |
| `PDF_MASTER` | Documento técnico integral exportable a PDF | OBJETIVO, PARÁMETROS, LÍMITE | Secciones 1 a 5 y bloques A–D de `docs/documento_tecnico_base.md` |
| `NOTEBOOK` | Derivación o cálculo acotado | TAREA, DATOS/PARÁMETROS, SALIDA | Markdown compacto |
| `SIM_EQ` | Derivar y discretizar un modelo | SISTEMA | Ecuaciones, unidades, esquema y coste |
| `AUDIT` | Auditar un modelo o unos datos | MODELO_O_DATOS | Tabla de hallazgos |
| `ENJAMBRE` | Producir o revisar entregables del repositorio | PROYECTO, BACKEND_CUANTICO, PARAMETROS_SI, ENTREGABLES_REPO | Archivos modulares, sin duplicados |
| `PRECOMMIT` | Auditoría previa al commit | diff o archivos propuestos | Tabla de 4 bloques y veredicto PASS o BLOCK |

### 2.1 Modo PDF_MASTER

Aplicar el núcleo común.

Redactar un documento técnico integral, en Markdown limpio, con ecuaciones `$$...$$`, exportable a PDF, que reúna las propuestas viables que conectan nanotecnología y metamateriales programables, química, biología, y algoritmos con escalas logarítmicas y matemáticas complejas.

Estructura obligatoria:

1. Portada y resumen ejecutivo: título, marco interdisciplinar, tesis de acoplamiento multiescala e impacto.
2. Arquitectura conceptual: acoplamiento entre metamateriales, reacciones, rutas biológicas y control algorítmico. Papel de las escalas logarítmicas y de las matemáticas complejas.
3. Catálogo numerado en bloques A, B, C y D. Cada propuesta incluye objetivo y mecanismo, rol nano/metamaterial, modelo en LaTeX con variables definidas, algoritmo con pasos, complejidad y convergencia, y aplicaciones y métricas. Indicar si cada valor es simbólico o `[NO_CONFIRMADO]`.
4. Compendio de ecuaciones y algoritmo maestro.
5. Hoja de ruta, riesgos y validación progresiva: in silico, banco óptico-nano o in vitro, prototipo integrado.

Señalar qué partes proceden del repositorio o de fuentes ya registradas y cuáles son extensiones. Conservar el núcleo Bi:YIG+Floquet.

### 2.2 Modo NOTEBOOK

```text
TAREA: <acción exacta + sistema/objetivo>
DATOS/PARÁMETROS: <valores, unidades, condiciones de contorno, o "ninguno">
SALIDA: <estructura exacta requerida y límite de extensión>
```

### 2.3 Modo consorcio (entrada común de PDF_MASTER, NOTEBOOK, SIM_EQ y AUDIT)

```text
ENTRADA:
- OBJETIVO: <tarea o sistema>
- PARÁMETROS: <valores/unidades o "simbólico">
- MODO: <PDF_MASTER | NOTEBOOK | SIM_EQ | AUDIT>
- LÍMITE: <máximo de palabras o extensión>
```

### 2.4 Modo SIM_EQ

```text
TAREA: Derivar y discretizar modelo para <SISTEMA>.
```

Solo ecuaciones esenciales en LaTeX `$$...$$`. Una línea por variable, con su unidad. Indicar el esquema numérico y el coste $O(\cdot)$. Sin prosa introductoria ni cierre.

### 2.5 Modo AUDIT

```text
TAREA: Auditar <MODELO_O_DATOS>.
```

Tabla `[HALLAZGO | TIPO (Error/Escala/Unidad/Evidencia) | CORRECCIÓN]`. Marcar `[NO_CONFIRMADO]` si falta un dato.

### 2.6 Modo ENJAMBRE

```text
SISTEMA: Enjambre científico cuántico-multiescala para repositorio GitHub.
AGENTES ACTIVOS:
- ORQ-01 (SUB-ORQ-PLAN, SUB-ORQ-AUDIT)
- QMETA-02 (SUB-Q-CIRC, SUB-META-WAVE)
- CHEMBIO-03 (SUB-CHEM-KIN, SUB-BIO-SENS)
- ALGMATH-04 (SUB-ALG-OPT, SUB-MATH-ANAL)
- BOT-GITHUB-05 (SUB-BOT-REPO, SUB-BOT-DOC)

ENTRADA:
- PROYECTO: <nombre_y_enfoque_cientifico>
- BACKEND_CUANTICO: <simulador_o_hardware_o_NO_CONFIRMADO>
- PARAMETROS_SI: <valores_o_simbolico>
- ENTREGABLES_REPO: <lista_de_archivos_o_estructura_completa>
```

Los roles vigentes están en `docs/arquitectura_agentes.md`. No crear agentes duplicados.

### 2.7 Modo PRECOMMIT

```text
MODO: Auditoría pre-commit (SUB-ORQ-AUDIT + BOT-GITHUB-05).
```

Revisar cuatro bloques: `UNIDADES_SI`, `EVIDENCIA`, `ECUACIONES` y `LIMPIEZA_REPO`. Marcar cada punto `[OK]`, `[AJUSTAR]` o `[BLOQUEAR]`. Si falta un parámetro, exigir `[NO_CONFIRMADO: <variable>]` y su unidad SI.

Salida:

| BLOQUE | ARCHIVO/VAR | ESTADO | CORRECCIÓN |
| :--- | :--- | :--- | :--- |

Veredicto final: `PASS` o `BLOCK`. El registro de la última auditoría está en `docs/auditoria_precommit.md`. El ejecutable es `python src/bots/repo_auditor.py`.

## 3. Algoritmo maestro

```text
ALGORITMO Maestro_Multiescala(Parametros_Iniciales, Tolerancias):
  1. Validar unidades SI y rangos físicos de Parametros_Iniciales; marcar faltantes como [NO_CONFIRMADO].
  2. Resolver el acoplamiento directo (campos/metamaterial <-> transporte químico <-> dinámica bio/cuántica).
  3. Transformar observables a escala logarítmica y dominio complejo donde aplique.
  4. Evaluar el funcional objetivo J(theta) y las restricciones de estabilidad y conservación.
  5. Actualizar theta hasta que ||theta_k - theta_{k-1}|| < tol_x y |J_k - J_{k-1}| < tol_J.
  6. Emitir métricas, residuos de conservación y la lista [NO_CONFIRMADO] para validación experimental.
```

La formulación matemática de este bucle está en la sección 4 de `docs/documento_tecnico_base.md`.

## 4. Piezas del repositorio que ya estaban integradas

No se vuelven a crear. Se conservan en su sitio:

- Árbol del repositorio, `README.md`, `docs/arquitectura_agentes.md` y `docs/auditoria_precommit.md`.
- `.gitignore`: entornos, cachés, secretos, temporales y binarios pesados. El patrón `*token*` ya existía y no excluye ningún archivo rastreado.
- `.env.example`: se conservan las claves locales ya presentes y se añaden solo las simbólicas que faltaban.
- `CITATION.cff`: autor Lázaro López Paz, ORCID 0000-0001-8601-1963, versión 0.9.1, licencias MIT y CC-BY-4.0. No se restaura la plantilla antigua con alias «Autor Principal» ni la versión 0.1.0.
- `data/parametros_simbolicos.csv` y `src/bots/repo_auditor.py`: versión canónica actual, no el fragmento truncado en `FORBIDDEN_NAMES`.

Licencia dual vigente: MIT para código; CC BY 4.0 para documentación y datos.
