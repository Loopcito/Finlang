# Hito 3 (trabajo final): qué había, qué cambió y qué falta

## Qué había (Hito 2)
Gramática con funciones, comisión/seguro y funciones financieras; semántico E01–E17; generación
de LLVM IR con llvmlite (`--ir`, `--run`, `--obj`); 51 pruebas. El docente confirmó (10/11/2026)
que la etapa final pide código intermedio: el LLVM IR cumple ese requisito.

## Qué cambió
1. **Gramática**: nueva sentencia `exportar <prestamo>, "archivo.csv";` y palabra reservada
   `exportar` (ya no puede usarse como nombre de variable). Parser regenerado con ANTLR 4.13.1.
   El resto de la gramática no cambió.
2. **semantic.py**: `visitExportStmt` reutiliza la regla de `cronograma` (E01 / E09). No hay
   códigos nuevos; E01–E17 conservan su significado.
3. **codegen.py**:
   - `fl_exportar`: escribe el cronograma en CSV con `fopen`/`fprintf`/`fclose`; si no puede crear
     el archivo, el programa termina con `[EJE]`.
   - `optimize()`: pases estándar de LLVM (`-O1`/`-O2`/`-O3`) con el nuevo pass manager.
   - `estadisticas()`: funciones, bloques e instrucciones de un módulo.
   - `emit_executable()`: ejecutable nativo (objeto + enlace con `cc -lm`).
4. **main.py**: opciones `--exe`, `-O0`…`-O3`, `--tiempos` y `--stats`. Sin las opciones nuevas se
   comporta igual que en el Hito 2 (`--obj` ya usaba -O2).
5. **Pruebas**: de 51 a 80. Nuevos 5 casos léxicos y 6 sintácticos (`err_lexico_*`, `err_sintaxis_*`), `valido_15_exportar.fin`, `err_E09_exportar.fin`,
   `err_EJE_exportar.fin`; `tests/numericos.py` también verifica el CSV fila por fila;
   nuevo `tests/optimizacion.py` (15 casos). `run_tests.py` ejecuta los programas en una carpeta
   temporal para no dejar CSV sueltos.
6. **tools/benchmark.py** (nuevo) y **ejemplos/** (`comparar_creditos.fin`, `estres.fin`).
7. **docs/**: Arquitectura y Plan de validación actualizados; nuevos `Resultados_Validacion.md`,
   `Resultados_Tiempos.md`, `Guion_Video_Final.md`, informe final y presentación final.
8. **README.md** y **demo.sh** actualizados al trabajo final.

## Qué falta (lo hace el grupo)
1. (Hecho 01/12/2026) El informe final y el del Hito 2 usan la carátula del grupo tal cual (con el
   logo de la UPC); los títulos y subtítulos van en negro. El informe parcial y la portada de la
   presentación tienen los mismos datos del grupo.
2. Subir el repositorio a GitHub y adjuntar el ZIP en la entrega.
3. Grabar el video (máx. 5 min) siguiendo `docs/Guion_Video_Final.md` y `./demo.sh`.
4. Ensayar la sustentación (notas del orador en la presentación).
