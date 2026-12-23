# Registro 0.10.0 · 23 de diciembre de 2026

## Auditoría y decisiones

En 0.9.0 se encontraron ejemplos de saber didáctico, una referencia indirecta a Shulman y fragmentos de Sweller y Mayer en el inventario de antecedentes. Faltaba conectar las diez líneas con decisiones por OA y explicitar el límite de esas adaptaciones. Se mantienen los 15 módulos, las 152 fichas históricas del archivo original y los 131 registros curriculares. Se editaron diez SKILL.md, el coordinador general, el perfil para ChatGPT, las 62 fichas y su representación en el cuaderno. No se creó otra Skill.

La guía identifica las obras, secciones revisadas, condiciones de uso y ejemplos locales. Se revisaron fragmentos relevantes de publicaciones o resúmenes, incluido el resumen de 1985 de Sweller y Cooper y apartados del trabajo de 2019 sobre experiencia y retirada de guía. No es una revisión sistemática. Los estudios originales no evaluaron estos 62 diseños. Se conserva el estado anterior de las preguntas diagnósticas, cinco con antecedentes temáticos específicos indicados y 57 formuladas para explorar. La bibliografía de los diez autores fundamenta la intervención didáctica, sin establecer prevalencias por OA.

Cada fila de revision-62.csv enlaza dos referencias de diseño, una intervención y una transferencia original. Se precisó el caso ficticio de 6.º OA 5 para poder usarlo sin buscar los relatos previos. En 8.º OA 10 se separó corriente en una rama de conectividad en paralelo. La guía incluye cuatro casos redactados para inspección. En 7.º OA 13 se comparó una lectura de datos de 45 minutos con elegir y reservar estados en una secuencia de 90 + 45. Ningún caso simulado se contabiliza como experimento de laboratorio.

## Pruebas realizadas

- tests/casos10.py con el TXT. Continuidad temporal, aritmética de Boyle, dos contrastes eléctricos, presencia de criterios en diez módulos y en el TXT, once métodos, ocho recursos y ocho preguntas de revisión.
- tests/v10.py con el TXT. 62 registros asociados al texto curricular, 62 intervenciones y 62 transferencias diferenciadas, referencias a diez autores, correspondencia entre formatos. Chromium sin conexión, anchos 360 y 1280, detalles abiertos, filtros, ocho solicitudes y copia.
- tests/v08.py con el TXT, tests/verificar.py --web y tests/v06.py. Inventario, ejemplos heredados, taxonomía interna, A+S, explorador anterior y simulación Boyle con y sin WebGL.

Las pruebas comprueban contenido, consistencia y ejecución local. No miden calidad de enseñanza ni cumplimiento autónomo de un modelo remoto. Quedan pendientes dos ensayos independientes de generación con el mismo OA y condiciones distintas, pilotaje con trabajos anónimos, y profundización de antecedentes empíricos específicos de las preguntas de diagnóstico. No se modificaron proyectos instalados.
