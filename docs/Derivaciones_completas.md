
## Declaraciones

**1.** `num meses = 12;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  num meses init ;
  ⇒  num meses = expr ;
  ⇒  num meses = andE ;
  ⇒  num meses = eqE ;
  ⇒  num meses = relE ;
  ⇒  num meses = addE ;
  ⇒  num meses = mulE ;
  ⇒  num meses = unE ;
  ⇒  num meses = prim ;
  ⇒  num meses = 12 ;
```

**2.** `dinero saldo = 15000 PEN;`  (desde `declaration`)
```
declaration
  ⇒  tipo ID init ;
  ⇒  dinero moneda ID init ;
  ⇒  dinero saldo init ;
  ⇒  dinero saldo = expr ;
  ⇒  dinero saldo = andE ;
  ⇒  dinero saldo = eqE ;
  ⇒  dinero saldo = relE ;
  ⇒  dinero saldo = addE ;
  ⇒  dinero saldo = mulE ;
  ⇒  dinero saldo = unE ;
  ⇒  dinero saldo = prim ;
  ⇒  dinero saldo = 15000 PEN ;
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
  ⇒  bool meta = andE ;
  ⇒  bool meta = eqE ;
  ⇒  bool meta = relE ;
  ⇒  bool meta = addE ;
  ⇒  bool meta = mulE ;
  ⇒  bool meta = unE ;
  ⇒  bool meta = prim ;
  ⇒  bool meta = falso ;
```

## Asignaciones

**1.** `meses = meses + 1;`  (desde `assignment`)
```
assignment
  ⇒  meses = expr ;
  ⇒  meses = andE ;
  ⇒  meses = eqE ;
  ⇒  meses = relE ;
  ⇒  meses = addE ;
  ⇒  meses = addE + mulE ;
  ⇒  meses = mulE + mulE ;
  ⇒  meses = unE + mulE ;
  ⇒  meses = prim + mulE ;
  ⇒  meses = meses + mulE ;
  ⇒  meses = meses + unE ;
  ⇒  meses = meses + prim ;
  ⇒  meses = meses + 1 ;
```

**2.** `tem = 2%;`  (desde `assignment`)
```
assignment
  ⇒  tem = expr ;
  ⇒  tem = andE ;
  ⇒  tem = eqE ;
  ⇒  tem = relE ;
  ⇒  tem = addE ;
  ⇒  tem = mulE ;
  ⇒  tem = unE ;
  ⇒  tem = prim ;
  ⇒  tem = 2% ;
```

**3.** `meta = verdadero;`  (desde `assignment`)
```
assignment
  ⇒  meta = expr ;
  ⇒  meta = andE ;
  ⇒  meta = eqE ;
  ⇒  meta = relE ;
  ⇒  meta = addE ;
  ⇒  meta = mulE ;
  ⇒  meta = unE ;
  ⇒  meta = prim ;
  ⇒  meta = verdadero ;
```

**4.** `ahorro = 0 USD;`  (desde `assignment`)
```
assignment
  ⇒  ahorro = expr ;
  ⇒  ahorro = andE ;
  ⇒  ahorro = eqE ;
  ⇒  ahorro = relE ;
  ⇒  ahorro = addE ;
  ⇒  ahorro = mulE ;
  ⇒  ahorro = unE ;
  ⇒  ahorro = prim ;
  ⇒  ahorro = 0 USD ;
```

## Expresiones

**1.** `saldo * tem`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  mulE * unE
  ⇒  unE * unE
  ⇒  prim * unE
  ⇒  saldo * unE
  ⇒  saldo * prim
  ⇒  saldo * tem
```

**2.** `(a + b) / 2`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  mulE / unE
  ⇒  unE / unE
  ⇒  prim / unE
  ⇒  ( expr ) / unE
  ⇒  ( andE ) / unE
  ⇒  ( eqE ) / unE
  ⇒  ( relE ) / unE
  ⇒  ( addE ) / unE
  ⇒  ( addE + mulE ) / unE
  ⇒  ( mulE + mulE ) / unE
  ⇒  ( unE + mulE ) / unE
  ⇒  ( prim + mulE ) / unE
  ⇒  ( a + mulE ) / unE
  ⇒  ( a + unE ) / unE
  ⇒  ( a + prim ) / unE
  ⇒  ( a + b ) / unE
  ⇒  ( a + b ) / prim
  ⇒  ( a + b ) / 2
```

