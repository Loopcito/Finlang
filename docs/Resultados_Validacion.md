# Resultados de la validación del compilador FinLang (trabajo final)

Fecha: 01/12/2026. Entorno: Linux x86_64, Python 3.13, antlr4-python3-runtime 4.13.1 (parser
regenerado con ANTLR 4.13.1), llvmlite 0.50.0 (LLVM 22), numpy-financial 1.1.0, cc/clang 18.
Comando: `python run_tests.py` (unos 12 s).

## 1. Resumen

| Tipo | Casos | Pasan |
|---|---|---|
| Léxicas | 6 | 6 |
| Sintácticas | 7 | 7 |
| Semánticas (E01–E17) | 28 | 28 |
| Ejecución de programas válidos | 15 | 15 |
| Errores en ejecución `[EJE]` | 3 | 3 |
| Numéricas vs oráculo (pantalla y CSV) | 6 | 6 |
| Optimización (-O0 = -O2 = -O3 = ejecutable) | 15 | 15 |
| **Total** | **80** | **80** (`80 OK, 0 FAIL`) |

Regresión: `python run_tests.py --solo-frontend` → 56 OK, 0 FAIL (incluye los 23 casos del Hito 1
sin modificar). Cobertura de líneas (coverage.py): `semantic.py` 97%, `codegen.py` 95%.

## 2. Exactitud numérica (compilador / oráculo numpy-financial)

| Préstamo | Cuota | Interés total | TCEA | Filas CSV |
|---|---|---|---|---|
| 30000 USD, TEA 12%, 36 m, com. 0, seg. 0% | 987.66 / 987.66 | 5555.84 / 5555.84 | 12% / 12.0000% | 36 |
| 10000 PEN, TEA 20%, 12 m, com. 10, seg. 0.08% | 918.57 / 918.57 | 1022.82 / 1022.82 | 23.6549% / 23.6549% | 12 |
| 8000 PEN, TEA 24.5%, 18 m, com. 0, seg. 0% | 526.27 / 526.27 | 1472.95 / 1472.95 | 24.5% / 24.5000% | 18 |
| 150000 PEN, TEA 9.5%, 240 m, com. 15, seg. 0.03% | 1360.20 / 1360.20 | 176448.84 / 176448.84 | 10.0596% / 10.0596% | 240 |
| 2500 EUR, TEA 45%, 6 m, com. 5, seg. 0% | 463.71 / 463.71 | 282.27 / 282.27 | 50.5852% / 50.5852% | 6 |
| 1000 PEN, TEA 100%, 1 m, com. 0, seg. 0% | 1059.46 / 1059.46 | 59.46 / 59.46 | 100% / 100.0000% | 1 |

Además, cada fila del cronograma (en pantalla y en el CSV) difiere del oráculo en menos de 0.011.

## 3. Efecto de la optimización

Ejemplo: `prestamo auto { monto: 30000 USD; tea: 12%; plazo: 36; } mostrar "Cuota:", cuota(auto);`

| | -O0 | -O2 |
|---|---|---|
| Funciones definidas | 3 (`main`, `fl_tem`, `fl_cuota`) | 1 (`main`) |
| Bloques básicos | 9 | 1 |
| Instrucciones | 64 | 3 |

Con -O2 el `main` queda en `printf(..., 987.66)` + `fflush` + `ret`: LLVM integró las rutinas,
propagó las constantes y eliminó las verificaciones `[EJE]` que nunca se cumplen. La cuota se
calcula en tiempo de compilación.

## 4. Tiempos (tools/benchmark.py)

Mediana de 7 repeticiones; tiempos en milisegundos. Python 3.13.18, Linux x86_64.

| Programa | Líneas | Léxico | Sintáctico | Semántico | Gen. IR | Opt. -O2 | Instr. -O0 → -O2 | Ejecución -O0 | Ejecución -O2 |
|---|---|---|---|---|---|---|---|---|---|
| `valido_03_prestamo.fin` | 13 | 0.8 | 0.6 | 0.15 | 1.9 | 9.0 | 167 → 28 (−83%) | 1.3 | 1.3 |
| `valido_09_ejecucion.fin` | 23 | 1.6 | 1.7 | 0.28 | 1.4 | 5.5 | 96 → 7 (−93%) | 1.4 | 1.3 |
| `valido_14_construcciones_hito2.fin` | 49 | 3.6 | 3.4 | 0.58 | 3.9 | 17.1 | 489 → 155 (−68%) | 1.4 | 1.4 |
| `comparar_creditos.fin` | 21 | 1.5 | 1.3 | 0.22 | 2.4 | 17.8 | 368 → 205 (−44%) | 6.8 | 5.3 |
| `estres.fin` | 15 | 1.0 | 0.7 | 0.14 | 1.4 | 10.7 | 185 → 113 (−39%) | 90.6 | 76.0 |

Lectura:
- El front end (léxico + sintáctico + semántico) tarda unos pocos milisegundos en programas de este tamaño.
- -O2 reduce las instrucciones del IR entre 39% y 93%. La optimización cuesta de 5 a 18 ms.
- En programas pequeños el tiempo de ejecución lo domina el arranque del proceso (~1 ms), así que
  -O2 no cambia nada visible. En `estres.fin` (60 TCEA a 240 meses, unas 2.9 millones de
  potencias) -O2 reduce el tiempo de ejecución un 16% aproximadamente; el resto lo domina `pow` de libm,
  que la optimización no puede evitar.
- Los tiempos varían entre equipos; las cifras sirven para comparar fases y niveles entre sí.

## 5. Limitaciones conocidas
- El IR optimizado (`--ir -O2`) usa sintaxis de LLVM 21+; con lli/clang 18 se usa el IR sin optimizar o `--exe`.
- E06/E07 solo se detectan en compilación sobre literales; con variables se verifican en ejecución (`[EJE]`).
- La TCEA se obtiene por bisección en [0, 1] de TIR mensual: cubre TCEA hasta (1+1)^12 − 1, suficiente para créditos reales.
