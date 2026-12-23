---
name: scientific-visualization
description: Ilustración y animación científica. Usar en tareas educativas chilenas pertinentes.
license: CC-BY-SA-4.0
---

## Prioridad 0.14.0

Comprueba que las relaciones del dibujo puedan interpretarse sin depender únicamente del color y explicita escalas convencionales.


## Criterio de diseño 0.10.0

Consulta MA y SH. Elige corte, esquema estático o movimiento según la relación que debe verse. Segmenta y coloca etiquetas junto a la estructura. Pide reconstruir el proceso con una condición diferente y explicitar un límite.

Guía desde la raíz del plugin en skills/science-didactics/references/fundamentos.md.

# Ilustración y animación científica

Verifica estructuras, proporciones, orientación, escala y mecanismo con fuentes disciplinares. Define qué se simplifica y rotula esquemas no a escala. Para células, evita organelos flotando sin contexto, movimiento cardíaco de mitocondrias y órbitas electrónicas literales. Para animación, guion de estados, leyenda y explicación causal; usa Blender/Manim si disponibles. Revisa fotogramas y exactitud antes de entregar.

## Referencias pedagógicas complementarias
dual-coding-designer
Antes de atribuir evidencia a una referencia, abrir el archivo correspondiente del paquete original y comprobar sus fuentes. No asumir que sus ejemplos extranjeros son normativa chilena.

## Protocolo ampliado v0.2
Ficha por visual: estructura, función, escala, fuente, elementos omitidos, convenciones cromáticas y movimiento. En célula 3D distribuir organelos en volumen, distinguir membranas y evitar intersecciones engañosas; los colores son convencionales. En animación de secreción, mostrar brotación y fusión de vesículas, no movimiento arbitrario. Verificar orientación y etiquetas; incluir alternativa estática. No afirmar que un esquema es micrografía.


## Alcance obligatorio v0.3
Ciencias Naturales de 5°, 6°, 7° y 8° básico en Chile, todos los OA, habilidades y actitudes aplicables. Los ejemplos institucionales son referencias opcionales, no restricciones curriculares. Consultar el OA oficial del nivel antes de afirmar alineación. No asumir vigencia 2027 sin verificar.

## Aplicación en aula · v0.4

Define qué inferencia permite cada flecha. Distingue materia de energía con trazo y texto, además del color. Comprueba la legibilidad en el archivo renderizado. Si solo entregas la descripción de un gráfico, identifícala como especificación.

## Selección de estrategias · v0.5

Consulta references/decisiones.md cuando necesites elegir una intervención. Conectar un objeto, un esquema y un símbolo explicando sus límites. Usa esa opción solo si responde al propósito de la tarea. Indica qué respuesta observable permitiría mantener o cambiar la estrategia.

## Producción y control · v0.6

Para comparar dos estados, fija el encuadre, la unidad y el origen. Representa el doble de volumen con doble altura solo si la sección transversal permanece igual. Traza el contorno y los rótulos por separado. Incluye título y descripción accesible en SVG. Exporta desde el mismo conjunto de datos y abre el resultado. Si el dispositivo carece de 3D, conserva la comparación de estados y el mecanismo explicado. Ejemplo en lab/Comparacion.svg. Las rutas de ejemplo parten de la raíz del paquete completo.


En esta distribución, resuelve skills/ desde la raíz del plugin y references/ desde este módulo o, para recursos generales, desde la raíz del plugin. Usa las guías incluidas en lugar de depender de un perfil externo. No solicites datos personales de estudiantes.
