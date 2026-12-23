# Revisión 0.7.1 · 23 de diciembre de 2026

La prueba de 6° mostró que una secuencia con relato y Cornell podía dejar la comparación central en una copia. Esta versión hace explícitos el objetivo, el proceso cognitivo, las decisiones del estudiante, las ayudas y el uso de minutos. Se ampliaron diez módulos dentro de los quince existentes. La fórmula del objetivo y los tiempos son opciones del proyecto, sin carácter normativo.

## Qué recuperar del original 3.2.0

El inventario distingue ocho archivos SKILL.md, 152 fichas y ocho anexos. De las 152, doce tienen revisión inicial. Entre las otras 140, la clasificación previa registra 108 para adaptar, 11 para incorporar y 21 en reserva. Clasificación no equivale a implementación íntegra. El índice documenta decisiones anteriores. En Codex busca la ruta de cada ficha en references/indice-152.csv y léela dentro de upstream/educator-toolkit-v3.2.0.zip si necesitas su detalle. La versión de texto integra orientaciones adaptadas y no contiene el ZIP original.

Se revisaron específicamente las fichas siguientes para las decisiones de esta versión.

- lesson-opening-designer. Recuperación breve, conexión con lo que ya sabe el curso y un motivo para investigar. Si no hay aprendizaje previo, empezar con dos explicaciones plausibles.
- explicit-instruction-sequence-builder. Para una destreza en 45 minutos se propone abrir en 5, modelar en 7, practicar juntos en 10, pasar 2 a reorganizarse, resolver en 13 y revisar en 8. Si aún falta el paso crítico, usar 4 de los 13 para un segundo ejemplo y dejar un intento individual más corto. Ajustar por observación. No aplicar a toda indagación.
- checking-for-understanding-protocol-designer. Anticipar una respuesta errónea antes de pasar a trabajo independiente. Recoger señales de todo el grupo y decidir entre modelar de nuevo, dar una pista o transferir. Integrar en la tarea. Un ticket separado requiere encargo.
- project-brief-designer. Acordar duración, producto, destinatario, hitos, revisión y responsabilidad individual. En un bloque doble de 90 más 45, usar la segunda sesión para recuperar la decisión anterior y contrastarla con evidencia nueva.

## Fundamentos consultados

- Loyola University Chicago. Bloom, dominio cognitivo original de 1956. https://www.luc.edu/media/lucedu/clas/Bloom%27s%20Taxonomy_2023.pdf
- Cornell Learning Strategies Center. Preguntar, ocultar las notas, recuperar y reflexionar. https://lsc.cornell.edu/notes.html
- IES, Organizing Instruction and Study to Improve Student Learning. Alternar ejemplos y resolución, recuperar y espaciar. https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf
- EEF, Improving Secondary Science. Explorar concepciones previas. Su uso en básica es una adaptación. https://educationendowmentfoundation.org.uk/news/improving-secondary-science-guidance-report
- PBLWorks, Project Design Elements. Elección, investigación y revisión. https://www.pblworks.org/gold-standard/pbl-project-design
- MINEDUC, programa de Ciencias Naturales 6°, p. 96, y orientaciones sobre evaluación formativa. https://www.curriculumnacional.cl/docente/629/articles-21778_recurso_pdf.pdf y https://www.curriculumnacional.cl/614/articles-344927_recurso_pdf.pdf

## Registro de pruebas y límites

Se ejecutaron origen.py, verificar.py y v07.py con el TXT. Se contrastaron las rutas de las 152 fichas, 8 anexos y 8 módulos originales, los 15 módulos locales y los 131 registros curriculares con el catálogo incrustado. Se revisaron los tramos de 6°, tiempos de proyecto y experimento y puntos de la pauta de 8°. La inspección didáctica comparó la actividad inicial de clasificación con una respuesta que exige semejanza y diferencia. Son ejemplos redactados para esta versión. Las comprobaciones automáticas cubren estructura y consistencia, no calidad pedagógica.

Pendientes. Probar generación independiente en ChatGPT y Codex con los mismos encargos, verificar en aula y volver a ejecutar pruebas de navegador. Chromium no inició en el entorno disponible. La demostración y el explorador se conservan sin modificaciones.
