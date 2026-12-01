"""Medición de tiempos y del efecto de la optimización (Hito 3).

Para cada programa mide (mediana de N repeticiones):
  - tiempo de cada fase del compilador: léxico, sintáctico, semántico, generación de IR, optimización -O2;
  - instrucciones del IR sin optimizar (-O0) y optimizado (-O2);
  - tiempo de ejecución del ejecutable nativo compilado con -O0 y con -O2.
Uso: python tools/benchmark.py [N] [--md salida.md]
"""
import os, shutil, statistics, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "gen"))
from main import analyze                                                       # noqa: E402
from codegen import CodeGen, optimize, estadisticas, emit_executable           # noqa: E402

PROGRAMAS = ["tests/valido_03_prestamo.fin", "tests/valido_09_ejecucion.fin",
             "tests/valido_14_construcciones_hito2.fin", "ejemplos/comparar_creditos.fin", "ejemplos/estres.fin"]
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 5
med = statistics.median


def fases(texto):
    ctx = {}
    analyze(texto, ctx=ctx)
    t = dict(ctx["tiempos"])
    t0 = time.perf_counter()
    mod = CodeGen(ctx["sema"]).generate(ctx["tree"])
    t["generación IR"] = time.perf_counter() - t0
    t0 = time.perf_counter()
    optimize(mod, 2)
    t["optimización -O2"] = time.perf_counter() - t0
    return t, mod


def ejecutar(exe, cwd):
    t0 = time.perf_counter()
    subprocess.run([exe], cwd=cwd, capture_output=True, check=True)
    return time.perf_counter() - t0


filas = []
cc = shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")
for prog in PROGRAMAS:
    texto = open(os.path.join(ROOT, prog), encoding="utf-8").read()
    medidas = [fases(texto) for _ in range(N)]
    mod = medidas[-1][1]
    t = {k: med(m[0][k] for m in medidas) * 1000 for k in medidas[0][0]}
    i0, i2 = estadisticas(optimize(mod, 0))["instrucciones"], estadisticas(optimize(mod, 2))["instrucciones"]
    e0 = e2 = float("nan")
    if cc:
        with tempfile.TemporaryDirectory() as tmp:
            x0, x2 = os.path.join(tmp, "p0"), os.path.join(tmp, "p2")
            emit_executable(mod, x0, 0)
            emit_executable(mod, x2, 2)
            ejecutar(x0, tmp); ejecutar(x2, tmp)                 # calentamiento
            e0 = med(ejecutar(x0, tmp) for _ in range(N)) * 1000
            e2 = med(ejecutar(x2, tmp) for _ in range(N)) * 1000
    filas.append((prog, len(texto.splitlines()), t, i0, i2, e0, e2))

cab = ("| Programa | Líneas | Léxico | Sintáctico | Semántico | Gen. IR | Opt. -O2 | Instr. -O0 → -O2 "
       "| Ejecución -O0 | Ejecución -O2 |")
lineas = [f"Mediana de {N} repeticiones; tiempos en milisegundos. "
          f"Python {sys.version.split()[0]}, {os.uname().sysname} {os.uname().machine}.", "",
          cab, "|" + "---|" * 10]
for prog, nl, t, i0, i2, e0, e2 in filas:
    red = 100 * (i0 - i2) / i0
    lineas.append(f"| `{os.path.basename(prog)}` | {nl} | {t['léxico']:.1f} | {t['sintáctico']:.1f} | "
                  f"{t['semántico']:.2f} | {t['generación IR']:.1f} | {t['optimización -O2']:.1f} | "
                  f"{i0} → {i2} (−{red:.0f}%) | {e0:.1f} | {e2:.1f} |")
salida = "\n".join(lineas)
print(salida)
if "--md" in sys.argv:
    with open(sys.argv[sys.argv.index("--md") + 1], "w", encoding="utf-8") as f:
        f.write("# Resultados de tiempos (tools/benchmark.py)\n\n" + salida + "\n")
