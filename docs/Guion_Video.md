# Guion del video (máx. 5 min) — FinLang, Hito 1

Prepara la terminal dentro de la carpeta del proyecto con letra grande. Ejecuta `./demo.sh` y avanza con ENTER (o escribe los comandos a mano). Un integrante habla; si son varios, repartan por bloques.

| Tiempo | Qué se muestra | Qué se dice |
|---|---|---|
| 0:00–0:30 | Diapositiva 1–2 | Quiénes somos, el problema: créditos en Perú (TEA, TCEA, cuotas) y hojas de cálculo que no distinguen PEN/USD ni validan reglas. FinLang es un DSL donde dinero, tasa y préstamo son tipos propios. |
| 0:30–1:10 | `cat tests/valido_03_prestamo.fin` | Recorrer el programa: `prestamo`, `cuota()`, `convertir()`, `si`, `cronograma`. Literales `30000 USD` y `12%`. |
| 1:10–1:50 | `python main.py tests/valido_03_prestamo.fin --tokens` | Analizador léxico: PRESTAMO, ID, NUMERO, CURRENCY, PORCENTAJE. Mencionar que un carácter inválido da error `[LEX]`. |
| 1:50–2:30 | `python main.py tests/valido_01_basico.fin --tree` + abrir `FinLang.g4` | Analizador sintáctico: gramática en ANTLR4, precedencia de expresiones, árbol de derivación. |
| 2:30–3:00 | `python main.py tests/valido_03_prestamo.fin` | Resultado OK: pasa las 3 etapas. |
| 3:00–4:10 | `err_E04.fin`, `err_E06_negativa.fin`, `err_multiple.fin` | Analizador semántico: mezcla PEN+USD (E04), tasa negativa (E06), y un programa con 4 errores a la vez (E01, E04, E06, E08), con línea y columna. |
| 4:10–4:30 | `err_lexico.fin`, `err_sintaxis.fin` | Un error léxico y uno sintáctico. |
| 4:30–5:00 | `python run_tests.py` → `23 OK, 0 FAIL` | Cierre: 10 errores semánticos verificados, 23 pruebas; etapa 2: cálculo de cuotas/TCEA y LLVM. |
