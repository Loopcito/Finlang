"""Prueba del ejemplo complejo ejemplos/simulador_familiar.fin (trabajo final).

Recalcula en Python, de forma independiente, cada número que imprime el programa
(capacidad de pago, plan de ahorro, cuotas, TEM, TCEA, interés, tabla de sensibilidad,
crédito en dólares) usando tools/oraculo.py (numpy-financial), y compara también los
4 CSV exportados fila por fila. Además verifica que -O0, -O2, -O3 y el ejecutable nativo
dan exactamente la misma salida.
"""
import csv, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MAIN = os.path.join(ROOT, "main.py")
FIN = os.path.join(ROOT, "ejemplos", "simulador_familiar.fin")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import oraculo  # noqa: E402

CC = shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")
m2 = lambda x: f"{x:.2f}"
pct = lambda x: f"{x * 100:.6g}%"


def esperado():
    """Salida esperada (sin el cronograma) calculada con Python + numpy-financial."""
    ingreso, gastos, ahorro, precio = 12500.0, 4300.0, 18000.0, 420000.0
    r_ahorro, tc = 0.0045, 3.75
    L = []
    libre = ingreso - gastos
    cap = 0.0 if libre <= 0 else libre * 0.40
    L += ["== 1. Capacidad de pago ==", f"Ingreso libre: {m2(libre)} PEN Cuota máxima: {m2(cap)} PEN"]
    inicial = precio * 0.20
    credito = precio - inicial
    L += ["== 2. Cuota inicial ==", f"Inicial requerida: {m2(inicial)} PEN Ahorro actual: {m2(ahorro)} PEN"]

    def meses_meta(ini, aporte, r, meta, tope):
        s, mes = ini, 0
        while s < meta and mes < tope:
            s, mes = s + s * r + aporte, mes + 1
        return mes if s >= meta else -1

    meses_ahorro, encontrado = 0, ahorro >= inicial
    c = 15
    while not encontrado and c <= 35:
        m = meses_meta(ahorro, 100.0 * c, r_ahorro, inicial, 36)
        if m > 0:
            encontrado, meses_ahorro = True, m
            L.append(f"Aportando {m2(100.0 * c)} PEN al mes, la meta se alcanza en {m} meses")
        else:
            c += 5
    L.append(f"Ahorro actual al final del plan: {m2(ahorro * (1 + r_ahorro) ** meses_ahorro)} PEN")

    bancos = {"A": (0.089, 10.0, 0.00028), "B": (0.084, 35.0, 0.00055), "C": (0.096, 0.0, 0.0002)}
    nivel = lambda t: 1 if t < 0.095 else (2 if t < 0.12 else 3)
    info = {}
    L += ["== 3. Ofertas hipotecarias ==", f"Monto a financiar: {m2(credito)} PEN"]
    for k, (tea, com, seg) in bancos.items():
        cu, tcea = oraculo.cuota(credito, tea, 240), oraculo.tcea(credito, tea, 240, com, seg)
        info[k] = (cu, com, tcea)
        L.append(f"{k}: cuota {m2(cu)} PEN TEM {pct(oraculo.tem(tea))} TCEA {pct(tcea)} nivel {nivel(tcea)}")
    L.append("Interés total A, B, C: " + " ".join(f"{m2(oraculo.interes_total(credito, b[0], 240))} PEN" for b in bancos.values()))
    for k in "ABC":
        L.append(f"Pago total sin seguro {k}: {m2((info[k][0] + info[k][1]) * 240)} PEN")
    mejor, mejor_t = None, 1.0
    for k in "ABC":
        cu, com, t = info[k]
        if cu + com <= cap and t < mejor_t:
            mejor, mejor_t = k, t
    L.append(f"Mejor oferta: Banco {mejor} con TCEA {pct(mejor_t)}" if mejor else "Ninguna oferta cabe en la capacidad de pago")

    L.append("== 4. Cuota por TEA y plazo (* = no cabe) ==")
    for i in range(8, 12):
        for q in range(3, 6):
            cu = oraculo.cuota(credito, i / 100, q * 60)
            L.append(f"{i}% {q * 60} {m2(cu)} PEN" + ("" if cu <= cap else " *"))

    cu_auto = oraculo.cuota(18000, 0.135, 48)
    soles = cu_auto * tc
    depa = info[mejor or "A"][0]
    t_auto = oraculo.tcea(18000, 0.135, 48, 4.0, 0.0004)
    L += ["== 5. Crédito vehicular ==",
          f"Cuota auto: {m2(cu_auto)} USD = {m2(soles)} PEN TCEA {pct(t_auto)} nivel {nivel(t_auto)}"]
    L.append("Pueden tomar ambos créditos" if depa + soles <= cap else f"No conviene tomar ambos: se pasan por {m2(depa + soles - cap)} PEN")
    csvs = {"hipoteca_bancoA.csv": (credito, *bancos["A"], 240), "hipoteca_bancoB.csv": (credito, *bancos["B"], 240),
            "hipoteca_bancoC.csv": (credito, *bancos["C"], 240), "vehicular.csv": (18000, 0.135, 4.0, 0.0004, 48)}
    return L, csvs


