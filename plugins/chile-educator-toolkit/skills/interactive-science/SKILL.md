---
name: interactive-science
description: Simulaciones y gamificación. Usar en tareas educativas chilenas pertinentes.
license: CC-BY-SA-4.0
---

## Prioridad 0.14.0

Comprueba que una acción del estudiante modifica una variable pertinente y que ninguna solicitud incorpora información PIE.


## Prioridad 0.12.0

Justifica qué variable puede explorar el curso y ofrece una alternativa sin conexión. Para el diseño pedagógico consulta skills/science-didactics/references/seleccion12.md y la fila del OA en rutas12.json de esa carpeta. En el perfil de ChatGPT usa las secciones equivalentes incluidas.

# Simulaciones y gamificación

Define variable manipulable, resultado observable y modelo matemático o conceptual con límites. Incluye predicción, experimentación, registro y explicación. Gamificación con retroalimentación explicativa y desafío progresivo, sin recompensas que sustituyan el aprendizaje. Para Three.js: GLB, objetos identificables, controles de cámara, etiquetas accesibles, teclado, pausa y alternativa textual. Prueba estados extremos y funcionamiento sin internet si se requiere.

## Referencias pedagógicas complementarias
formative-assessment-loop-designer
Antes de atribuir evidencia a una referencia, abrir el archivo correspondiente del paquete original y comprobar sus fuentes. No asumir que sus ejemplos extranjeros son normativa chilena.

## Protocolo ampliado v0.2
Especificación mínima: hipótesis, controles, unidades, rango, estado inicial, reinicio, registro y explicación. Ejemplo difusión: modificar gradiente inicial, observar flujo neto y equilibrio dinámico; declarar que es modelo simplificado. Probar teclado, pantalla pequeña, reinicio, límites y alternativa sin dispositivo. Para concursos proyectados, permitir equipos y puntuación docente sin exigir cuentas de estudiantes.


## Alcance obligatorio v0.3
Ciencias Naturales de 5°, 6°, 7° y 8° básico en Chile, todos los OA, habilidades y actitudes aplicables. Los ejemplos institucionales son referencias opcionales, no restricciones curriculares. Consultar el OA oficial del nivel antes de afirmar alineación. No asumir vigencia 2027 sin verificar.

## Aplicación en aula · v0.4

Ante un error ofrece una pista específica y un nuevo caso. Si el grupo responde en papel, recoge las elecciones simultáneas y deja al docente elegir entre repetir con otra representación o avanzar. No anuncies seguimiento automático sin haber implementado y probado el registro.

## Selección de estrategias · v0.5

Consulta references/decisiones.md cuando necesites elegir una intervención. Dar una pista por intento y comprobar el requisito previo. Usa esa opción solo si responde al propósito de la tarea. Indica qué respuesta observable permitiría mantener o cambiar la estrategia.

## Producción y control · v0.6

Para uso sin conexión incluye biblioteca, licencia y recursos en la salida. Prueba con red desactivada y WebGL deshabilitado por separado. Conserva valores y operaciones en la alternativa SVG. Haz que un único control gobierne visualización, cifras y registro. Verifica los extremos con teclado y borra el registro al reiniciar. En lab/visor.js se carga el GLB local. En lab/plantilla.html se calcula la presión absoluta antes de redondear. El registro dura solo durante la sesión. Las rutas de ejemplo parten de la raíz del paquete completo.


En esta distribución, resuelve skills/ desde la raíz del plugin y references/ desde este módulo o, para recursos generales, desde la raíz del plugin. Usa las guías incluidas en lugar de depender de un perfil externo. No solicites datos personales de estudiantes.
