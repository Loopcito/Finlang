# Resultados de tiempos (tools/benchmark.py)

Mediana de 7 repeticiones; tiempos en milisegundos. Python 3.13.18, Linux x86_64.

| Programa | Líneas | Léxico | Sintáctico | Semántico | Gen. IR | Opt. -O2 | Instr. -O0 → -O2 | Ejecución -O0 | Ejecución -O2 |
|---|---|---|---|---|---|---|---|---|---|
| `valido_03_prestamo.fin` | 13 | 0.8 | 0.6 | 0.15 | 1.9 | 9.0 | 167 → 28 (−83%) | 1.3 | 1.3 |
| `valido_09_ejecucion.fin` | 23 | 1.6 | 1.7 | 0.28 | 1.4 | 5.5 | 96 → 7 (−93%) | 1.4 | 1.3 |
| `valido_14_construcciones_hito2.fin` | 49 | 3.6 | 3.4 | 0.58 | 3.9 | 17.1 | 489 → 155 (−68%) | 1.4 | 1.4 |
| `comparar_creditos.fin` | 21 | 1.5 | 1.3 | 0.22 | 2.4 | 17.8 | 368 → 205 (−44%) | 6.8 | 5.3 |
| `estres.fin` | 15 | 1.0 | 0.7 | 0.14 | 1.4 | 10.7 | 185 → 113 (−39%) | 90.6 | 76.0 |