**3.** `a > 1000 PEN && mes < 36`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  andE && eqE
  ⇒  eqE && eqE
  ⇒  relE && eqE
  ⇒  relE > addE && eqE
  ⇒  addE > addE && eqE
  ⇒  mulE > addE && eqE
  ⇒  unE > addE && eqE
  ⇒  prim > addE && eqE
  ⇒  a > addE && eqE
  ⇒  a > mulE && eqE
  ⇒  a > unE && eqE
  ⇒  a > prim && eqE
  ⇒  a > 1000 PEN && eqE
  ⇒  a > 1000 PEN && relE
  ⇒  a > 1000 PEN && relE < addE
  ⇒  a > 1000 PEN && addE < addE
  ⇒  a > 1000 PEN && mulE < addE
  ⇒  a > 1000 PEN && unE < addE
  ⇒  a > 1000 PEN && prim < addE
  ⇒  a > 1000 PEN && mes < addE
  ⇒  a > 1000 PEN && mes < mulE
  ⇒  a > 1000 PEN && mes < unE
  ⇒  a > 1000 PEN && mes < prim
  ⇒  a > 1000 PEN && mes < 36
```

**4.** `convertir(saldo, USD, 3.75)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  convertir ( expr , CURRENCY , expr )
  ⇒  convertir ( andE , CURRENCY , expr )
  ⇒  convertir ( eqE , CURRENCY , expr )
  ⇒  convertir ( relE , CURRENCY , expr )
  ⇒  convertir ( addE , CURRENCY , expr )
  ⇒  convertir ( mulE , CURRENCY , expr )
  ⇒  convertir ( unE , CURRENCY , expr )
  ⇒  convertir ( prim , CURRENCY , expr )
  ⇒  convertir ( saldo , USD , expr )
  ⇒  convertir ( saldo , USD , andE )
  ⇒  convertir ( saldo , USD , eqE )
  ⇒  convertir ( saldo , USD , relE )
  ⇒  convertir ( saldo , USD , addE )
  ⇒  convertir ( saldo , USD , mulE )
  ⇒  convertir ( saldo , USD , unE )
  ⇒  convertir ( saldo , USD , prim )
  ⇒  convertir ( saldo , USD , 3.75 )
```

## Sentencias selectivas

**1.** `si (meta) mostrar "ok";`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒  si ( andE ) statement elsePart
  ⇒  si ( eqE ) statement elsePart
  ⇒  si ( relE ) statement elsePart
  ⇒  si ( addE ) statement elsePart
  ⇒  si ( mulE ) statement elsePart
  ⇒  si ( unE ) statement elsePart
  ⇒  si ( prim ) statement elsePart
  ⇒  si ( meta ) statement elsePart
  ⇒  si ( meta ) printStmt elsePart
  ⇒  si ( meta ) mostrar expr exprTail ; elsePart
  ⇒  si ( meta ) mostrar andE exprTail ; elsePart
  ⇒  si ( meta ) mostrar eqE exprTail ; elsePart
  ⇒  si ( meta ) mostrar relE exprTail ; elsePart
  ⇒  si ( meta ) mostrar addE exprTail ; elsePart
  ⇒  si ( meta ) mostrar mulE exprTail ; elsePart
  ⇒  si ( meta ) mostrar unE exprTail ; elsePart
  ⇒  si ( meta ) mostrar prim exprTail ; elsePart
  ⇒  si ( meta ) mostrar "ok" exprTail ; elsePart
  ⇒  si ( meta ) mostrar "ok" ; elsePart
  ⇒  si ( meta ) mostrar "ok" ;
```

