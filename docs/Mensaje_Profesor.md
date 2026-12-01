# Mensaje para pedir el visto bueno del profesor

**Asunto:** Visto bueno de idea de proyecto — [Curso] — Grupo [N]

Estimado profesor [Apellido]:

Nuestro grupo propone **FinLang**, un lenguaje de dominio específico para finanzas personales y préstamos (definir préstamos con monto, TEA y plazo; calcular cuotas e intereses; generar cronogramas; convertir monedas). Sus tipos `dinero[PEN|USD]`, `tasa` y `prestamo` permiten detectar en compilación errores como mezclar monedas sin conversión, tasas negativas o variables no declaradas.

Para el Hito 1 ya tenemos el léxico, la sintaxis y un analizador semántico con 10 errores en ANTLR4. Para la etapa 2 planeamos el cálculo real de cuotas/cronogramas/TCEA y la generación de código con LLVM.

¿Nos podría confirmar si la complejidad es adecuada o qué ajustes sugiere?

Saludos,
[Integrantes]
