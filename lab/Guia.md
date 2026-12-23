# Un gas bajo presión · 7° básico · OA 13

Objetivo de esta actividad de 12 minutos. Explicar cómo cambia la presión de una cantidad fija de gas ideal al variar su volumen a temperatura constante. Aborda parte del OA. La simulación compara estados de equilibrio y no reemplaza la investigación experimental.

1. **Predicción, 2 min.** Proyecta Boyle.html. Cada estudiante escribe o señala una opción y explica su elección. Selecciona una predicción del curso.
2. **Exploración, 4 min.** Pulsa Siguiente. Registra 60, 30 y 20 mL. En el cuaderno, anota volumen, presión absoluta y producto. Se esperan 100, 200 y 300 kPa. El registro se mantiene en memoria hasta reiniciar o cerrar.
3. **Explicación, 3 min.** Antes de avanzar pregunta si las partículas se hicieron más pequeñas. Muestra Boyle.mp4 con pausa a los 4 segundos. El espacio cambia y se conserva la cantidad de gas. Conecta la mayor frecuencia de choques por unidad de superficie con la presión. Usa Comparacion.svg en papel o para ampliar rótulos. Lee en voz alta las dos parejas de valores.
4. **Transferencia, 3 min.** El último caso usa otro cilindro. Pide una respuesta individual antes del clic. Si eligen 180 kPa, pregunta si la expansión aumenta o disminuye los choques por unidad de área. Si eligen 80 kPa, solicita justificarlo con 120 × 40 = 80 × 60. Acepta una explicación oral o un dibujo comentado.

## Fuentes y alcance

Bases Curriculares aportadas para 7° a 2° medio, página impresa 147, PDF 149. [NASA Glenn, Boyle’s Law](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/boyles-law/). Valores didácticos calculados, sin mediciones de aula. Los colores y dimensiones son esquemáticos. El movimiento en pantalla no representa tiempo físico. La cámara se controla con arrastre, rueda o botones. Si falta WebGL2 se conserva la vista 2D.

## Registro técnico · 23 de diciembre de 2026

Se ampliaron cuatro módulos sin cambiar los 15 existentes. Se generó el modelo con Blender 4.3.2 y la animación con Manim Community 0.19.0. El GLB es estático y Three.js mueve sus piezas en el navegador. El MP4 silencioso dura 10 segundos a 15 cuadros/s en 1280 × 720. Se revisaron tres fotogramas. La escena no modela partículas individuales.

Para reconstruir desde lab, trabaja en una copia porque los comandos escriben los archivos de salida.

- Ejecuta `blender -b -t 2 -P piston.py` para producir Piston.blend y Piston.glb. Las ediciones manuales del blend requieren reexportar el GLB conservando los nombres de objetos.
- Instala `npm install three@0.174.0 esbuild@0.25.0` y ejecuta `python generar.py`. El HTML contiene la licencia MIT de Three.js. Para presentar solo necesitas Boyle.html.
- Con Manim, Cairo, Pango y FFmpeg disponibles ejecuta `python -m manim -qm --fps 15 animar.py Boyle`. Copia el MP4 desde media/videos/animar/720p15. En el entorno de construcción se usaron dependencias locales de desarrollo y precarga de bibliotecas compartidas. No se incluye ese entorno.
- Desde la raíz del paquete, configura CHROMIUM con la ruta del navegador, instala Playwright para Python y ejecuta `python tests/v06.py`. Comprueba ambos modos, nueve posiciones, controles de cámara, registro, pregunta de transferencia, ancho móvil y reinicio. Las pruebas previas aparecen en README.md.

El alcance de esta versión es un caso funcional reproducible. Quedan pendientes el pilotaje en aula, verificar la activación de las Skills en las plataformas y la vigencia curricular 2027. No se ha instalado nada en el equipo del docente.