**2.** `si (a == b) n = 1; sino n = 2;`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒  si ( andE ) statement elsePart
  ⇒  si ( eqE ) statement elsePart
  ⇒  si ( eqE == relE ) statement elsePart
  ⇒  si ( relE == relE ) statement elsePart
  ⇒  si ( addE == relE ) statement elsePart
  ⇒  si ( mulE == relE ) statement elsePart
  ⇒  si ( unE == relE ) statement elsePart
  ⇒  si ( prim == relE ) statement elsePart
  ⇒  si ( a == relE ) statement elsePart
  ⇒  si ( a == addE ) statement elsePart
  ⇒  si ( a == mulE ) statement elsePart
  ⇒  si ( a == unE ) statement elsePart
  ⇒  si ( a == prim ) statement elsePart
  ⇒  si ( a == b ) statement elsePart
  ⇒  si ( a == b ) assignment elsePart
  ⇒  si ( a == b ) n = expr ; elsePart
  ⇒  si ( a == b ) n = andE ; elsePart
  ⇒  si ( a == b ) n = eqE ; elsePart
  ⇒  si ( a == b ) n = relE ; elsePart
  ⇒  si ( a == b ) n = addE ; elsePart
  ⇒  si ( a == b ) n = mulE ; elsePart
  ⇒  si ( a == b ) n = unE ; elsePart
  ⇒  si ( a == b ) n = prim ; elsePart
  ⇒  si ( a == b ) n = 1 ; elsePart
  ⇒  si ( a == b ) n = 1 ; sino statement
  ⇒  si ( a == b ) n = 1 ; sino assignment
  ⇒  si ( a == b ) n = 1 ; sino n = expr ;
  ⇒  si ( a == b ) n = 1 ; sino n = andE ;
  ⇒  si ( a == b ) n = 1 ; sino n = eqE ;
  ⇒  si ( a == b ) n = 1 ; sino n = relE ;
  ⇒  si ( a == b ) n = 1 ; sino n = addE ;
  ⇒  si ( a == b ) n = 1 ; sino n = mulE ;
  ⇒  si ( a == b ) n = 1 ; sino n = unE ;
  ⇒  si ( a == b ) n = 1 ; sino n = prim ;
  ⇒  si ( a == b ) n = 1 ; sino n = 2 ;
```

**3.** `si (saldo > 0 PEN) { mostrar "ok"; }`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒  si ( andE ) statement elsePart
  ⇒  si ( eqE ) statement elsePart
  ⇒  si ( relE ) statement elsePart
  ⇒  si ( relE > addE ) statement elsePart
  ⇒  si ( addE > addE ) statement elsePart
  ⇒  si ( mulE > addE ) statement elsePart
  ⇒  si ( unE > addE ) statement elsePart
  ⇒  si ( prim > addE ) statement elsePart
  ⇒  si ( saldo > addE ) statement elsePart
  ⇒  si ( saldo > mulE ) statement elsePart
  ⇒  si ( saldo > unE ) statement elsePart
  ⇒  si ( saldo > prim ) statement elsePart
  ⇒  si ( saldo > 0 PEN ) statement elsePart
  ⇒  si ( saldo > 0 PEN ) block elsePart
  ⇒  si ( saldo > 0 PEN ) { stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { statement stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { printStmt stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar expr exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar andE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar eqE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar relE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar addE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar mulE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar unE exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar prim exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" exprTail ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; stmtList } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; } elsePart
  ⇒  si ( saldo > 0 PEN ) { mostrar "ok" ; }
```

**4.** `si (meta) n = 1; sino si (a > b) n = 2;`  (desde `ifStmt`)
```
ifStmt
  ⇒  si ( expr ) statement elsePart
  ⇒  si ( andE ) statement elsePart
  ⇒  si ( eqE ) statement elsePart
  ⇒  si ( relE ) statement elsePart
  ⇒  si ( addE ) statement elsePart
  ⇒  si ( mulE ) statement elsePart
  ⇒  si ( unE ) statement elsePart
  ⇒  si ( prim ) statement elsePart
  ⇒  si ( meta ) statement elsePart
  ⇒  si ( meta ) assignment elsePart
  ⇒  si ( meta ) n = expr ; elsePart
  ⇒  si ( meta ) n = andE ; elsePart
  ⇒  si ( meta ) n = eqE ; elsePart
  ⇒  si ( meta ) n = relE ; elsePart
  ⇒  si ( meta ) n = addE ; elsePart
  ⇒  si ( meta ) n = mulE ; elsePart
  ⇒  si ( meta ) n = unE ; elsePart
  ⇒  si ( meta ) n = prim ; elsePart
  ⇒  si ( meta ) n = 1 ; elsePart
  ⇒  si ( meta ) n = 1 ; sino statement
  ⇒  si ( meta ) n = 1 ; sino ifStmt
  ⇒  si ( meta ) n = 1 ; sino si ( expr ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( andE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( eqE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( relE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( relE > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( addE > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( mulE > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( unE > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( prim > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > addE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > mulE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > unE ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > prim ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) statement elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) assignment elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = expr ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = andE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = eqE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = relE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = addE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = mulE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = unE ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = prim ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = 2 ; elsePart
  ⇒  si ( meta ) n = 1 ; sino si ( a > b ) n = 2 ;
```

