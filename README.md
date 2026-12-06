# cmpsolutions.io: página de ventas

Sitio estático que publica GitHub Pages.

- **La home, la página de precios y la 404 no se editan acá** (`index.html`, `precios/`, `404.html`, `recursos/`, `menu.css`, `menu.js`, `tamano.css`, `marca.css`, `paginas.css`, `marca/`, `fotos/`, los íconos, las imágenes para redes y `llms.txt`): salen armadas del proyecto privado `cmpsolutionsio/web-nueva` (`npm run exportar`). Lo que se cambie a mano se pierde en la próxima exportación. La lista exacta está en `PROPIOS`, en `web-nueva/exportar.mjs`.
- **El menú y el pie de todas las páginas** también salen de ahí.
- **El resto se edita acá:** el contenido del blog y de las landings, privacidad, `analitica.js`, `agenda.js` y `sitemap.xml`. `llms.txt` se edita en `web-nueva` desde el 05/12/2026, porque describe la home.

## Publicar con GitHub Pages

Se publica la rama `main` tal cual, desde la raíz. Trabajar en una rama, abrir un PR y unirlo con el OK de Pedro. Las carpetas que empiezan con `_` no se publican.

## Antes de salir a vender

- Precios, garantía y plazos están en `/precios/` (`web-nueva/src/pages/precios.astro`). Revisarlos cuando cambien.
- Poner el número de WhatsApp en la constante `WHATSAPP` al principio de `web-nueva/src/scripts/pagina.js` (con código de país, sin signos). Sin ese número, el formulario solo muestra la confirmación y no envía nada.
- Verificar nombre, dominio y marca.

## Contactos en Google Sheets

- El código que recibe los datos vive en la planilla de prospectos (Extensiones > Apps Script) y está publicado como aplicación web.
- Su dirección (termina en `/exec`) está en la constante `ENDPOINT` de `web-nueva/src/scripts/pagina.js`. Vacía, no se guarda nada.
- Recibe solo los leads del formulario, del checklist y de la plantilla de Excel, en la pestaña "Leads web". Cada lead llega con su origen: `llegada` y `primera_visita`.
- Desde el 19/11/2026 no recibe eventos. Las pestañas "Analítica web" y "Resumen web" quedan como histórico.
- `checklist-7-controles.pdf` es el documento que entrega el aviso emergente.

## Agenda (Calendly)

- Cada "Agendá una reunión" (todo link a `#form`) abre la agenda de Calendly dentro de la página. El link está en la constante `AGENDA_URL` de `agenda.js`; vacío, los botones llevan al formulario de la home.
- Cada página con esos botones carga `<script src="/agenda.js" defer></script>` en el `<head>`, después de `analitica.js`.
- Si cambia el servicio de agenda, actualizar `privacidad.html`.

## Analítica (Google Analytics 4)

- El ID de medición está en la constante `GA_ID` de `analitica.js`. Vacío, no se mide nada.
- Cada página lo carga con `<script src="/analitica.js" defer></script>` en el `<head>`.
- Qué se mide, cómo configurar GA4 y dónde mirar cada métrica: [`_docs/plan-de-medicion.md`](_docs/plan-de-medicion.md).
- GA4 recibe solo visitas reales a cmpsolutions.info: nada desde localhost, navegadores del equipo (`?interno=1`) ni navegadores automáticos. En localhost cada evento se lista en la consola del navegador.
- La política de privacidad está en `privacidad.html`. Hay que actualizarla si se suma otra herramienta.

## Reglas del contenido

- Todas las demos usan datos ficticios. Nunca cargar datos reales de un cliente.
- Las funciones incompletas se describen solo con las frases acordadas (carpetas, WhatsApp, aviso de listas viejas). Finanzas no se menciona.
- Desde el 29/11/2026 (decisión de Pedro) se describen como disponibles el **WhatsApp con IA** y las **integraciones del CRM** con Meta Ads, Google Ads, la web y los portales. El WhatsApp con IA hace exactamente cuatro cosas: responde 24/7 con precios, cuotas y disponibilidad de Una Sola Lista; califica (presupuesto, zona y forma de pago) y agenda la visita o la llamada; carga el lead en el CRM con la conversación y avisa al broker; y hace el seguimiento automático con recordatorios de cuotas o novedades. Precio a medida. No sumar funciones sin el OK de Pedro.
- **Competidores:** se nombran (decisión de Pedro del 29/11/2026), solo con hechos de su web o su centro de ayuda, con fuente y fecha, sin opiniones. Lo que no se encuentra se dice "no aparece en su centro de ayuda". Primera página: `alternativa-a-tokko-broker/`; revisar datos y precios una vez por mes.

