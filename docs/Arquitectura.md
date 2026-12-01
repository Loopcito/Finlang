# Arquitectura del compilador FinLang (versión final, Hito 3)

## 1. Vista general

```
 programa.fin
     │  texto
     ▼
┌──────────────────────┐   tokens    ┌──────────────────────┐  árbol (parse tree)
│ 1. Análisis léxico   │───────────▶│ 2. Análisis          │──────────────┐
│ FinLangLexer (ANTLR) │             │    sintáctico        │              │
│ errores → [LEX]      │             │ FinLangParser (ANTLR)│              │
└──────────────────────┘             │ errores → [SIN]      │              │
                                     └──────────────────────┘              ▼
┌──────────────────────┐  árbol + tipos por nodo + firmas  ┌──────────────────────┐
│ 4. Generación de     │◀──────────────────────────────────│ 3. Análisis semántico│
│    código (back end) │                                    │ semantic.py (visitor)│
│ codegen.py (llvmlite)│                                    │ errores → [E01..E17] │
└─────────┬────────────┘                                    └──────────────────────┘
          │ módulo LLVM IR (código intermedio)
          ▼
┌──────────────────────┐
│ 5. Optimización      │  -O0 (sin pases) · -O1 · -O2 · -O3   (PassBuilder de LLVM)
│ codegen.optimize()   │  mem2reg/SROA, propagación de constantes, inlining, LICM, DCE...
└─────────┬────────────┘
          ├──▶ --ir   archivo .ll (texto)
          ├──▶ --run  MCJIT de LLVM: compila a código máquina en memoria y ejecuta main()
          ├──▶ --obj  código objeto nativo (.o)
          └──▶ --exe  ejecutable nativo (.o enlazado con cc y libm)
                         errores en ejecución → [EJE]      --tiempos / --stats: medición
```

Cada fase solo corre si la anterior terminó sin errores: con errores léxicos no se parsea, y con
errores sintácticos o semánticos no se genera código. Así el back end puede suponer que el
programa está bien tipado y no repite verificaciones.

## 2. Módulos del repositorio

| Módulo | Fase | Responsabilidad |
|---|---|---|
| `FinLang.g4` | 1 y 2 | Gramática combinada: tokens (palabras reservadas, monedas, literales) y reglas sintácticas con alternativas etiquetadas (`# mulDiv`, `# funcCall`, ...) |
| `gen/` | 1 y 2 | Lexer, parser y visitor generados por ANTLR 4.13.1 (`-Dlanguage=Python3 -visitor -no-listener`) |
| `semantic.py` | 3 | `SemanticAnalyzer(FinLangVisitor)`: tabla de símbolos, sistema de tipos, firmas de funciones, 17 errores |
| `codegen.py` | 4 | `CodeGen(FinLangVisitor)`: recorre el mismo árbol y construye IR con `llvmlite.ir`; `run_jit` y `emit_object` usan `llvmlite.binding` |
| `main.py` | driver | Encadena las fases, recoge errores con `ErrorListener` propios y expone `--tokens --tree --ir --run --obj --exe -O0..-O3 --tiempos --stats` |
| `run_tests.py`, `tests/` | validación | Pruebas automáticas por fase (ver Plan de validación) |
| `tools/oraculo.py` | validación | Cálculo financiero independiente con numpy-financial |
| `tools/derivaciones.py` | documentación | Derivaciones más a la izquierda a partir de la CFG en BNF |
| `tests/optimizacion.py` | validación | Misma salida con -O0, -O2, -O3 y como ejecutable nativo |
| `tools/benchmark.py` | medición | Tiempo por fase, instrucciones del IR antes y después de optimizar, tiempo de ejecución |

## 3. Estructuras de datos

**Árbol sintáctico.** No se construye un AST aparte: se usa el *parse tree* de ANTLR. Las
alternativas etiquetadas de `expr` generan una clase por operación (`MulDivContext`,
`FuncCallContext`, ...), así que el árbol ya distingue cada construcción y ambos visitors
(semántico y generador) despachan por tipo de nodo. Es una decisión de simplicidad: un AST propio
duplicaría la gramática sin aportar información nueva en un lenguaje de este tamaño.

**Tabla de símbolos.** Pila de diccionarios `scopes: list[dict[str, Ty]]`. `scopes[0]` es el
ámbito global; cada bloque `{}`, rama de `si`, cuerpo de `mientras`/`para` apila uno nuevo. La
búsqueda va del tope hacia abajo (ocultamiento de nombres). Las funciones tienen una tabla aparte
`funcs: dict[str, (params, retorno)]` que se llena en una **pasada previa**; por eso se puede
llamar a una función antes de su definición y se admite recursión. Al analizar el cuerpo de una
función, la pila se reemplaza por `[globales, parámetros]`: una función ve las variables globales
declaradas antes que ella, pero no las locales de otros bloques.

**Sistema de tipos.** Clase `Ty(kind, cur)` con `kind ∈ {num, dinero, tasa, bool, texto,
prestamo, error}` y `cur ∈ {PEN, USD, EUR}` para dinero y préstamo. La moneda forma parte del
tipo: `dinero[PEN] ≠ dinero[USD]`. El tipo `error` se propaga hacia arriba sin volver a reportar,
lo que evita errores en cascada. El semántico guarda el tipo de cada expresión en
`types: dict[nodo, Ty]`, que el generador consulta (por ejemplo, para saber con qué formato
imprimir un valor).