## Sentencias iterativas

**1.** `mientras (saldo > 0 PEN) saldo = saldo - cuota1;`  (desde `whileStmt`)
```
whileStmt
  ⇒  mientras ( expr ) statement
  ⇒  mientras ( andE ) statement
  ⇒  mientras ( eqE ) statement
  ⇒  mientras ( relE ) statement
  ⇒  mientras ( relE > addE ) statement
  ⇒  mientras ( addE > addE ) statement
  ⇒  mientras ( mulE > addE ) statement
  ⇒  mientras ( unE > addE ) statement
  ⇒  mientras ( prim > addE ) statement
  ⇒  mientras ( saldo > addE ) statement
  ⇒  mientras ( saldo > mulE ) statement
  ⇒  mientras ( saldo > unE ) statement
  ⇒  mientras ( saldo > prim ) statement
  ⇒  mientras ( saldo > 0 PEN ) statement
  ⇒  mientras ( saldo > 0 PEN ) assignment
  ⇒  mientras ( saldo > 0 PEN ) saldo = expr ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = andE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = eqE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = relE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = addE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = addE - mulE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = mulE - mulE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = unE - mulE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = prim - mulE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = saldo - mulE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = saldo - unE ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = saldo - prim ;
  ⇒  mientras ( saldo > 0 PEN ) saldo = saldo - cuota1 ;
```

**2.** `mientras (!meta && mes < 36) mes = mes + 1;`  (desde `whileStmt`)
```
whileStmt
  ⇒  mientras ( expr ) statement
  ⇒  mientras ( andE ) statement
  ⇒  mientras ( andE && eqE ) statement
  ⇒  mientras ( eqE && eqE ) statement
  ⇒  mientras ( relE && eqE ) statement
  ⇒  mientras ( addE && eqE ) statement
  ⇒  mientras ( mulE && eqE ) statement
  ⇒  mientras ( unE && eqE ) statement
  ⇒  mientras ( ! unE && eqE ) statement
  ⇒  mientras ( ! prim && eqE ) statement
  ⇒  mientras ( ! meta && eqE ) statement
  ⇒  mientras ( ! meta && relE ) statement
  ⇒  mientras ( ! meta && relE < addE ) statement
  ⇒  mientras ( ! meta && addE < addE ) statement
  ⇒  mientras ( ! meta && mulE < addE ) statement
  ⇒  mientras ( ! meta && unE < addE ) statement
  ⇒  mientras ( ! meta && prim < addE ) statement
  ⇒  mientras ( ! meta && mes < addE ) statement
  ⇒  mientras ( ! meta && mes < mulE ) statement
  ⇒  mientras ( ! meta && mes < unE ) statement
  ⇒  mientras ( ! meta && mes < prim ) statement
  ⇒  mientras ( ! meta && mes < 36 ) statement
  ⇒  mientras ( ! meta && mes < 36 ) assignment
  ⇒  mientras ( ! meta && mes < 36 ) mes = expr ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = andE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = eqE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = relE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = addE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = addE + mulE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = mulE + mulE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = unE + mulE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = prim + mulE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = mes + mulE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = mes + unE ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = mes + prim ;
  ⇒  mientras ( ! meta && mes < 36 ) mes = mes + 1 ;
```