## Blog y SEO

- El blog es HTML plano en `blog/`: una carpeta por nota (`blog/<slug>/index.html`) y una hoja de estilos compartida, `blog/blog.css`, con los mismos colores y tipografía que la página.
- Nota nueva: copiar `_docs/plantilla-nota.html` y seguir las instrucciones de su comentario. Después sumarla a `blog/index.html`, `sitemap.xml`, `llms.txt` (en `web-nueva`) y a "Seguí leyendo" de su nota pilar, y volver a generar `llms-full.txt` (ver abajo).
- Cuando la nota ya está en vivo: con el MCP `search-console-cmp`, reenviar el sitemap (`enviar_sitemap`) y avisar a Bing (`avisar_indexnow`); después pedir indexación a mano en Search Console → Inspección de URLs.
- `google25f2aedae9548bcd.html` (verificación de Search Console) y `ce54badb6277c0c6db5e9484b505a407.txt` (clave de IndexNow) tienen que quedar en la raíz: si se borran, se pierde la verificación.
- `_docs/` tiene la investigación de keywords, el plan editorial y lo que hay que dar de alta (Search Console, Bing, dominio). GitHub Pages no publica carpetas que empiezan con `_`.
- `robots.txt` deja pasar a todos los buscadores y bots de IA. `llms.txt` es el resumen del sitio para modelos de lenguaje (se escribe a mano, en `web-nueva`) y `llms-full.txt`, el texto completo de cada página del sitemap. `llms-full.txt` no se edita: se genera con `uv run --with beautifulsoup4 --with markdownify python _scripts/generar-llms-full.py` cada vez que cambia una página o se suma una nota.
- **Landings de producto:** `crm-inmobiliario/` (Próximo Paso), `listas-de-precios-de-pozo/` (Una Sola Lista), `whatsapp-con-ia/` y `alternativa-a-tokko-broker/` (comparación), con `marca.css` y `paginas.css` (el diseño lo aplica `web-nueva` al exportar). No llevan montos del abono: enlazan a `/precios/`. Las funciones son las de la home: si cambian en `#usl` o `#crm`, cambiarlas también ahí (texto y JSON-LD). Si cambia un precio, cambiarlo en `llms.txt` (en `web-nueva`) y volver a generar `llms-full.txt`.
- **Plantilla de Excel gratis:** `plantilla-listas-de-precios-de-pozo.xlsx`, se descarga desde la landing de listas dejando nombre y WhatsApp (decisión de Pedro del 29/11/2026). El lead llega a "Leads web" con origen `Plantilla`; el `ENDPOINT` de esa página es el mismo de `index.html`: si cambia uno, cambiar el otro. Se genera con `uv run --with xlsxwriter python _scripts/generar-plantilla-excel.py`: no editarla a mano. Sus 8 unidades de ejemplo son las de la demo de la home y de la tabla de la landing.
- Si cambia el dominio, reemplazar `https://cmpsolutions.info` en `index.html`, `blog/`, `crm-inmobiliario/`, `listas-de-precios-de-pozo/`, `_docs/plantilla-nota.html`, `_scripts/generar-plantilla-excel.py` (y volver a generar la plantilla), `sitemap.xml`, `robots.txt` y `llms.txt`.

## Fotos

Cargan desde Unsplash (licencia Unsplash, uso comercial permitido, sin atribución obligatoria):

- Hero: Martti Salmi, https://unsplash.com/photos/PV6p4Lbt8rA
- Cómo funciona: Vitaly Gariev, https://unsplash.com/photos/T5u0v-kFpww
- Confianza: Ksenia Obukhova, https://unsplash.com/photos/KOAkD_Cc9co
- Cierre: Roman, https://unsplash.com/photos/l71vkYSEuyE

Para no depender de Unsplash, descargarlas, guardarlas en una carpeta `img/` y cambiar las cuatro URLs en `index.html`.
