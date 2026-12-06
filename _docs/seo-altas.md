# SEO: altas en buscadores

Todo lo técnico ya está en el sitio (metas, canonical, Open Graph, JSON-LD, `sitemap.xml`, `robots.txt`, `llms.txt`).

**Después del rediseño (06/12/2026):** de las 13 URLs del sitemap, 12 están indexadas y `/precios/` (nueva del 04/12) Google todavía no la conocía. Todas las indexadas se rastrearon por última vez entre el 26/11 y el 01/12, o sea que Google tenía guardada la web anterior. Se reenvió el sitemap (con `lastmod` del 05/12 en todas las páginas), se avisó a Bing por IndexNow de las 13 y se pidió indexación a mano (Search Console → Inspección de URLs) de `/precios/`, la home, las cuatro páginas de producto y el blog. Las notas del blog no se pidieron: su texto no cambió y las cubre el sitemap.

El informe de indexación de Search Console (actualizado al 29/11) muestra además una URL `/mes</span></div>` con 404: es un pedazo del texto de la tabla de ejemplo que Google leyó como link. El 404 es la respuesta correcta y no perjudica. Revisar con el MCP (`estado_indexacion`) a la semana: `/precios/` tiene que figurar indexada y el último rastreo de cada página, posterior al 05/12.

**Estado al 29/11/2026:** pasos 1 a 4 hechos.
- Dominio `cmpsolutions.info` conectado a GitHub Pages, con HTTPS (24/11).
- **Search Console:** propiedad `https://cmpsolutions.info/` (prefijo de URL) verificada con el archivo `google25f2aedae9548bcd.html` de la raíz. **No borrar ese archivo.** Propietarios: Pedro, Lucas y Juan, cada uno con su cuenta personal de Google (nunca la de Extendeal). Usuario completo: la cuenta de servicio `gsc-cmp` del MCP. Sitemap enviado. Las 6 URLs del sitemap ya estaban indexadas (Google las rastreó el 25 y 26/11).
- **GA4:** vinculado con Search Console. Los informes están en GA4 → Informes → Search Console.
- **Bing Webmaster Tools:** importado desde Search Console con la cuenta de Pedro. Tiene el informe AI Performance (citas en Copilot).
- **IndexNow:** clave en `ce54badb6277c0c6db5e9484b505a407.txt` (raíz). **No borrarlo.**
- **Desde Claude:** MCP `search-console-cmp` (repo `cmpsolutionsio/search-console-mcp`): rendimiento, inspección de URLs, sitemaps e IndexNow.

Pendiente: verificar el dominio completo por DNS (paso 3, opción Dominio) cuando Juan pueda cargar el TXT en Porkbun. No es urgente: `www` y `http` ya redirigen a `https://cmpsolutions.info/`.

Usar una cuenta de Google de CMP o la personal, **nunca la de Extendeal**.

## 1. Dominio propio (recomendado antes de dar de alta Search Console)

Por qué: la autoridad que gane el blog (links, historial en Google, citas de las IA) queda atada al dominio. Si se publica mucho tiempo en `github.io` y después se muda, se recupera con redirecciones, pero se pierde tiempo. También suma confianza: un mail y un sitio `@cmpsolutions...` venden más que un `github.io`.

- `.com.ar`: se compra en NIC Argentina (nic.ar) con CUIT/CUIL. Dice "empresa argentina".
- `.com` o `.io`: en cualquier registrador. El README menciona `cmpsolutions.io`; verificar si está libre.

## 2. Conectar el dominio a GitHub Pages

1. En el repo: **Settings → Pages → Custom domain**, escribir el dominio y guardar. GitHub crea un archivo `CNAME` en el repo (commitea en `main`).
2. En el registrador del dominio, cargar los DNS:
   - Dominio sin www (`cmpsolutions.com.ar`): cuatro registros **A** a `185.199.108.153`, `185.199.109.153`, `185.199.110.153` y `185.199.111.153`.
   - `www`: un registro **CNAME** a `cmpsolutionsio.github.io`.
3. Cuando GitHub muestre el check verde, tildar **Enforce HTTPS**.
4. En la organización de GitHub: **Settings → Pages → Add a domain** para verificar el dominio (evita que otro lo use en Pages).
5. GitHub redirige solo `cmpsolutionsio.github.io` al dominio nuevo.
6. Hecho el 24/11/2026: la dirección base pasó de `https://cmpsolutionsio.github.io` a `https://cmpsolutions.info` en todo el sitio.
7. `og.png` y `checklist-7-controles.pdf` tienen la dirección escrita dentro de la imagen. Ya dicen `cmpsolutions.info`; si cambia el dominio, hay que regenerarlos.

**Ojo con el repo privado:** si el repo pasa a privado sin un plan pago de GitHub, Pages deja de publicar y se caen la página y el blog.

## 3. Google Search Console

1. Entrar a https://search.google.com/search-console.
2. **Agregar propiedad:** hecho el 29/11/2026 con **Prefijo de la URL** (`https://cmpsolutions.info/`) y archivo HTML.
   - Pendiente opcional: sumar la propiedad tipo **Dominio** (`cmpsolutions.info`) con un registro **TXT** en Porkbun (cuenta de Juan). Cubre www, sin www, http y https. Si se hace, cambiar `GSC_SITE` del MCP a `sc-domain:cmpsolutions.info` y darle acceso a `gsc-cmp` también ahí.
3. **Sitemaps:** enviado el 29/11/2026. Después de cada nota nueva, reenviarlo (MCP: `enviar_sitemap`).
4. **Inspección de URL:** las notas nuevas se piden a mano en Search Console → Inspección de URLs → Solicitar indexación (la API no lo permite). El MCP (`inspeccionar_url`, `estado_indexacion`) dice cuáles faltan.
5. A las 2 o 3 semanas, mirar **Rendimiento** (MCP: `rendimiento`): qué búsquedas traen impresiones. Con eso se ajustan `keywords.md` y `keywords-producto-y-aeo.md`.

## 4. Bing Webmaster Tools

Bing alimenta a Copilot y a parte de las búsquedas de ChatGPT, así que importa para AEO.

1. Hecho el 29/11/2026: importado desde Search Console (sitio y sitemap) con la cuenta de Google de Pedro.
2. **IndexNow** activo: después de publicar o cambiar una nota, avisar con el MCP (`avisar_indexnow`). Google no usa IndexNow; Bing, Yandex, Seznam y Naver sí.
3. Para que Lucas o Juan entren a Bing Webmaster: Configuración → User management → Add user (lo hace Pedro).

## 5. Controles después de mergear

- **Datos estructurados:** pegar cada URL en https://search.google.com/test/rich-results y en https://validator.schema.org/. Tienen que aparecer Organization, WebSite, BlogPosting, BreadcrumbList y FAQPage sin errores.
- **FAQ:** desde 2023 Google muestra el desplegable de preguntas frecuentes solo para sitios de gobierno y salud. Igual conviene tener el FAQPage: lo leen Bing y los buscadores de IA.
- **robots.txt:** abrir `/robots.txt` y `/llms.txt` en el navegador y ver que carguen.
- **Vista previa al compartir:** pegar el link de una nota en WhatsApp y ver la tarjeta con imagen y título.

## 6. Seguimiento de AEO (una vez por mes)

Hacerle a ChatGPT (con búsqueda), Perplexity, Gemini y Copilot las preguntas del banco de [keywords-producto-y-aeo.md](keywords-producto-y-aeo.md) y anotar si citan a CMP y a quién citan en su lugar. Mirar también Bing Webmaster → AI Performance. Eso dice qué páginas reforzar.
