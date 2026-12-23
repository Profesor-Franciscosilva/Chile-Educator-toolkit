# Registro 0.11.0 · 23 de diciembre de 2026

Origen. Paquete Codex 0.10.0 del proyecto. Nueve de quince módulos remiten a la guía de continuidad. Se preservan los 62 OA con sus fichas, la didáctica, los apoyos, la comprobación interna de Bloom y las rutas de experimentación, proyecto y A+S. Se actualizó el cuaderno y se compiló el perfil de ChatGPT desde los módulos. El ejemplo de 6.º distribuye el OA 5 en cuatro sesiones. Esta duración es una decisión local. Las preguntas de diagnóstico son hipótesis.

Revisión de fundamentos. MINEDUC, Programa de Estudio Ciencias Naturales 6.º, páginas 96–101 del PDF del proyecto, indicadores y actividades de pubertad. https://www.curriculumnacional.cl/docente/629/articles-21778_recurso_pdf.pdf
IES, Organizing Instruction and Study to Improve Student Learning, recomendación 7, preguntas explicativas, tiempo y modelado. https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf
Los diez controles, los umbrales de tiempo y las ocho alertas son decisiones de diseño del proyecto. No son exigencias ministeriales.

## Repetición desde la raíz con Python 3.10 o posterior
- python tests/control11.py
- python tests/control11.py tests/secuencias11.json
- python tests/v08.py Toolkit-ChatGPT-0.11.0.txt
- python tests/casos10.py Toolkit-ChatGPT-0.11.0.txt
- python tests/v10.py Toolkit-ChatGPT-0.11.0.txt

Ajusta la ruta al TXT externo. La última prueba usa Playwright y CHROMIUM apuntando al ejecutable de Chromium. El lanzador predeterminado no tenía binario. Se usó el ejecutable disponible en /tmp/chromium.

Resultados. Ocho sesiones estructuradas de 5.º a 8.º aceptadas. Diez campos omitidos y doce defectos inyectados detectados. Se compararon nombres de habilidades y minutos del ejemplo con sus datos. Se corrigió el tercer bloque de 6.º en el JSON de 45 a 90 min. Se recuperaron cuatro ejemplos históricos en el perfil. Se verificaron inventario, Bloom, A+S, ejemplos y los 62 OA con diez fundamentos. Cuaderno sin conexión en 360 y 1280 px, filtros, copia y ocho tipos de solicitud.

Alcance. El validador trabaja con JSON según el ejemplo. No analiza texto libre. Los campos de justificación y aporte requieren revisión semántica. La detección de verbos usa patrones y puede omitir o marcar expresiones indebidamente. Las palabras clave solo confirman presencia documental. No se midió motivación, desempeño en aula, instalación en otro equipo ni consistencia de generación en sesiones independientes. Pendiente contrastar productos de aula y calibrar las alertas con respuestas reales anonimizadas.
