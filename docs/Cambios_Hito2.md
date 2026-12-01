# Hito 2: qué había, qué cambió y qué falta

## Qué había (Hito 1)
1. `FinLang.g4` con declaraciones, asignación, expresiones, si/sino, mientras, para, prestamo, mostrar, cronograma, cuota(), interesTotal() y convertir().
2. `semantic.py` con E01–E10; `main.py` con --tokens y --tree; 23 pruebas.
3. El compilador solo analizaba: no calculaba nada.

## Qué cambió
1. **Gramática**: `program : topLevel* EOF`; funciones (`funcion`, parámetros tipados, `retornar`, llamadas); `comision` y `seguro` opcionales en `prestamo`; `tcea()`, `tasaMensual()`, `capitalizar()`. Nuevas palabras reservadas: funcion, retornar, comision, seguro, tcea, tasaMensual, capitalizar (ya no pueden usarse como nombres de variable). Parser regenerado con ANTLR 4.13.1.
2. **Else colgante**: documentado (se asocia al si más cercano) con la prueba `valido_10_else_colgante.fin`; no se reescribió la gramática.
3. **semantic.py**: E01–E10 sin cambios de significado; E02 y E10 se aplican también a funciones, parámetros y campos repetidos del préstamo. Nuevos E11–E17. Guarda el tipo de cada expresión para el back end.
4. **codegen.py (nuevo)**: generación de LLVM IR con llvmlite, ejecución JIT, salida .ll y código objeto. Errores en ejecución `[EJE]`.
5. **main.py**: nuevas opciones --ir, --run y --obj; los errores semánticos se ordenan por línea. Sin opciones se comporta igual que antes.
6. **run_tests.py**: además de los códigos, ejecuta los programas válidos, compara `// SALIDA:` y corre `tests/numericos.py`. `--solo-frontend` reproduce el comportamiento del Hito 1.
7. **Pruebas**: de 23 a 45 archivos .fin más 6 pruebas numéricas (51 en total, todas pasan). Los 23 originales no se modificaron.
8. **tools/oraculo.py (nuevo)**: oráculo con numpy-financial. **tools/derivaciones.py**: CFG actualizada y 5 derivaciones nuevas.
9. **requirements.txt**: se agregan llvmlite y numpy-financial. **setup.sh**: descarga de ANTLR con Maven como respaldo. **demo.sh** y **README.md**: actualizados al Hito 2.
10. **docs/**: restaurada (en el repo de GitHub se había borrado); se agregan Arquitectura.md, Plan_Validacion.md, Informe_Hito2_FinLang (docx/pdf) y este archivo.

## Qué falta
1. Completar los campos en amarillo de la carátula del informe (universidad, curso, profesor, sección, integrantes, URL del repositorio).
2. Confirmado por el docente (10/11/2026): la etapa final pide código intermedio. El compilador genera LLVM IR como código intermedio; no hace falta cambiar el back end.
3. Presentación PDF (máx. 7 diapositivas) y guion del video, si se piden.
4. Subir los cambios al repositorio de GitHub (no se hizo).
5. Hito 3 (propuesta): optimización con pases de LLVM, ejecutable directo, cronograma exportable, medición de tiempos, resultados finales y conclusiones.

## Actualización del informe (10/11/2026)
- El informe del Hito 2 ahora incluye completo el del Hito 1 (Parte I, secciones 1 a 7) y luego el segundo avance (Parte II, secciones 8 a 14), porque el enunciado pide "Todo lo anterior". Por eso supera las 5 páginas (carátula + 10).
- Se agregaron 5 ejemplos por construcción nueva (`tests/valido_14_construcciones_hito2.fin`), la tabla de tokens nuevos y 4 derivaciones más a la izquierda por cada gramática nueva.
