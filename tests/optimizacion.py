"""Pruebas de optimización (Hito 3).

Los pases de optimización de LLVM no deben cambiar lo que hace el programa. Para cada
tests/valido_*.fin se compara la salida de:
  -O0 (JIT, sin optimizar)  ==  -O2 (JIT)  ==  -O3 (JIT)  ==  ejecutable nativo -O2
y se verifica que -O2 no aumenta el número de instrucciones del IR.
Si no hay compilador de C para enlazar, la comparación con el ejecutable se omite y se avisa.
"""
import glob, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAIN = os.path.join(ROOT, "main.py")
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "gen"))
from main import analyze                                   # noqa: E402
from codegen import CodeGen, optimize, estadisticas        # noqa: E402

CC = shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")


def ejecutar(cmd, cwd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=120)
    return r.returncode, r.stdout


ok = fail = 0
for path in sorted(glob.glob(os.path.join(HERE, "valido_*.fin"))):
    name = os.path.relpath(path, ROOT)
    errores = []
    with tempfile.TemporaryDirectory() as tmp:
        salidas = {}
        for nivel in ("-O0", "-O2", "-O3"):
            salidas[nivel] = ejecutar([sys.executable, MAIN, path, "--run", nivel], tmp)
        if CC:
            exe = os.path.join(tmp, "programa")
            code, _ = ejecutar([sys.executable, MAIN, path, "--exe", exe], tmp)
            salidas["exe"] = ejecutar([exe], tmp) if code == 0 else (code, "<no se pudo generar el ejecutable>")
    base = salidas["-O0"]
    for k, v in salidas.items():
        if v != base:
            errores.append(f"{k} difiere de -O0")
    ctx = {}
    analyze(open(path, encoding="utf-8").read(), ctx=ctx)
    mod = CodeGen(ctx["sema"]).generate(ctx["tree"])
    i0, i2 = estadisticas(optimize(mod, 0))["instrucciones"], estadisticas(optimize(mod, 2))["instrucciones"]
    if i2 > i0:
        errores.append(f"-O2 tiene más instrucciones ({i2}) que -O0 ({i0})")
    good = not errores
    ok += good; fail += not good
    variantes = "-O0 = -O2 = -O3" + (" = ejecutable" if CC else " (sin cc: ejecutable omitido)")
    print("PASS" if good else "FAIL", "optim.", name, f"{variantes}; instrucciones {i0} -> {i2}" if good else errores)
print(f"{ok} OK, {fail} FAIL")
