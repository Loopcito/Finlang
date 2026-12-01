#!/usr/bin/env bash
# Secuencia del video final (≤ 5 min). Presiona ENTER entre pasos.
paso() { echo; echo "\$ $*"; read -r _; "$@"; }
clear
echo "== FinLang: demo del compilador (trabajo final) =="; read -r _
# Front end
paso cat ejemplos/comparar_creditos.fin
paso python main.py tests/valido_03_prestamo.fin --tokens
paso python main.py tests/err_multiple.fin
paso python main.py tests/err_funciones_multiple.fin
# Back end: código intermedio, optimización y ejecución
paso python main.py tests/valido_11_prestamo_auto.fin --ir
paso python main.py tests/valido_11_prestamo_auto.fin --ir -O2 --stats
paso python main.py ejemplos/comparar_creditos.fin --run --tiempos
paso head -5 bancoA.csv
paso python main.py ejemplos/comparar_creditos.fin --exe comparar
paso ./comparar
paso python main.py tests/err_EJE_tea.fin --run
# Validación
paso python run_tests.py
rm -f comparar bancoA.csv bancoB.csv
