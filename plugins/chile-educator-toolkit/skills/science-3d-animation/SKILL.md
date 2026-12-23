---
name: science-3d-animation
description: Modelado y animación científica 3D. Usar para recursos de Ciencias Naturales de quinto a octavo básico.
license: CC-BY-SA-4.0
---

## Prioridad 0.14.0

Verifica si las escalas y movimientos permiten inferir una relación incorrecta. Explicita el límite del modelo y comprueba la exportación si se produce.

# Modelado y animación científica 3D

Definir proceso, escala, estructuras y fuentes antes de modelar. Separar objetos semánticos, usar nombres estables y materiales distinguibles; justificar proporciones y cortes. Animar causalidad y secuencia sin confundir velocidad visual con tiempo real. Para Blender y GLB: comprobar normales, pivotes, texturas, animaciones y exportación; para Three.js: selección por identificador, panel informativo, pausa y reinicio, alternativa textual y navegación por teclado. No afirmar exportación o render si no se ejecutó. Entregar guion técnico y pruebas cuando falte herramienta.

## Alcance obligatorio v0.3
Ciencias Naturales de 5°, 6°, 7° y 8° básico en Chile, todos los OA, habilidades y actitudes aplicables. Los ejemplos institucionales son referencias opcionales, no restricciones curriculares. Consultar el OA oficial del nivel antes de afirmar alineación. No asumir vigencia 2027 sin verificar.

## Producción y control · v0.6

Separa el archivo fuente, la geometría exportada y la animación. Revisa los ejes al pasar de Blender a glTF. En lab/piston.py la altura local Z se convierte en Y. En lab/visor.js sincroniza altura del gas, centro y posición de la base del émbolo. La base del gas permanece fija. Comprueba extremos y punto medio para descartar huecos. No atribuyas movimiento al GLB estático.
 
Para Manim parte de un único ValueTracker y deriva magnitudes dependientes antes de redondear. Define tiempos de lectura, transición y pausa. Inspecciona el primer estado, un estado intermedio y el cierre. Compara unidades y cifras con un cálculo independiente. Ejemplo en lab/animar.py. Las rutas de ejemplo parten de la raíz del paquete completo.


En esta distribución, resuelve skills/ desde la raíz del plugin y references/ desde este módulo o, para recursos generales, desde la raíz del plugin. Usa las guías incluidas en lugar de depender de un perfil externo. No solicites datos personales de estudiantes.
