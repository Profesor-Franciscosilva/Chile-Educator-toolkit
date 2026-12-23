# Revisión del paquete original 3.2.0 · 23 de diciembre de 2026

Se inspeccionaron la estructura y las reglas de derivación de los ocho módulos. Todos remiten a archivos específicos para ejecutar tareas. Un nombre en el índice solo permite localizar una ficha. Las 152 fichas tienen ruta en su índice. Se contabilizaron aparte ocho anexos. La tabla origen.csv registra coincidencias de encabezados literales, de modo que un cero puede reflejar un formato diferente. Regenerar con python tests/origen.py.

## Decisiones por módulo

- Classroom. Distinguir planificación, comprobación durante la clase y evaluación final.
- Inclusion. Describir barreras observables sin diagnosticar a partir del desempeño.
- Literacy. Mantener la exigencia de razonamiento al simplificar el texto.
- Leadership. Separar un análisis de cobertura de una declaración normativa.
- AI literacy. Descartar detectores de IA como prueba de autoría.
- Global nature. Anclar indagaciones locales en observaciones reales. Evitar atribuciones culturales sin fuentes.
- Historical thinking. Documentar procedencia de testimonios científicos y distinguir adaptación de cita.
- Systems. Mantener los marcos emergentes como opciones y respetar las activaciones explícitas del original.

## Lectura focalizada de las 12 fichas citadas en v0.3

Se contrastaron fragmentos de instrucciones, estructura de salida y limitaciones. La última columna muestra la adaptación local. No se replicaron los ejemplos completos ni se verificó toda la bibliografía.

| Ficha | Riesgo detectado al trasladarla | Decisión |
|---|---|---|
| competency-unpacker | Confundir criterios propuestos con indicadores ministeriales | Separar desempeño, contenido y condición. Rotular criterio docente. |
| backwards-design-unit-planner | El esquema de unidad deja tiempos abiertos | Distribuir evidencia y minutos por sesión EPA. |
| assessment-validity-checker | Inferir dominio individual por un producto grupal | Añadir contraste individual sobre la misma relación científica. |
| checking-for-understanding-protocol-designer | Acierto inmediato interpretado como retención | Volver a preguntar con un contexto diferente en la sesión siguiente. |
| cognitive-load-analyser | Inferir una capacidad fija de memoria | Observar dónde se pierde el estudiante y retirar ayudas cuando pueda explicar. |
| criterion-referenced-rubric-generator | Puntuar con adjetivos sin diferencias observables | Distinguir identificación, relación y justificación. |
| feedback-quality-analyser | Atribuir errores sin ver respuestas | Vincular cada comentario con evidencia disponible y dar tiempo para corregir. |
| differentiation-adapter | Ajustar solo por etiqueta diagnóstica | Comprobar la barrera y habilitar una vía equivalente. |
| dual-coding-designer | Confundir especificación con recurso producido | Verificar el gráfico final y su explicación accesible. |
| formative-assessment-loop-designer | Presuponer análisis automático continuo | Ofrecer decisión manual del docente con respuestas simultáneas. |
| discipline-specific-critical-thinking-task-designer | Presuponer conocimientos previos | Pedir una predicción explicada antes de interpretar datos. |
| explicit-instruction-sequence-builder | Aplicar una secuencia rígida a toda indagación | Modelar el procedimiento y dejar abierta la interpretación. |

Contraste externo sobre retroalimentación y detección de brechas, [EEF, Feedback](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/feedback). La decisión de usar una segunda respuesta es una aplicación local. Quedan 140 fichas fuera de esta lectura focalizada y ocho anexos sin revisión pedagógica.
