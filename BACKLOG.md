# Backlog — catálogo online (index.html)

Ideas pendientes para el drawer de detalle de curso (`openDrawer`, `#drawer` en [index.html](index.html)). Sin implementar todavía — solo quedan registradas acá.

## 1. Descargar ficha
Ya existe `#ctaPdf` ([index.html:352](index.html#L352)) — botón icono que abre el PDF de la ficha en una pestaña nueva. Falta:
- Confirmar si debería forzar descarga (`download` attr) en vez de solo abrir el PDF.
- Evaluar si conviene un label visible ("descargar ficha") en vez de solo el ícono, para que sea más obvio qué hace.

## 2. Compartir curso
No existe todavía. Botón nuevo en `.dfoot` ([index.html:350](index.html#L350)) junto a `ctaMail`/`ctaPdf`:
- Genera la URL del curso (`?curso=<codigo>` o similar — hoy no hay deep-link por curso, habría que agregarlo).
- Usa `navigator.share()` si está disponible (mobile); si no, copia la URL al portapapeles y ofrece links directos a WhatsApp (`https://wa.me/?text=`) y `mailto:`.
- Necesita un pequeño toast/confirmación ("link copiado") — no hay sistema de toast en el sitio hoy, habría que crear uno mínimo.

## 3. Expandir curso (vista completa en la web)
Hoy el detalle vive solo en el drawer lateral (`#drawer`, compacto). Falta una vista expandida:
- Botón "ver todos los detalles" que lleve a una vista de página completa (o un modal más grande) con toda la info del curso.
- Botón "volver" claro y visible para salir de esa vista y regresar al catálogo/drawer.
- Definir si es una ruta nueva (`?curso=<codigo>&full=1`) o un estado del mismo drawer (`.drawer.expanded`).

## 4. Contraste de textos en el drawer
Detectado en captura del drawer (curso "Prevención del delito"): el kicker (`#dKick`, `.dheroTxt small`, color `var(--sky)` — [index.html:198](index.html#L198)) pierde legibilidad donde `.dgrad` ([index.html:191](index.html#L191)) se aclara hacia abajo, porque el gradiente va de `var(--surface)` (claro) en 2% a transparente arriba, y el texto cyan claro queda sobre esa zona clara. Revisar:
- `.dheroTxt small` y `.dlogo` — asegurar contraste mínimo AA en cualquier imagen/video de fondo, no solo en las oscuras.
- Posible fix: invertir el gradiente (oscuro abajo, donde vive el texto) en vez de claro abajo, o agregar `text-shadow`/scrim fijo detrás del kicker y el título.

---
*Generado a partir de feedback directo sobre el drawer del catálogo — no confundir con el trabajo de `docu/catalogo-2.0/` (catálogo en PDF), que es un documento separado.*
