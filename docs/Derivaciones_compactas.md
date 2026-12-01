
## Declaraciones

**1.** `num meses = 12;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  num meses init ;
  ⇒  num meses = expr ;
  ⇒* num meses = 12 ;
```

**2.** `dinero saldo = 15000 PEN;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  dinero moneda ID init ;
  ⇒  dinero saldo init ;
  ⇒  dinero saldo = expr ;
  ⇒* dinero saldo = 15000 PEN ;
```

**3.** `dinero[USD] ahorro;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  dinero moneda ID init ;
  ⇒  dinero [ USD ] ahorro init ;
  ⇒  dinero [ USD ] ahorro ;
```

**4.** `bool meta = falso;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  bool meta init ;
  ⇒  bool meta = expr ;
  ⇒* bool meta = falso ;
```

## Asignaciones

**1.** `meses = meses + 1;`  (desde `assignment`)
```
assignment
  ⇒  meses = expr ;
  ⇒* meses = addE + mulE ;
  ⇒* meses = meses + mulE ;
  ⇒* meses = meses + 1 ;
```

**2.** `tem = 2%;`  (desde `assignment`)
```
assignment
  ⇒  tem = expr ;
  ⇒* tem = 2% ;
```

**3.** `meta = verdadero;`  (desde `assignment`)
```
assignment
  ⇒  meta = expr ;
  ⇒* meta = verdadero ;
```

**4.** `ahorro = 0 USD;`  (desde `assignment`)
```
assignment
  ⇒  ahorro = expr ;
  ⇒* ahorro = 0 USD ;
```

## Expresiones

**1.** `saldo * tem`  (desde `expr`)
```
expr
  ⇒* mulE * unE
  ⇒* saldo * unE
  ⇒* saldo * tem
```

**2.** `(a + b) / 2`  (desde `expr`)
```
expr
  ⇒* mulE / unE
  ⇒* ( expr ) / unE
  ⇒* ( addE + mulE ) / unE
  ⇒* ( a + mulE ) / unE
  ⇒* ( a + b ) / unE
  ⇒* ( a + b ) / 2
```

**3.** `a > 1000 PEN && mes < 36`  (desde `expr`)
```
expr
  ⇒* andE && eqE
  ⇒* relE > addE && eqE
  ⇒* a > addE && eqE
  ⇒* a > 1000 PEN && eqE
  ⇒* a > 1000 PEN && relE < addE
  ⇒* a > 1000 PEN && mes < addE
  ⇒* a > 1000 PEN && mes < 36
```

**4.** `convertir(saldo, USD, 3.75)`  (desde `expr`)
```
expr
  ⇒* convertir ( expr , CURRENCY , expr )
  ⇒* convertir ( saldo , USD , expr )
  ⇒* convertir ( saldo , USD , 3.75 )
```

## Sentencias selectivas

**1.** `si (meta) mostrar "ok";`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒* si ( meta ) statement elsePart
  ⇒* si ( meta ) mostrar expr exprTail ; elsePart
  ⇒* si ( meta ) mostrar "ok" exprTail ; elsePart
  ⇒  si ( meta ) mostrar "ok" ; elsePart
  ⇒  si ( meta ) mostrar "ok" ;
```

**2.** `si (a == b) n = 1; sino n = 2;`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒* si ( eqE == relE ) statement elsePart
  ⇒* si ( a == relE ) statement elsePart
  ⇒* si ( a == b ) statement elsePart
  ⇒* si ( a == b ) n = expr ; elsePart
  ⇒* si ( a == b ) n = 1 ; elsePart
  ⇒  si ( a == b ) n = 1 ; sino statement
  ⇒* si ( a == b ) n = 1 ; sino n = expr ;
  ⇒* si ( a == b ) n = 1 ; sino n = 2 ;
```