**3.** `para i desde 1 hasta 12 saldo = saldo * tem;`  (desde `forStmt`)
```
forStmt
  ⇒  para i desde expr hasta expr statement
  ⇒  para i desde andE hasta expr statement
  ⇒  para i desde eqE hasta expr statement
  ⇒  para i desde relE hasta expr statement
  ⇒  para i desde addE hasta expr statement
  ⇒  para i desde mulE hasta expr statement
  ⇒  para i desde unE hasta expr statement
  ⇒  para i desde prim hasta expr statement
  ⇒  para i desde 1 hasta expr statement
  ⇒  para i desde 1 hasta andE statement
  ⇒  para i desde 1 hasta eqE statement
  ⇒  para i desde 1 hasta relE statement
  ⇒  para i desde 1 hasta addE statement
  ⇒  para i desde 1 hasta mulE statement
  ⇒  para i desde 1 hasta unE statement
  ⇒  para i desde 1 hasta prim statement
  ⇒  para i desde 1 hasta 12 statement
  ⇒  para i desde 1 hasta 12 assignment
  ⇒  para i desde 1 hasta 12 saldo = expr ;
  ⇒  para i desde 1 hasta 12 saldo = andE ;
  ⇒  para i desde 1 hasta 12 saldo = eqE ;
  ⇒  para i desde 1 hasta 12 saldo = relE ;
  ⇒  para i desde 1 hasta 12 saldo = addE ;
  ⇒  para i desde 1 hasta 12 saldo = mulE ;
  ⇒  para i desde 1 hasta 12 saldo = mulE * unE ;
  ⇒  para i desde 1 hasta 12 saldo = unE * unE ;
  ⇒  para i desde 1 hasta 12 saldo = prim * unE ;
  ⇒  para i desde 1 hasta 12 saldo = saldo * unE ;
  ⇒  para i desde 1 hasta 12 saldo = saldo * prim ;
  ⇒  para i desde 1 hasta 12 saldo = saldo * tem ;
```

**4.** `para k desde 1 hasta meses { n = n + 1; }`  (desde `forStmt`)
```
forStmt
  ⇒  para k desde expr hasta expr statement
  ⇒  para k desde andE hasta expr statement
  ⇒  para k desde eqE hasta expr statement
  ⇒  para k desde relE hasta expr statement
  ⇒  para k desde addE hasta expr statement
  ⇒  para k desde mulE hasta expr statement
  ⇒  para k desde unE hasta expr statement
  ⇒  para k desde prim hasta expr statement
  ⇒  para k desde 1 hasta expr statement
  ⇒  para k desde 1 hasta andE statement
  ⇒  para k desde 1 hasta eqE statement
  ⇒  para k desde 1 hasta relE statement
  ⇒  para k desde 1 hasta addE statement
  ⇒  para k desde 1 hasta mulE statement
  ⇒  para k desde 1 hasta unE statement
  ⇒  para k desde 1 hasta prim statement
  ⇒  para k desde 1 hasta meses statement
  ⇒  para k desde 1 hasta meses block
  ⇒  para k desde 1 hasta meses { stmtList }
  ⇒  para k desde 1 hasta meses { statement stmtList }
  ⇒  para k desde 1 hasta meses { assignment stmtList }
  ⇒  para k desde 1 hasta meses { n = expr ; stmtList }
  ⇒  para k desde 1 hasta meses { n = andE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = eqE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = relE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = addE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = addE + mulE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = mulE + mulE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = unE + mulE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = prim + mulE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + mulE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + unE ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + prim ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + 1 ; stmtList }
  ⇒  para k desde 1 hasta meses { n = n + 1 ; }
```

## Préstamos y reportes

**1.** `prestamo p { monto: 1000 PEN; tea: 10%; plazo: 12; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : andE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : eqE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : relE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : addE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : mulE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : unE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : prim ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : andE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : eqE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : relE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : addE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : mulE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : unE ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : prim ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : expr ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : andE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : eqE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : relE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : addE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : mulE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : unE ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : prim ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : 12 ; extras }
  ⇒  prestamo p { monto : 1000 PEN ; tea : 10% ; plazo : 12 ; }
```

