# Instala Chile Educator Toolkit
**Ciencias Naturales · 5.º a 8.º básico · versión 0.14.0**

Elige una opción según la herramienta que uses. Puedes descargar los archivos sin instalar Git ni configurar SSH.

## Instalar como plugin

**[Descargar el plugin 0.14.0 para ChatGPT](https://raw.githubusercontent.com/Profesor-Franciscosilva/Chile-Educator-toolkit/main/instalar/Chile-Educator-Plugin-0.14.0.zip)**

En [Complementos de ChatGPT](https://chatgpt.com/plugins), busca **Agregar archivo ZIP** y selecciona el archivo sin descomprimir si tu cuenta ofrece esa opción. Revisa el contenido y sigue las indicaciones de ChatGPT. Esta copia incluye las 15 Skills y no se actualiza automáticamente. Evita instalar también la Skill integrada si ya utilizas el plugin.

### Marketplace de Codex · Ciencias Chile

Con Codex CLI instalado, ejecuta estos comandos en orden desde la terminal.

```sh
codex plugin marketplace add https://github.com/Profesor-Franciscosilva/Chile-Educator-toolkit.git
codex plugin add chile-educator-toolkit@ciencias-chile
```

Abre una sesión nueva de Codex. Pide «Usa Chile Educator Toolkit para planificar una clase de 45 minutos de Ciencias Naturales para 6.º básico sobre cambios en la pubertad. Incluye una actividad que respete la privacidad del curso».

El catálogo Ciencias Chile se distribuye desde este repositorio. Su instalación local se probó con Codex CLI. La aprobación en el directorio público de OpenAI es un proceso independiente. [Ver el contenido del plugin](../plugins/chile-educator-toolkit/).

## ChatGPT con menú Skills

1. [Descarga la Skill para ChatGPT](https://raw.githubusercontent.com/Profesor-Franciscosilva/Chile-Educator-toolkit/main/instalar/Chile-Educator-ChatGPT-0.14.0.zip). Conserva el ZIP.
2. En ChatGPT abre **Skills → Añadir → Subir desde tu equipo**. Selecciona el ZIP y espera el resultado de la revisión de ChatGPT.
3. Busca **chile-educator**. Aparecerá como una sola Skill que reúne los 15 módulos de consulta. Prueba el ejemplo de abajo.

La disponibilidad depende de la cuenta y de la configuración de tu organización. [Ayuda de OpenAI](https://help.openai.com/es-419/articles/20001066-skills-in-chatgpt).

## ChatGPT sin menú Skills

[Abre la guía breve](Guia-docente.txt), copia las instrucciones en un chat y añade tu solicitud y el texto del OA. Esta alternativa usa una pauta resumida sin instalación ni catálogo integrado.

## Codex

1. [Descarga las 15 Skills para Codex](https://raw.githubusercontent.com/Profesor-Franciscosilva/Chile-Educator-toolkit/main/instalar/Chile-Educator-Codex-0.14.0.zip) y extrae el ZIP completo.
2. Abre en Codex la carpeta **chile-educator** que contiene **AGENTS.md**. Conserva la carpeta oculta **.agents** junto a ese archivo.
3. Dentro de ese proyecto escribe **$chile-educator** y añade el encargo. Si la lista no se actualiza, vuelve a abrir el proyecto.

## Prueba con tu curso

> Usa chile-educator para preparar dos clases de 7.º básico sobre CN07 OA 14. Tenemos 90 minutos y luego 45, sin internet. Disponemos de arena, grava, agua, coladores y filtros de papel. ¿Cómo podrían los estudiantes decidir qué método usar para separar cada mezcla? Incluye una evidencia individual de la primera clase que se retome en la segunda.

Comprueba que cada sesión tenga un foco y que la segunda use los resultados de la primera. Evita ingresar nombres, diagnósticos o datos de estudiantes.

Los paquetes incluyen 62 fichas de OA. La edición para ChatGPT contiene instrucciones y referencias sin scripts. La de Codex conserva los módulos independientes. El laboratorio y el archivo histórico están en el [repositorio](../). Las pruebas de empaquetado comprueban integridad, estructura y correspondencia de las fichas. La instalación en cuentas de terceros queda pendiente de validación.

Adaptación chilena de Educator Toolkit v3.2.0 de Gareth Manning. [Licencia CC BY-SA 4.0](../LICENSE). [Sumas SHA-256](SHA256SUMS.txt).
