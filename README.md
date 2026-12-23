# Chile Educator Toolkit

**Versión 0.14.0** · Ciencias Naturales de 5.º a 8.º básico en Chile.

Biblioteca de 15 Skills para planificar clases, secuencias EPA y recursos de aula. Incluye 62 fichas curriculares, decisiones metodológicas, apoyos de acceso y revisión pedagógica selectiva.

## Para docentes

**[Instalar el plugin desde Ciencias Chile](instalar/README.md#instalar-como-plugin)** · 15 Skills en una instalación.

**[Descargar e instalar en ChatGPT o Codex](instalar/README.md)** · Incluye una guía breve para quienes no tengan el menú Skills y un ejemplo para 7.º básico.

## Uso en Codex

Abre la raíz del repositorio y conserva la carpeta oculta `.agents/skills`. Las instrucciones de entrada están en [AGENTS.md](AGENTS.md) y en [chile-educator](.agents/skills/chile-educator/SKILL.md).

> Usa chile-educator para preparar dos clases de 7.º básico sobre CN07 OA 13, de 90 y 45 minutos. Conecta la evidencia de la primera sesión con una decisión de la segunda. Trabajaremos sin internet.

## Recursos

- [Módulos](.agents/skills/) y [criterios metodológicos](.agents/skills/science-didactics/references/seleccion12.md).
- [Continuidad entre clases](.agents/skills/epa-planning/references/continuidad.md) y [control de calidad](.agents/skills/educational-quality-review/references/control14.md).
- [Laboratorio de gases](lab/Guia.md) y explorador curricular histórico 0.12.0. Descarga los HTML para usarlos sin conexión.

Esta distribución se centra en las Skills. El cuaderno de gestión docente con nóminas y PIE se distribuye aparte. Mantén los datos de estudiantes fuera del repositorio.

## Comprobaciones

Con Python 3.10 o posterior, desde la raíz, ejecuta:

```shell
python tests/control11.py
python tests/v13.py
python tests/v14.py
```

Las pruebas estructurales no miden resultados de aprendizaje en aula.

## Créditos y licencia

Adaptación del Educator Toolkit v3.2.0 de Gareth Manning. Se incorporaron referencias al currículum chileno, ejemplos de Ciencias, planificación EPA, herramientas y pruebas. Consulta [LICENSE](LICENSE) para CC BY-SA 4.0, [documentación de origen](references/inventario-upstream.md) y la [licencia de Three.js](lab/LICENSE-three.txt). Los recursos de terceros conservan sus respectivas condiciones.