**3.** `si (saldo > 0 PEN) { mostrar "ok"; }`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒* si ( relE > addE ) statement elsePart
  ⇒* si ( saldo > addE ) statement elsePart
  ⇒* si ( saldo > 0 PEN ) statement elsePart
  ⇒* si ( saldo > 0 PEN ) { stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { statement stmtList } elsePart
  ⇒* si ( saldo > 0 PEN ) { mostrar expr exprTail ; stmtList } elsePart
  ⇒* si ( saldo > 0 PEN ) { mostrar "ok" exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; }
```

**4.** `si (meta) n = 1; sino si (a > b) n = 2;`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒* si ( meta ) statement elsePart
  ⇒* si ( meta ) n = expr ; elsePart
  ⇒* si ( meta ) n = 1 ; elsePart
  ⇒  si ( meta ) n = 1 ; sino statement
  ⇒* si ( meta ) n = 1 ; sino si ( expr ) statement elsePart
  ⇒* si ( meta ) n = 1 ; sino si ( relE > addE ) statement elsePart
  ⇒* si ( meta ) n = 1 ; sino si ( a > addE ) statement elsePart
  ⇒* si ( meta ) n = 1 ; sino si ( a > b ) statement elsePart
  ⇒* si ( meta ) n = 1 ; sino si ( a > b ) n = expr ; elsePart
  ⇒* si ( meta ) n = 1 ; sino si ( a > b ) n = 2 ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = 2 ;
```

## Sentencias iterativas

**1.** `mientras (saldo > 0 PEN) saldo = saldo - cuota1;`  (desde `whileStmt`)
```
whileStmt
  ⇒  mientras ( expr ) statement
  ⇒* mientras ( relE > addE ) statement
  ⇒* mientras ( saldo > addE ) statement
  ⇒* mientras ( saldo > 0 PEN ) statement
  ⇒* mientras ( saldo > 0 PEN ) saldo = expr ;
  ⇒* mientras ( saldo > 0 PEN ) saldo = addE - mulE ;
  ⇒* mientras ( saldo > 0 PEN ) saldo = saldo - mulE ;
  ⇒* mientras ( saldo > 0 PEN ) saldo = saldo - cuota1 ;
```

**2.** `mientras (!meta && mes < 36) mes = mes + 1;`  (desde `whileStmt`)
```
whileStmt
  ⇒  mientras ( expr ) statement
  ⇒* mientras ( andE && eqE ) statement
  ⇒* mientras ( ! unE && eqE ) statement
  ⇒* mientras ( ! meta && eqE ) statement
  ⇒* mientras ( ! meta && relE < addE ) statement
  ⇒* mientras ( ! meta && mes < addE ) statement
  ⇒* mientras ( ! meta && mes < 36 ) statement
  ⇒* mientras ( ! meta && mes < 36 ) mes = expr ;
  ⇒* mientras ( ! meta && mes < 36 ) mes = addE + mulE ;
  ⇒* mientras ( ! meta && mes < 36 ) mes = mes + mulE ;
  ⇒* mientras ( ! meta && mes < 36 ) mes = mes + 1 ;
```

**3.** `para i desde 1 hasta 12 saldo = saldo * tem;`  (desde `forStmt`)
```
forStmt
  ⇒  para i desde expr hasta expr statement
  ⇒* para i desde 1 hasta expr statement
  ⇒* para i desde 1 hasta 12 statement
  ⇒* para i desde 1 hasta 12 saldo = expr ;
  ⇒* para i desde 1 hasta 12 saldo = mulE * unE ;
  ⇒* para i desde 1 hasta 12 saldo = saldo * unE ;
  ⇒* para i desde 1 hasta 12 saldo = saldo * tem ;
```

**4.** `para k desde 1 hasta meses { n = n + 1; }`  (desde `forStmt`)
```
forStmt
  ⇒  para k desde expr hasta expr statement
  ⇒* para k desde 1 hasta expr statement
  ⇒* para k desde 1 hasta meses statement
  ⇒* para k desde 1 hasta meses { stmtList }
  ⇒  para k desde 1 hasta meses { statement stmtList }
  ⇒* para k desde 1 hasta meses { n = expr ; stmtList }
  ⇒* para k desde 1 hasta meses { n = addE + mulE ; stmtList }
  ⇒* para k desde 1 hasta meses { n = n + mulE ; stmtList }
  ⇒* para k desde 1 hasta meses { n = n + 1 ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + 1 ; }
```

## Préstamos y reportes

**1.** `prestamo p { monto: 1000 PEN; tea: 10%; plazo: 12; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p { monto : 1000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : expr ; extras }
  ⇒* prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : 12 ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : 12 ; }
```

**2.** `mostrar "Cuota:", cuota(auto);`  (desde `printStmt`)
```
printStmt
  ⇒  mostrar expr exprTail ;
  ⇒* mostrar "Cuota:" exprTail ;
  ⇒  mostrar "Cuota:" , expr exprTail ;
  ⇒* mostrar "Cuota:" , cuota ( auto ) exprTail ;
  ⇒  mostrar "Cuota:" , cuota ( auto ) ;
```

**3.** `cronograma auto;`  (desde `scheduleStmt`)
```
scheduleStmt
  ⇒  cronograma auto ;
```

**4.** `mostrar interesTotal(auto);`  (desde `printStmt`)
```
printStmt
  ⇒  mostrar expr exprTail ;
  ⇒* mostrar interesTotal ( auto ) exprTail ;
  ⇒  mostrar interesTotal ( auto ) ;
```

## Declaración de funciones (Hito 2)

**1.** `funcion doble(num n): num { retornar n * 2; }`  (desde `funcDecl`)
```
funcDecl
  ⇒  funcion doble ( params ) : tipo block
  ⇒  funcion doble ( param paramTail ) : tipo block
  ⇒  funcion doble ( tipo ID paramTail ) : tipo block
  ⇒  funcion doble ( num n paramTail ) : tipo block
  ⇒  funcion doble ( num n ) : tipo block
  ⇒  funcion doble ( num n ) : num block
  ⇒  funcion doble ( num n ) : num { stmtList }
  ⇒  funcion doble ( num n ) : num { statement stmtList }
  ⇒* funcion doble ( num n ) : num { retornar expr ; stmtList }
  ⇒* funcion doble ( num n ) : num { retornar mulE * unE ; stmtList }
  ⇒* funcion doble ( num n ) : num { retornar n * unE ; stmtList }
  ⇒* funcion doble ( num n ) : num { retornar n * 2 ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar n * 2 ; }
```

**2.** `funcion r5(): tasa { retornar 1.5%; }`  (desde `funcDecl`)
```
funcDecl
  ⇒  funcion r5 ( params ) : tipo block
  ⇒  funcion r5 ( ) : tipo block
  ⇒  funcion r5 ( ) : tasa block
  ⇒  funcion r5 ( ) : tasa { stmtList }
  ⇒  funcion r5 ( ) : tasa { statement stmtList }
  ⇒* funcion r5 ( ) : tasa { retornar expr ; stmtList }
  ⇒* funcion r5 ( ) : tasa { retornar 1.5% ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar 1.5% ; }
```

**3.** `funcion conIgv(dinero[PEN] m): dinero[PEN] { retornar m + m * 18%; }`  (desde `funcDecl`)
```
funcDecl
  ⇒  funcion conIgv ( params ) : tipo block
  ⇒  funcion conIgv ( param paramTail ) : tipo block
  ⇒  funcion conIgv ( tipo ID paramTail ) : tipo block
  ⇒  funcion conIgv ( dinero moneda ID paramTail ) : tipo block
  ⇒  funcion conIgv ( dinero [ PEN ] m paramTail ) : tipo block
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : tipo block
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero moneda block
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] block
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { statement stmtList }
  ⇒* funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar expr ; stmtList }
  ⇒* funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar addE + mulE ; stmtList }
  ⇒* funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + mulE * unE ; stmtList }
  ⇒* funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * unE ; stmtList }
  ⇒* funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * 18% ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * 18% ; }
```

**4.** `funcion suma(num a, num b): num { retornar a + b; }`  (desde `funcDecl`)
```
funcDecl
  ⇒  funcion suma ( params ) : tipo block
  ⇒  funcion suma ( param paramTail ) : tipo block
  ⇒  funcion suma ( tipo ID paramTail ) : tipo block
  ⇒  funcion suma ( num a paramTail ) : tipo block
  ⇒  funcion suma ( num a , param paramTail ) : tipo block
  ⇒  funcion suma ( num a , tipo ID paramTail ) : tipo block
  ⇒  funcion suma ( num a , num b paramTail ) : tipo block
  ⇒  funcion suma ( num a , num b ) : tipo block
  ⇒  funcion suma ( num a , num b ) : num block
  ⇒  funcion suma ( num a , num b ) : num { stmtList }
  ⇒  funcion suma ( num a , num b ) : num { statement stmtList }
  ⇒* funcion suma ( num a , num b ) : num { retornar expr ; stmtList }
  ⇒* funcion suma ( num a , num b ) : num { retornar addE + mulE ; stmtList }
  ⇒* funcion suma ( num a , num b ) : num { retornar a + mulE ; stmtList }
  ⇒* funcion suma ( num a , num b ) : num { retornar a + b ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + b ; }
```

## Retornar (Hito 2)

**1.** `retornar x;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒* retornar x ;
```

**2.** `retornar x * x + 1;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒* retornar addE + mulE ;
  ⇒* retornar mulE * unE + mulE ;
  ⇒* retornar x * unE + mulE ;
  ⇒* retornar x * x + mulE ;
  ⇒* retornar x * x + 1 ;
```

**3.** `retornar c > 1500 PEN;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒* retornar relE > addE ;
  ⇒* retornar c > addE ;
  ⇒* retornar c > 1500 PEN ;
```

**4.** `retornar convertir(c, PEN, 3.75);`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒* retornar convertir ( expr , CURRENCY , expr ) ;
  ⇒* retornar convertir ( c , PEN , expr ) ;
  ⇒* retornar convertir ( c , PEN , 3.75 ) ;
```

## Llamadas a funciones (Hito 2)

**1.** `doble(meses)`  (desde `expr`)
```
expr
  ⇒* doble ( args )
  ⇒  doble ( expr argTail )
  ⇒* doble ( meses argTail )
  ⇒  doble ( meses )
```

**2.** `doble(meses) + 1`  (desde `expr`)
```
expr
  ⇒* addE + mulE
  ⇒* doble ( args ) + mulE
  ⇒  doble ( expr argTail ) + mulE
  ⇒* doble ( meses argTail ) + mulE
  ⇒  doble ( meses ) + mulE
  ⇒* doble ( meses ) + 1
```

**3.** `margen(ingreso, 1200 PEN)`  (desde `expr`)
```
expr
  ⇒* margen ( args )
  ⇒  margen ( expr argTail )
  ⇒* margen ( ingreso argTail )
  ⇒  margen ( ingreso , expr argTail )
  ⇒* margen ( ingreso , 1200 PEN argTail )
  ⇒  margen ( ingreso , 1200 PEN )
```

**4.** `r5()`  (desde `expr`)
```
expr
  ⇒* r5 ( args )
  ⇒  r5 ( )
```

## Préstamo con costos (Hito 2)

**1.** `prestamo p1 { monto: 10000 PEN; tea: 20%; plazo: 12; comision: 10 PEN; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p1 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p1 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒* prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : expr ; extras }
  ⇒* prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; }
