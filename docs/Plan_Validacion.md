# Plan de validación del compilador FinLang (versión final, Hito 3)

## 1. Objetivo
Comprobar que cada fase acepta los programas válidos, rechaza los inválidos con el código correcto
y en la línea correcta, y que el código generado calcula cifras financieras correctas.

## 2. Tipos de prueba

| Tipo | Qué verifica | Casos | Criterio de aceptación | Automatización |
|---|---|---|---|---|
| Léxicas | Caracteres no reconocidos, tokens (`--tokens`) | 6 `err_lexico*.fin` (#, @, $, &, ñ, cadena sin cerrar) | Se reporta `[LEX]` con línea y columna, y no se parsea | `// ESPERA: LEX` |
| Sintácticas | Estructura según la gramática | 7 `err_sintaxis*.fin` (falta ; ) o }, orden del préstamo, palabra reservada, para sin desde, operando faltante) + todos los válidos | Se reporta `[SIN]`; los válidos no producen errores | `// ESPERA: SIN` / `OK` |
| Semánticas | E01–E17 | 28 archivos `err_*.fin` (al menos uno por código, más variantes y casos con varios errores) | El conjunto de códigos obtenido es igual al declarado | `// ESPERA: E04 E06 ...` |
| De ejecución | El IR generado es válido, termina y su salida es la esperada | 15 `valido_*.fin` (los 15 se compilan y ejecutan; 9 comparan su salida línea por línea) | Salida igual a las líneas `// SALIDA:`, código de salida 0 | `run_tests.py` ejecuta `main.py --run` |
| Errores en ejecución | División entre cero; TEA inválida calculada desde variables; CSV que no se puede crear | `err_EJE_division.fin`, `err_EJE_tea.fin`, `err_EJE_exportar.fin` | Se imprime `[EJE]` y el programa termina | `// ESPERA: EJE` |
| Numéricas | Cuota, interés total, TEM, TCEA y **cada fila** del cronograma, en pantalla y en el CSV exportado | 6 préstamos en `tests/numericos.py` (PEN, USD y EUR; de 1 a 240 meses; con y sin comisión y seguro) | Diferencia ≤ 0.01 en montos y ≤ 0.0005 puntos porcentuales en tasas, frente a numpy-financial | `tests/numericos.py` |
| Optimización (Hito 3) | Los pases de LLVM no cambian el comportamiento y no agrandan el código | 15 `valido_*.fin` en `tests/optimizacion.py` | Salida idéntica con -O0, -O2, -O3 y ejecutable nativo; instrucciones -O2 ≤ -O0 | `tests/optimizacion.py` |
| Rendimiento (Hito 3) | Tiempo por fase y efecto de -O2 | 5 programas en `tools/benchmark.py` (incluye `ejemplos/estres.fin`) | Se reporta (no hay umbral): mediana de 7 repeticiones | `tools/benchmark.py` |
| Regresión | Lo del Hito 1 sigue funcionando | Los 23 casos del Hito 1, sin cambios | Mismos resultados que en el Hito 1 | `python run_tests.py --solo-frontend` |

**Oráculo independiente.** `tools/oraculo.py` no importa nada de FinLang. Calcula la cuota con
`numpy_financial.pmt`, el interés de cada mes con `ipmt` y la TCEA con `irr` (TIR). Las cifras que
produce el código LLVM se comparan contra estas.

## 3. Cobertura

| Elemento | Esperada | Medida |
|---|---|---|
| Códigos de error E01–E17 | 100% con un caso inválido cada uno | 17/17 |
| Sentencia `exportar` (Hito 3) | caso válido, inválido y de ejecución | `valido_15`, `err_E09_exportar`, `err_EJE_exportar` |
| Construcciones nuevas con un caso válido | 100% | Funciones, retornar, comisión, seguro, tcea, tasaMensual, capitalizar: cubiertas en `valido_07` a `valido_13` |
| Líneas de `semantic.py` | ≥ 90% | **97%** (coverage.py) |
| Líneas de `codegen.py` | ≥ 90% | **95%** (coverage.py; Hito 2: 97%) |

Las líneas que no se cubren son ramas defensivas que no pueden ocurrir si el semántico no reportó
errores (por ejemplo, una función duplicada en el generador) y las funciones `run_jit` /
`emit_object`/`emit_executable`, que se prueban desde la línea de comandos y no dentro del proceso de medición.
Para medir: `coverage run --include=semantic.py,codegen.py <script que analiza y genera todos los tests>`.

## 4. Cómo se ejecuta
```
python run_tests.py                 # todo: front end, ejecución, numéricas y optimización
python tests/optimizacion.py        # solo optimización (-O0 = -O2 = -O3 = ejecutable)
python tools/benchmark.py 7         # tiempos
python run_tests.py --solo-frontend # solo códigos de error (equivalente al Hito 1)
python tests/numericos.py           # solo numéricas
python tools/oraculo.py             # cifras de referencia del ejemplo
```
Cada archivo `.fin` declara su resultado en la primera línea (`// ESPERA: ...`) y, si corresponde,
su salida (`// SALIDA: ...`). Para agregar una prueba basta con crear el archivo en `tests/`.

## 5. Resultados
Los resultados finales (01/12/2026) están en `docs/Resultados_Validacion.md`: **80 OK, 0 FAIL**.