**2.** `mostrar "Cuota:", cuota(auto);`  (desde `printStmt`)
```
printStmt
  ⇒  mostrar expr exprTail ;
  ⇒  mostrar andE exprTail ;
  ⇒  mostrar eqE exprTail ;
  ⇒  mostrar relE exprTail ;
  ⇒  mostrar addE exprTail ;
  ⇒  mostrar mulE exprTail ;
  ⇒  mostrar unE exprTail ;
  ⇒  mostrar prim exprTail ;
  ⇒  mostrar "Cuota:" exprTail ;
  ⇒  mostrar "Cuota:" , expr exprTail ;
  ⇒  mostrar "Cuota:" , andE exprTail ;
  ⇒  mostrar "Cuota:" , eqE exprTail ;
  ⇒  mostrar "Cuota:" , relE exprTail ;
  ⇒  mostrar "Cuota:" , addE exprTail ;
  ⇒  mostrar "Cuota:" , mulE exprTail ;
  ⇒  mostrar "Cuota:" , unE exprTail ;
  ⇒  mostrar "Cuota:" , prim exprTail ;
  ⇒  mostrar "Cuota:" , cuota ( auto ) exprTail ;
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
  ⇒  mostrar andE exprTail ;
  ⇒  mostrar eqE exprTail ;
  ⇒  mostrar relE exprTail ;
  ⇒  mostrar addE exprTail ;
  ⇒  mostrar mulE exprTail ;
  ⇒  mostrar unE exprTail ;
  ⇒  mostrar prim exprTail ;
  ⇒  mostrar interesTotal ( auto ) exprTail ;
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
  ⇒  funcion doble ( num n ) : num { returnStmt stmtList }
  ⇒  funcion doble ( num n ) : num { retornar expr ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar andE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar eqE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar relE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar addE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar mulE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar mulE * unE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar unE * unE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar prim * unE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar n * unE ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar n * prim ; stmtList }
  ⇒  funcion doble ( num n ) : num { retornar n * 2 ; stmtList }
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
  ⇒  funcion r5 ( ) : tasa { returnStmt stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar expr ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar andE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar eqE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar relE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar addE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar mulE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar unE ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar prim ; stmtList }
  ⇒  funcion r5 ( ) : tasa { retornar 1.5% ; stmtList }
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
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { returnStmt stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar expr ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar andE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar eqE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar relE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar addE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar addE + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar mulE + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar unE + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar prim + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + mulE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + mulE * unE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + unE * unE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + prim * unE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * unE ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * prim ; stmtList }
  ⇒  funcion conIgv ( dinero [ PEN ] m ) : dinero [ PEN ] { retornar m + m * 18% ; stmtList }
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
  ⇒  funcion suma ( num a , num b ) : num { returnStmt stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar expr ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar andE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar eqE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar relE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar addE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar addE + mulE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar mulE + mulE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar unE + mulE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar prim + mulE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + mulE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + unE ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + prim ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + b ; stmtList }
  ⇒  funcion suma ( num a , num b ) : num { retornar a + b ; }
```

## Retornar (Hito 2)

**1.** `retornar x;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒  retornar andE ;
  ⇒  retornar eqE ;
  ⇒  retornar relE ;
  ⇒  retornar addE ;
  ⇒  retornar mulE ;
  ⇒  retornar unE ;
  ⇒  retornar prim ;
  ⇒  retornar x ;
```

**2.** `retornar x * x + 1;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒  retornar andE ;
  ⇒  retornar eqE ;
  ⇒  retornar relE ;
  ⇒  retornar addE ;
  ⇒  retornar addE + mulE ;
  ⇒  retornar mulE + mulE ;
  ⇒  retornar mulE * unE + mulE ;
  ⇒  retornar unE * unE + mulE ;
  ⇒  retornar prim * unE + mulE ;
  ⇒  retornar x * unE + mulE ;
  ⇒  retornar x * prim + mulE ;
  ⇒  retornar x * x + mulE ;
  ⇒  retornar x * x + unE ;
  ⇒  retornar x * x + prim ;
  ⇒  retornar x * x + 1 ;
```

**3.** `retornar c > 1500 PEN;`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒  retornar andE ;
  ⇒  retornar eqE ;
  ⇒  retornar relE ;
  ⇒  retornar relE > addE ;
  ⇒  retornar addE > addE ;
  ⇒  retornar mulE > addE ;
  ⇒  retornar unE > addE ;
  ⇒  retornar prim > addE ;
  ⇒  retornar c > addE ;
  ⇒  retornar c > mulE ;
  ⇒  retornar c > unE ;
  ⇒  retornar c > prim ;
  ⇒  retornar c > 1500 PEN ;