```

**2.** `prestamo p2 { monto: 10000 PEN; tea: 20%; plazo: 12; seguro: 0.08%; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p2 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p2 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒* prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : expr ; extras }
  ⇒* prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : 0.08% ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : 0.08% ; }
```

**3.** `prestamo p3 { monto: 10000 PEN; tea: 20%; plazo: 12; comision: 10 PEN; seguro: 0.08%; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p3 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p3 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒* prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : expr ; extras }
  ⇒* prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extra extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : expr ; extras }
  ⇒* prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : 0.08% ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : 0.08% ; }
```

**4.** `prestamo p4 { monto: 5000 USD; tea: 15%; plazo: 24; seguro: 0.05%; comision: 3 USD; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p4 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p4 { monto : 5000 USD ; tea : expr ; plazo : expr ; extras }
  ⇒* prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : expr ; extras }
  ⇒* prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; extra extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : expr ; extras }
  ⇒* prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; extra extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : expr ; extras }
  ⇒* prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : 3 USD ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : 3 USD ; }
```

## Funciones del dominio (Hito 2)

**1.** `tcea(p3)`  (desde `expr`)
```
expr
  ⇒* tcea ( p3 )
```

**2.** `tasaMensual(auto)`  (desde `expr`)
```
expr
  ⇒* tasaMensual ( auto )
```

**3.** `tcea(p3) > tasaMensual(p3)`  (desde `expr`)
```
expr
  ⇒* relE > addE
  ⇒* tcea ( p3 ) > addE
  ⇒* tcea ( p3 ) > tasaMensual ( p3 )
```

**4.** `capitalizar(1000 PEN, 1%, 12)`  (desde `expr`)
```
expr
  ⇒* capitalizar ( expr , expr , expr )
  ⇒* capitalizar ( 1000 PEN , expr , expr )
  ⇒* capitalizar ( 1000 PEN , 1% , expr )
  ⇒* capitalizar ( 1000 PEN , 1% , 12 )
```