| Operación | Resultado |
|---|---|
| dinero[M] ± dinero[M] | dinero[M] (monedas distintas → E04) |
| dinero × num, dinero × tasa | dinero |
| dinero / num | dinero |
| dinero[M] / dinero[M] | num |
| tasa ± tasa, tasa × num, tasa / num | tasa |
| num op num | num |
| comparaciones | bool (operandos del mismo tipo) |
| && || ! | bool (operandos bool) |

## 4. Back end: de FinLang a LLVM IR

| FinLang | LLVM IR |
|---|---|
| num, tasa, dinero | `double` (la tasa se guarda como fracción: 12% → 0.12) |
| bool | `i1` |
| prestamo | `{double, double, double, double, double}` (monto, tea, plazo, comisión, seguro) |
| variable global | `@nombre.N = internal global` |
| variable local / parámetro | `alloca` en el bloque de entrada de la función |
| `si / sino`, `mientras`, `para` | bloques básicos y `br` / `br i1` condicional |
| `&&`, `||` | evaluación en cortocircuito con bloques y `phi` |
| funciones | `define double @fn.nombre(...)`, una por función, declaradas en una pasada previa |
| `mostrar` | `printf` de libc con un formato según el tipo (`%.2f PEN`, `%.6g%%`, ...) |
| `cuota`, `tcea`, `cronograma` | funciones internas generadas en el mismo módulo (`fl_tem`, `fl_cuota`, `fl_tcea`, `fl_cronograma`) |
| `exportar p, "f.csv"` | función interna `fl_exportar` que usa `fopen`/`fprintf`/`fclose` de libc (`FILE*` como `i8*` opaco) |
| potencias | intrínseco `llvm.pow.f64` |

**La moneda se borra en el IR.** El semántico ya garantizó que nunca se mezclan monedas, así que
en ejecución basta un `double`. Es el mismo principio que el borrado de tipos genéricos en Java:
la verificación ocurre en compilación y no cuesta nada en ejecución.

**Errores en ejecución.** Lo que no se conoce al compilar se verifica en el código generado: la
división entre cero, un tipo de cambio no positivo y la validez del préstamo cuando monto, TEA o
plazo vienen de variables (E06 y E07 en ejecución). El programa imprime `[EJE] Línea L:C - ...` y
termina con `exit(1)`.

**Modelo financiero implementado.**
- TEM = (1 + TEA)^(1/12) − 1.
- Cuota (método francés): R = P · i / (1 − (1 + i)^−n).
- Interés total = R · n − P.
- Fila k del cronograma: interés = saldo · i, amortización = R − interés, costos = comisión + seguro · saldo.
- TCEA: TIR mensual r de los pagos totales (P = Σ pago_k / (1 + r)^k), hallada por bisección (200
  iteraciones en [0, 1]), y luego (1 + r)^12 − 1. Sin comisión ni seguro, la TCEA es igual a la TEA,
  lo que sirve como prueba de consistencia.

## 5. Integración de ANTLR y LLVM

ANTLR genera el front end en Python a partir de `FinLang.g4`. El analizador semántico y el
generador de código heredan de `FinLangVisitor`. llvmlite cumple dos roles:
- `llvmlite.ir` construye el módulo en memoria con un `IRBuilder` (no se concatena texto).
- `llvmlite.binding` es un enlace al LLVM nativo: valida el módulo (`verify`), lo compila con MCJIT
  para ejecutarlo en el mismo proceso, o emite código objeto para la arquitectura del equipo.

## 6. Hito 3: optimización y salidas del back end

**Optimización.** `codegen.optimize(modulo, nivel)` vuelve a leer el IR con `llvmlite.binding`, lo
verifica y le aplica el *pipeline* estándar de LLVM para el nivel pedido (el mismo que usa
`clang -O2`) mediante `create_pass_builder` y el nuevo *pass manager*. No se escribieron pases
propios: la generación de IR es deliberadamente simple (variables en `alloca`, una función
interna por rutina financiera) y se deja a LLVM la limpieza. Lo que se observa en el IR:
- `mem2reg`/SROA convierte las variables de pila en registros SSA con nodos `phi`.
- Las rutinas `fl_tem` y `fl_cuota` se integran en línea (*inlining*) y desaparecen.
- Con datos constantes, la propagación de constantes calcula la cuota en compilación: el `main`
  de un préstamo de 30000 USD al 12% queda en una sola llamada a `printf` con 987.66 como constante.
- Las verificaciones `[EJE]` con valores constantes se eliminan porque su condición es falsa.

Por defecto `--ir` y `--run` no optimizan (para que el IR sea legible y corresponda a la
traducción dirigida por la sintaxis) y `--obj`/`--exe` usan `-O2`.

**Ejecutable.** `--exe` emite código objeto con la máquina destino del equipo (`reloc=pic`) y lo
enlaza con el compilador de C del sistema (`cc ... -lm`). Así el programa FinLang corre sin
Python ni llvmlite.

**Medición.** `analyze` y `main` registran el tiempo de cada fase con `time.perf_counter`;
`--tiempos` los imprime en stderr (no altera la salida del programa) y `tools/benchmark.py`
resume la mediana de varias repeticiones. Ver `docs/Resultados_Validacion.md`.

**Cronograma exportable.** Nueva sentencia `exportar <prestamo>, "archivo.csv";`. El semántico
reutiliza las reglas de `cronograma` (E01 si no existe, E09 si no es préstamo). Si el archivo no
se puede crear, el programa termina con `[EJE]`.