```

**4.** `retornar convertir(c, PEN, 3.75);`  (desde `returnStmt`)
```
returnStmt
  ⇒  retornar expr ;
  ⇒  retornar andE ;
  ⇒  retornar eqE ;
  ⇒  retornar relE ;
  ⇒  retornar addE ;
  ⇒  retornar mulE ;
  ⇒  retornar unE ;
  ⇒  retornar prim ;
  ⇒  retornar convertir ( expr , CURRENCY , expr ) ;
  ⇒  retornar convertir ( andE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( eqE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( relE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( addE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( mulE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( unE , CURRENCY , expr ) ;
  ⇒  retornar convertir ( prim , CURRENCY , expr ) ;
  ⇒  retornar convertir ( c , PEN , expr ) ;
  ⇒  retornar convertir ( c , PEN , andE ) ;
  ⇒  retornar convertir ( c , PEN , eqE ) ;
  ⇒  retornar convertir ( c , PEN , relE ) ;
  ⇒  retornar convertir ( c , PEN , addE ) ;
  ⇒  retornar convertir ( c , PEN , mulE ) ;
  ⇒  retornar convertir ( c , PEN , unE ) ;
  ⇒  retornar convertir ( c , PEN , prim ) ;
  ⇒  retornar convertir ( c , PEN , 3.75 ) ;
```

## Llamadas a funciones (Hito 2)

**1.** `doble(meses)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  doble ( args )
  ⇒  doble ( expr argTail )
  ⇒  doble ( andE argTail )
  ⇒  doble ( eqE argTail )
  ⇒  doble ( relE argTail )
  ⇒  doble ( addE argTail )
  ⇒  doble ( mulE argTail )
  ⇒  doble ( unE argTail )
  ⇒  doble ( prim argTail )
  ⇒  doble ( meses argTail )
  ⇒  doble ( meses )
```

**2.** `doble(meses) + 1`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  addE + mulE
  ⇒  mulE + mulE
  ⇒  unE + mulE
  ⇒  prim + mulE
  ⇒  doble ( args ) + mulE
  ⇒  doble ( expr argTail ) + mulE
  ⇒  doble ( andE argTail ) + mulE
  ⇒  doble ( eqE argTail ) + mulE
  ⇒  doble ( relE argTail ) + mulE
  ⇒  doble ( addE argTail ) + mulE
  ⇒  doble ( mulE argTail ) + mulE
  ⇒  doble ( unE argTail ) + mulE
  ⇒  doble ( prim argTail ) + mulE
  ⇒  doble ( meses argTail ) + mulE
  ⇒  doble ( meses ) + mulE
  ⇒  doble ( meses ) + unE
  ⇒  doble ( meses ) + prim
  ⇒  doble ( meses ) + 1
```

**3.** `margen(ingreso, 1200 PEN)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  margen ( args )
  ⇒  margen ( expr argTail )
  ⇒  margen ( andE argTail )
  ⇒  margen ( eqE argTail )
  ⇒  margen ( relE argTail )
  ⇒  margen ( addE argTail )
  ⇒  margen ( mulE argTail )
  ⇒  margen ( unE argTail )
  ⇒  margen ( prim argTail )
  ⇒  margen ( ingreso argTail )
  ⇒  margen ( ingreso , expr argTail )
  ⇒  margen ( ingreso , andE argTail )
  ⇒  margen ( ingreso , eqE argTail )
  ⇒  margen ( ingreso , relE argTail )
  ⇒  margen ( ingreso , addE argTail )
  ⇒  margen ( ingreso , mulE argTail )
  ⇒  margen ( ingreso , unE argTail )
  ⇒  margen ( ingreso , prim argTail )
  ⇒  margen ( ingreso , 1200 PEN argTail )
  ⇒  margen ( ingreso , 1200 PEN )
```

**4.** `r5()`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  r5 ( args )
  ⇒  r5 ( )
```

## Préstamo con costos (Hito 2)

**1.** `prestamo p1 { monto: 10000 PEN; tea: 20%; plazo: 12; comision: 10 PEN; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p1 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : andE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : eqE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : relE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : addE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : mulE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : unE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : prim ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : andE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : eqE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : relE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : addE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : mulE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : unE ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : prim ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : andE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : eqE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : relE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : addE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : mulE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : unE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : prim ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : expr ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : andE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : eqE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : relE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : addE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : mulE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : unE ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : prim ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extras }
  ⇒  prestamo p1 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; }
```

**2.** `prestamo p2 { monto: 10000 PEN; tea: 20%; plazo: 12; seguro: 0.08%; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p2 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : andE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : eqE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : relE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : addE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : mulE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : unE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : prim ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : andE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : eqE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : relE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : addE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : mulE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : unE ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : prim ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : andE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : eqE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : relE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : addE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : mulE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : unE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : prim ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : expr ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : andE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : eqE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : relE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : addE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : mulE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : unE ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : prim ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : 0.08% ; extras }
  ⇒  prestamo p2 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; seguro : 0.08% ; }
```

**3.** `prestamo p3 { monto: 10000 PEN; tea: 20%; plazo: 12; comision: 10 PEN; seguro: 0.08%; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p3 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : andE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : eqE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : relE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : addE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : mulE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : unE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : prim ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : andE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : eqE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : relE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : addE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : mulE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : unE ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : prim ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : andE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : eqE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : relE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : addE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : mulE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : unE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : prim ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; extra extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : andE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : eqE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : relE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : addE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : mulE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : unE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : prim ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; extra extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : expr ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : andE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : eqE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : relE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : addE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : mulE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : unE ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : prim ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : 0.08% ; extras }
  ⇒  prestamo p3 { monto : 10000 PEN ; tea : 20% ; plazo : 12 ; comision : 10 PEN ; seguro : 0.08% ; }
```

**4.** `prestamo p4 { monto: 5000 USD; tea: 15%; plazo: 24; seguro: 0.05%; comision: 3 USD; }`  (desde `loanDecl`)
```
loanDecl
  ⇒  prestamo p4 { monto : expr ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : andE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : eqE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : relE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : addE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : mulE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : unE ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : prim ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : expr ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : andE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : eqE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : relE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : addE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : mulE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : unE ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : prim ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : andE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : eqE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : relE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : addE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : mulE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : unE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : prim ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; extra extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : andE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : eqE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : relE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : addE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : mulE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : unE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : prim ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; extra extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : expr ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : andE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : eqE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : relE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : addE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : mulE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : unE ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : prim ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : 3 USD ; extras }
  ⇒  prestamo p4 { monto : 5000 USD ; tea : 15% ; plazo : 24 ; seguro : 0.05% ; comision : 3 USD ; }
```

## Funciones del dominio (Hito 2)

**1.** `tcea(p3)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  tcea ( p3 )
```

**2.** `tasaMensual(auto)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  tasaMensual ( auto )
```

**3.** `tcea(p3) > tasaMensual(p3)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  relE > addE
  ⇒  addE > addE
  ⇒  mulE > addE
  ⇒  unE > addE
  ⇒  prim > addE
  ⇒  tcea ( p3 ) > addE
  ⇒  tcea ( p3 ) > mulE
  ⇒  tcea ( p3 ) > unE
  ⇒  tcea ( p3 ) > prim
  ⇒  tcea ( p3 ) > tasaMensual ( p3 )
```

**4.** `capitalizar(1000 PEN, 1%, 12)`  (desde `expr`)
```
expr
  ⇒  andE
  ⇒  eqE
  ⇒  relE
  ⇒  addE
  ⇒  mulE
  ⇒  unE
  ⇒  prim
  ⇒  capitalizar ( expr , expr , expr )
  ⇒  capitalizar ( andE , expr , expr )
  ⇒  capitalizar ( eqE , expr , expr )
  ⇒  capitalizar ( relE , expr , expr )
  ⇒  capitalizar ( addE , expr , expr )
  ⇒  capitalizar ( mulE , expr , expr )
  ⇒  capitalizar ( unE , expr , expr )
  ⇒  capitalizar ( prim , expr , expr )
  ⇒  capitalizar ( 1000 PEN , expr , expr )
  ⇒  capitalizar ( 1000 PEN , andE , expr )
  ⇒  capitalizar ( 1000 PEN , eqE , expr )
  ⇒  capitalizar ( 1000 PEN , relE , expr )
  ⇒  capitalizar ( 1000 PEN , addE , expr )
  ⇒  capitalizar ( 1000 PEN , mulE , expr )
  ⇒  capitalizar ( 1000 PEN , unE , expr )
  ⇒  capitalizar ( 1000 PEN , prim , expr )
  ⇒  capitalizar ( 1000 PEN , 1% , expr )
  ⇒  capitalizar ( 1000 PEN , 1% , andE )
  ⇒  capitalizar ( 1000 PEN , 1% , eqE )
  ⇒  capitalizar ( 1000 PEN , 1% , relE )
  ⇒  capitalizar ( 1000 PEN , 1% , addE )
  ⇒  capitalizar ( 1000 PEN , 1% , mulE )
  ⇒  capitalizar ( 1000 PEN , 1% , unE )
  ⇒  capitalizar ( 1000 PEN , 1% , prim )
  ⇒  capitalizar ( 1000 PEN , 1% , 12 )
```