def correr(cmd, cwd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=300)
    return r.returncode, r.stdout


exp, csvs = esperado()
ok = fail = 0


def informe(good, desc, errores):
    global ok, fail
    ok += good; fail += not good
    print("PASS" if good else "FAIL", "ejem. ", desc, "" if good else errores[:3])


with tempfile.TemporaryDirectory() as tmp:
    code, out = correr([sys.executable, MAIN, FIN, "--run"], tmp)
    lineas = [l for l in out.splitlines() if l.strip()]
    # 1) números impresos (todo excepto el cronograma, que se compara aparte)
    resumen = [l for l in lineas if not l.lstrip()[:1].isdigit() or "%" in l.split()[0]]
    resumen = [l for l in resumen if not l.startswith(("Cronograma", " Mes", "Total intereses"))][:len(exp)]
    errores = [f"esperado {e!r}, obtenido {g!r}" for e, g in zip(exp, resumen) if e != g]
    if code != 0 or len(resumen) < len(exp):
        errores.append(f"código {code}, {len(resumen)} de {len(exp)} líneas")
    informe(not errores, f"simulador_familiar.fin: {len(exp)} líneas de resultados vs Python + numpy-financial", errores)
    # 2) cronograma en pantalla del crédito vehicular
    filas = [l.split() for l in lineas if l.split()[0].isdigit() and len(l.split()) == 8]
    ref = oraculo.cronograma(18000, 0.135, 48, 4.0, 0.0004)
    errores = [f"fila {f[0]}" for f, r in zip(filas, ref) if max(abs(float(a) - b) for a, b in zip(f[1:], r[1:])) > 0.011]
    if len(filas) != 48:
        errores.append(f"{len(filas)} filas")
    informe(not errores, "simulador_familiar.fin: cronograma vehicular de 48 filas vs numpy-financial", errores)
    # 3) los 4 CSV exportados
    for nombre, (monto, tea, com, seg, n) in csvs.items():
        ruta = os.path.join(tmp, nombre)
        filas = list(csv.reader(open(ruta, encoding="utf-8")))[1:] if os.path.exists(ruta) else []
        ref = oraculo.cronograma(monto, tea, n, com, seg)
        errores = [f"fila {f[0]}" for f, r in zip(filas, ref) if max(abs(float(a) - b) for a, b in zip(f[1:], r[1:])) > 0.011]
        if len(filas) != n:
            errores.append(f"{len(filas)} filas, se esperaban {n}")
        informe(not errores, f"simulador_familiar.fin: {nombre} ({n} filas) vs numpy-financial", errores)
    # 4) misma salida con optimización y como ejecutable nativo
    salidas = {}
    for nivel in ("-O2", "-O3"):
        salidas[nivel] = correr([sys.executable, MAIN, FIN, "--run", nivel], tmp)[1]
    if CC:
        exe = os.path.join(tmp, "simulador")
        if correr([sys.executable, MAIN, FIN, "--exe", exe], tmp)[0] == 0:
            salidas["exe"] = correr([exe], tmp)[1]
        else:
            salidas["exe"] = "<no se pudo generar el ejecutable>"
    errores = [k for k, v in salidas.items() if v != out]
    informe(not errores, f"simulador_familiar.fin: -O0 = {' = '.join(salidas)}"
            + ("" if CC else " (sin compilador de C: se omite el ejecutable)"), errores)
print(f"{ok} OK, {fail} FAIL")
