# Decisiones del 23 de diciembre de 2026

La versión 0.5 mantiene 15 módulos. La matriz auditoria-140.csv completa el inventario de 152 fichas junto con las 12 de revision-origen.md. Los ocho anexos quedan fuera. Cada fila conserva la ruta en el ZIP original, una decisión docente y fragmentos iniciales en inglés para localizar el fundamento y el límite. Los fragmentos están truncados. Una celda vacía indica ausencia del encabezado buscado. Consultar el archivo original antes de citar. Original de Gareth Manning, versión 3.2.0, CC BY-SA 4.0.

## Método y límites

Se extrajeron secciones del paquete y se revisaron de forma focalizada propósito, fundamentos o restricciones, según disponibilidad. Se incluyeron títulos alternativos de evidencia y se inspeccionó la estructura de procedimientos sin esa sección. No se ejecutaron los 140 prompts ni se comprobó cada referencia bibliográfica. La prioridad es una decisión de diseño para Ciencias de 5° a 8°, no una escala de calidad científica.

- Incorporar (11). Una guía externa respalda el principio general y existe una aplicación directa. La evidencia no valida el software, el prompt ni su efecto local.
- Adaptar (108). El aporte puede usarse tras comprobar contexto, conocimientos, acceso o propósito. La columna de uso describe la adaptación. Hay 119 opciones entre ambas categorías en las referencias de los módulos.
- Reservar (21). La propuesta exige condiciones adicionales o se aleja de la tarea habitual. El destino es potencial. No se agregó a las instrucciones activas.

## Contraste de principios

1. [IES, Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/wwc/PracticeGuide/1). Recomendaciones 1, 2, 5b y 7 sobre espaciamiento, alternancia con ejemplos resueltos, recuperación y preguntas explicativas. Se aplican a seis fichas. La retirada progresiva de pasos es una adaptación docente. La guía distingue niveles de evidencia.
2. [EEF, Feedback](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/feedback). Tres fichas aplican la identificación de brechas y la devolución específica. La revisión humana de los comentarios de IA sigue siendo necesaria.
3. [EEF, Metacognition and self-regulation](https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/metacognition-and-self-regulation). Dos fichas aplican planificación, monitoreo y evaluación dentro de una tarea disciplinar.

## Casos para pilotaje docente

Cada caso aborda una parte del OA. Registrar respuesta inicial, ayuda y respuesta nueva. Admitir explicación oral, escrita o con dibujo comentado según la barrera.

| Curso | Tarea breve | Evidencia y decisión |
|---|---|---|
| 5° OA 9 | Dibujar un circuito con un interruptor abierto. ¿Qué cambiarías para encender la ampolleta si todos los componentes funcionan? | Pedir que trace el recorrido cerrado entre ambos terminales de la pila. Si dibuja un solo contacto, contrastar con un esquema completo y volver a intentarlo. Falta construir y usar el circuito. |
| 6° OA 1 | Dos plantas similares reciben igual agua y distinta luz. ¿Qué variable compararías y qué mantendrías constante? | Si modifica también el riego, pedir que explique qué causa podría distinguir. Volver a preguntar cambiando el factor investigado. Diseñar la comparación no demuestra por sí solo los requerimientos de la fotosíntesis. |
| 7° OA 13 | A temperatura y cantidad de gas constantes, un gas ideal ocupa 60 mL a 100 kPa. Modelar 30 mL a 200 kPa. Pedir la presión a 20 mL. | Esperar 300 kPa y justificación mediante presión absoluta por volumen constante. Si responde 150 kPa, comprobar los productos. Falta la investigación experimental. |
| 8° OA 2 | Comparar un esquema de neurona y otro de célula epitelial intestinal con microvellosidades. ¿Cómo ayuda la forma a cada función? | Relacionar prolongaciones con comunicación y microvellosidades con superficie de absorción. Si solo rotula partes, pedir una predicción al reducir la superficie y revisar el modelo. |

## Verificación y pendientes

Se ejecutaron tests/origen.py, tests/verificar.py --web, tests/explorador.cjs y tests/v05.py. Se inspeccionaron capturas de Chromium sin red a 360 y 1100 px de ancho. Se utilizó un ejecutable temporal de Chromium 133 mediante CHROMIUM. Quedan pendientes el pilotaje de aula, la comprobación de activación en plataformas, la revisión de anexos y la vigencia específica de 2027.
