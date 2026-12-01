# TESLE · Web actualizada

Web estática con cuatro páginas: Inicio, Aire acondicionado, Electricidad y Trabajos.

## Abrir

Abrí dist/index.html en el navegador, o ejecutá desde esta carpeta:

    python -m http.server 8765 --directory dist

Luego abrí http://localhost:8765.

## Funciones

- Listas completas de refrigeración y electricidad; formulario final con nombre opcional, ciudad, servicio y detalle, que abre la consulta en WhatsApp.
- Galería ampliable con fotos de trabajos y herramientas, filtros y cuatro videos originales en Inicio y Trabajos.
- Menú de celular, navegación por teclado, botones de llamada directa y crédito a Lapso.
- Fotografías y videos originales, copiados sin modificar las conexiones ni los equipos.
- Logo original presentado mediante un recorte visual SVG, sin redibujarlo.
- No hay base de datos, envío automático de mensajes ni almacenamiento de consultas.

## Publicación

- Sitio público: https://asbitpy.github.io/Tesle_web/
- GitHub Pages se despliega automáticamente desde `dist/` al actualizar la rama `main`.
- Las páginas incluyen URL canónica, metadatos sociales, `robots.txt` y `sitemap.xml` para la URL pública.

## Pendientes opcionales

- Configurar un dominio propio cuando esté definido.
- Confirmar horarios, condiciones de visita y garantías si se desea mostrarlos; se omitieron datos sin confirmar.
- Confirmar la descripción concreta y ubicación de los trabajos antes de agregar casos detallados.
- La fuente se obtiene de Google Fonts, con alternativas locales. Puede alojarse localmente cuando esté disponible la descarga.
- Se conservaron los archivos originales; el peso de fotografías y videos admite una etapa de compresión antes del lanzamiento.

## Mantener

Textos y plantillas: generar_sitio.py. Apariencia: dist/assets/estilos.css. Interacciones: dist/assets/sitio.js.

Los originales se buscan en Descargas solo al regenerar. La web ya generada funciona con sus propias copias en dist/assets.

No se hicieron commits ni push y no se publicó el sitio.

