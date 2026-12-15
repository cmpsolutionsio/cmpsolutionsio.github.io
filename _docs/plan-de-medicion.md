# Plan de medición del sitio

Qué se mide en cmpsolutions.info, cuándo y con qué datos, y dónde se ve cada cosa.

Esta carpeta empieza con `_`, así que GitHub Pages no la publica: queda solo en el repo.

## Cómo está armado

- **Google Analytics 4** mide todo lo que pasa en el sitio. Es la única herramienta de analítica.
- **La planilla de Google** (Apps Script, constante `ENDPOINT` en `index.html`) recibe solo los **leads** de los dos formularios. Desde el 19/11/2026 ya no recibe eventos: la pestaña "Analítica web" queda como histórico.
- **Sin aviso de cookies**, por decisión de Pedro (19/11/2026). La [página de Privacidad](../privacidad.html) informa que se usa GA4 y cómo evitarlo.

**Archivos:**

| Archivo | Qué tiene |
|---|---|
| `analitica.js` | El ID de GA4 (`GA_ID`) y lo que se mide en cualquier página: vista de página, secciones vistas, scroll, tiempo activo, clics a CTA, WhatsApp y links internos, preguntas frecuentes, pestañas elegidas y origen de la visita. También decide qué no se mide: el equipo y los navegadores automáticos. |
| `agenda.js` | La agenda de reuniones (Calendly) que abre cada "Agendá una reunión" en cualquier página, y sus eventos `agenda_*` y `reunion_agendada`. |
| `index.html`, `<script>` | Los eventos propios de la home: demo, precios, checklist y formulario. Usan `window.cmpTrack`. La home no se edita acá: sale armada de `../web-nueva/`. |
| `privacidad.html` | La política de privacidad. |

**Para medir una página nueva** (por ejemplo, del blog), alcanza con una línea en el `<head>`:

```html
<script src="/analitica.js" defer></script>
```

Con eso ya mide la vista de página, las secciones, el scroll, el tiempo, los clics a CTA, WhatsApp y links internos, y los `<details>` como preguntas frecuentes.

**Agenda:** `agenda.js` tiene el link (`AGENDA_URL`) y lo cargan todas las páginas con botones de comparativo (`<script src="/agenda.js" defer></script>`, después de `analitica.js`). Los links a `#form` o `/#form` abren la agenda en un diálogo dentro de la página, sin salir. Con Calendly, la reunión guarda las UTM de la visita y la página recibe los eventos de horario elegido y reunión agendada. Con Google Calendar se abre igual, pero no avisa cuándo agendan.

**Para que un link mande su propio evento,** agregale `data-evento="nombre"`. Por ejemplo, `<a href="https://wa.me/?text=…" data-evento="compartir_nota">`.
- El nombre va en minúsculas, con letras, números y `_`, y empieza con una letra.
- Tiene hasta 40 caracteres.
- No puede empezar con `ga_`, `google_` ni `firebase_`.

## Pruebas en la compu

1. Correr `python3 -m http.server 8790` en la carpeta del repo y abrir http://localhost:8790.
2. La consola del navegador muestra cada evento como `[analítica] nombre {parámetros}`. Ahí se prueba.

Desde el 03/12/2026, en la compu no se le manda nada a Google Analytics, ni desde localhost ni desde archivo local (`file://`). La planilla tampoco recibe nada desde localhost. Para ver un evento nuevo en GA4, publicarlo y mirar **Informes → Tiempo real** desde un navegador sin marca de equipo (por ejemplo, el celular con datos móviles).

**Por qué no se usa DebugView:** la etiqueta de Google de este sitio es un contenedor de Tag Manager (`GTM-K2MDJPLN`) que manda la vista de página apenas carga e ignora lo que la página pone en `config` (`debug_mode`, `traffic_type`). Comprobado el 03/12/2026: ningún evento salía con `debug_mode` y las pruebas en localhost se contaban como visitas.

## Visitas del equipo

Las visitas de los socios no tienen que contar en los informes. Cada uno marca cada navegador que usa (compu y celular) una sola vez:

1. Entrar a https://cmpsolutions.info/?interno=1. Aparece un aviso que confirma la marca, o que avisa que ya estaba marcado: sirve para comprobar cualquier navegador.
2. Desde ahí, `analitica.js` no le manda nada a Google Analytics desde ese navegador. Hasta el 03/12/2026 los mandaba marcados con `traffic_type=internal` para que el filtro "Internal Traffic" los descartara, pero esa marca nunca salía (ver "Pruebas en la compu"): las visitas del equipo se contaron como reales.
3. Para desmarcar el navegador: https://cmpsolutions.info/?interno=0.

La marca vive en el navegador: si se borran los datos del sitio o se usa una ventana privada, hay que volver a entrar con `?interno=1`. Los leads de prueba sí llegan a la planilla.

**El navegador de la app de Claude** (con el que Claude prueba la web) cuenta siempre como del equipo: `analitica.js` lo reconoce porque su identificación dice `Claude/`. Cuando simula un celular cambia esa identificación, así que además conviene marcarlo con `?interno=1` (el de Pedro se marcó el 03/12/2026).

**Por qué importa:** del 24/11 al 03/12/2026 hubo 156 sesiones y solo unas 26 eran de personas reales. Unas 70 eran nuestras o de Claude, desde navegadores sin marcar (salían como Ingeniero Maschwitz, Tigre, Florida y Olivos), y todos los formularios, agendas y WhatsApp registrados eran pruebas.

## Navegadores automáticos y bots

Desde el 03/12/2026, `analitica.js` no mide nada en la web publicada si el navegador es automático:
- avisa que lo maneja un programa (`navigator.webdriver`), como Playwright, Puppeteer o Selenium;
- su identificación dice `HeadlessChrome`, `Lighthouse` (PageSpeed), `PhantomJS`, `bot/`, `crawler` o `spider`;
- o la pantalla mide 0x0.

En localhost tampoco mide (ver "Pruebas en la compu").

Quedan bots que se hacen pasar por un navegador normal: salen de centros de datos (Estados Unidos, Alemania, India, Canadá), duran de 1 a 6 segundos y no interactúan. Para no contarlos, **mirar "Sesiones con interacción" y "Usuarios activos"**, no "Sesiones".

**No se bloquean** (decisión del 03/12/2026): en GitHub Pages no cuestan nada, y bloquearlos pediría poner Cloudflare adelante, con riesgo de bloquear también a los bots de IA. Los bots de IA que nos leen para citarnos (GPTBot, ClaudeBot, PerplexityBot, Google-Extended) no ejecutan JavaScript, así que no aparecen en GA4; `robots.txt` los deja pasar.

## Eventos

Los nombres van en castellano y en snake_case. Los parámetros vacíos no se mandan.

### Automáticos de GA4

- **`page_view`**: lo manda GA4 solo al cargar cada página.
  - Lleva la URL con las UTM, el sitio de origen, el dispositivo, el navegador y la ubicación aproximada.
  - Todos los eventos llevan la propiedad de usuario `visitante`.
- **`file_download`** (el PDF del checklist) y **`user_engagement`**: los manda GA4 solo, con la medición mejorada.
- **Los clics salientes (`click`) están apagados a propósito:** el botón de WhatsApp que aparece después del formulario lleva el nombre y el teléfono en el link, y GA4 los guardaría.
- **El `scroll` automático (90 % de la página) se apaga** porque repite `scroll_profundidad`. Hasta el 03/12/2026 aparecía en los informes.

### Generales (`analitica.js`)

| Evento | Cuándo | Parámetros |
|---|---|---|
| `seccion_vista` | Una sección se ve por primera vez: la mitad de la sección, o media pantalla si es más alta que la pantalla. Una vez por sección y por página. | `seccion` |
| `scroll_profundidad` | Llega al 25, 50, 75, 90 y 100 % de la página. Una vez cada uno. | `porcentaje` |
| `tiempo_activo` | Cumple 15 s, 30 s, 1, 2 y 5 min con la pestaña visible y algún movimiento en el último minuto. | `segundos` |
| `clic_cta` | Clic en cualquier link al formulario ("Agendá una reunión"). | `seccion`, y `plan` y `periodo` si está en una tarjeta de plan |
| `clic_whatsapp` | Clic en un link a WhatsApp **con número**, es decir, un contacto a CMP: botón flotante, plan Integral, pie o el botón que aparece después del formulario. | `seccion`, y `plan` y `periodo` si está en una tarjeta de plan |
| `compartir_whatsapp` | Clic en un link a WhatsApp **sin número** (`wa.me/?text=…`): alguien comparte algo con un tercero. | `seccion` |
| `clic_mail` | Clic en el mail de CMP (`mailto:`), en el pie o en Privacidad. Es un contacto, como `clic_whatsapp`. No manda la dirección. Desde el 06/12/2026. | `seccion` |
| *(nombre de `data-evento`)* | Clic en un link con `data-evento="nombre"`: se manda ese evento en vez del automático. Hoy: `compartir_nota`, el botón "Mandásela por WhatsApp" de las notas del blog, y `plantilla_descarga`, el botón "Descargar la plantilla (Excel)" de `/listas-de-precios-de-pozo/` (aparece después de dejar los datos). | `seccion` |
| `clic_nav` | Clic en el menú, el logo, "Garantía de 30 días" o un link a otra página del sitio. | `seccion`, `destino` |
| `menu_abierto` | Abre el desplegable "Soluciones" del menú (desde el 04/12/2026). | `menu` (`soluciones`) |
| `faq_abierta` | Abre una pregunta frecuente. Una vez por pregunta y por página. | `pregunta`, `seccion` |
| `pestana_elegida` | Elige una pestaña (`role="tab"`) con clic o con las flechas del teclado. La que viene elegida al cargar no cuenta. Una vez por pestaña y por página. Hoy: el área en "¿Qué te sirve a vos?" de la home (Pozo, Loteos, Usados, Administración, Alquileres). Es el mejor dato para saber qué rubro nos visita. | `pestana` (el texto de la pestaña), `seccion` |

### De la home (`index.html`)

| Evento | Cuándo | Parámetros |
|---|---|---|
| `precios_periodo` | Cambia el selector anual/mensual. Del 04/12/2026 al 15/12/2026, en `/precios/` (ya no existe: lo reemplazó el armador). | `periodo` (`anual` o `mensual`) |
| `demo_pestana` | Solo en la home anterior al 02/12/2026: cambió de pestaña en la demo de Una Sola Lista. | `pestana` (`filtrar`, `aldia`, `historial`, `compartir`, `mercado`) |
| `demo_slider` | Suelta un slider de la demo, no en cada paso, o toca un filtro (desde el rediseño del 05/12/2026). | `control` (`anticipo`, `cuota`, `ambientes` o `zona`), `valor` (USD, o el filtro: "2 ambientes", "Belgrano"), `resultado` ("Entran 4 de 8") |
| `demo_boton` | Solo en la home anterior al 02/12/2026: clic en "Imprimir" o "Compartir por WhatsApp" de la demo. | `destino` (`imprimir` o `compartir_por_whatsapp`) |
| `checklist_visto` | Se abre el popup del checklist. | `motivo` (`mitad_pagina`: se abre solo una vez, al pasar la mitad de la página, en la compu y en el celular; `pestana_lateral`: lo abre la persona desde la pestaña del costado) |
| `checklist_error` | Intenta enviar el checklist con un dato mal. | `campo` (`whatsapp`: es el único dato que pide) |
| `checklist_enviado` | Deja sus datos en el checklist. **Conversión.** | — |
| `checklist_descarga` | Clic en "Descargar el checklist (PDF)". | — |
| `plantilla_inicio` | Primer foco en el formulario de la plantilla de Excel (`/listas-de-precios-de-pozo/`). Una vez por página. | — |
| `plantilla_error` | Intenta pedir la plantilla con un dato mal. | `campo` (`nombre` o `whatsapp`) |
| `plantilla_enviado` | Deja nombre y WhatsApp para la plantilla. El lead llega a "Leads web" con origen `Plantilla`. | — |
| `checklist_cerrado` | Cierra el popup. | `motivo` (`con_datos` o `sin_datos`) |
| `form_inicio` | Entra por primera vez a un campo del formulario final. | — |
| `form_error` | Intenta enviar el formulario con un dato faltante. | `campo` (`nombre` o `whatsapp`) |
| `form_enviado` | Envía el formulario. **Conversión principal.** Desde el 15/12/2026 también lo manda el armador de `/precios/`, con `origen` = `armador`. | `rubro` (qué vende la inmobiliaria; hasta el rediseño de diciembre de 2026 era `desarrolladoras`); en el armador, además, `origen`, `soluciones` (ids separados por coma: `usl`, `crm`, `wa`, `redes`, `videos`, `web`) y `pago` (`mensual`, `unico` o `ver`). Hasta el 15/12/2026, `plan` y `periodo` si antes hizo clic en un plan |
| `armador_solucion` | Marca una solución en el armador de `/precios/` (desde el 15/12/2026). | `solucion` |
| `armador_pago` | Cambia la forma de pago en el armador. | `pago` |
| `armador_datos` | Primer foco en los datos de contacto del armador. Una vez por página. | — |
| `lead_error` | La planilla no confirmó un lead, ni en el reintento. La persona ve un aviso para escribir por WhatsApp. **Si aparece, revisar el Apps Script.** | `origen` (`Formulario`, `Checklist`, `Plantilla` o `Armador`) |
| `agenda_abierta` | Se abre la agenda (Calendly o Google) desde cualquier "Agendá una reunión". Solo si `AGENDA_URL` tiene link. | `seccion` (`link` si llegó con `/#form`, por ejemplo desde el blog), y `plan` y `periodo` si está en una tarjeta de plan |
| `agenda_horario` | Elige día y horario en Calendly. Una vez por página. | — |
| `reunion_agendada` | Confirma la reunión en Calendly. **Conversión principal** junto con `form_enviado`. | — |
| `agenda_cerrada` | Cierra la agenda. | `motivo` (`con_reunion` o `sin_reunion`) |

### Valores de `seccion`

| Valor | Dónde |
|---|---|
| `barra` | Barra superior |
| `inicio` | Hero |
| `el_problema` | El problema |
| `como_funciona` | Cómo funciona |
| `una_sola_lista` | Demo de Una Sola Lista |
| `soluciones` | Las seis soluciones, junto a la grúa 3D |
| `para_quien` | Mapa de áreas de la inmobiliaria |
| `integraciones` | Logos de integraciones |
| `como_empezamos` | Cómo empezamos (instalación y capacitación) |
| `que_hacemos` | Resumen de las tres partes (solo en la home anterior) |
| `crm` | CRM |
| `whatsapp_ia` | WhatsApp con IA |
| `confianza` | Confianza |
| `precios` | Planes y garantía. Desde el 04/12/2026 los planes están en `/precios/`; en la home y en las páginas de producto es la franja con el botón que lleva ahí |
| `preguntas_frecuentes` | Preguntas frecuentes, en la home y en las landings (la sección `#preguntas` se llama así desde el 03/12/2026; entre el 02 y el 03/12 salió como `preguntas`) |
| `formulario` | Cierre y formulario |
| `pie` | Pie |
| `barra_movil` | Botón fijo en el celular |
| `boton_whatsapp` | Botón flotante de WhatsApp, abajo a la derecha |
| `checklist` | Popup del checklist |
| `contacto` | Cierre de `/precios/`, con el botón para agendar |
| `indice` | Índice "En esta página" de las páginas de producto y del blog (desde el 06/12/2026; antes salía vacío en las de producto y como `articulo` en el blog) |

Las secciones con `id` toman ese nombre (con `_` en vez de `-`), salvo las que traduce `NOMBRES` en `analitica.js` (`usl` → `una_sola_lista`, `form` → `formulario`, `preguntas` → `preguntas_frecuentes`). Las secciones sin `id` toman el nombre de su texto chico de arriba (`.eyebrow`). Si el `id` o ese texto cambian, cambia el nombre en GA4: al rediseñar, conservar los `id` o sumarlos a `NOMBRES`.

## Origen de la visita (UTM)

**GA4 toma las UTM solo:** source, medium, campaign, content y term. Están en **Informes → Adquisición**:
- "Adquisición de usuarios" muestra cómo llegó la primera vez.
- "Adquisición de tráfico" muestra cada sesión.

**Para los leads,** `analitica.js` guarda el origen en el navegador y el formulario lo manda a la planilla en dos campos:

| Campo | Qué es | Ejemplo |
|---|---|---|
| `llegada` | Cómo llegó en esta sesión: UTM si hay; si no, el sitio de origen o "directo". | `linkedin / social / lanzamiento` |
| `primera_visita` | Fecha y origen de la primera vez que entró. | `2026-11-19 · whatsapp / mensaje / prospeccion` |

La planilla sigue recibiendo además `vid`, `fuente` y `dispositivo`.

> **Pendiente en el Apps Script:** si el script escribe columnas fijas, hay que sumarle `llegada` y `primera_visita`.

**Para armar links con UTM:** usá siempre minúsculas y los mismos valores. Por ejemplo:

```
https://cmpsolutions.info/?utm_source=whatsapp&utm_medium=mensaje&utm_campaign=prospeccion-nov
https://cmpsolutions.info/?utm_source=linkedin&utm_medium=social&utm_campaign=lanzamiento
```

**Links listos para prospección.** Cambiá `juan` por quien lo manda (`juan`, `lucas` o `pedro`), así se ve qué socio trae cada visita:

| Dónde va | Link |
|---|---|
| LinkedIn: mensaje o InMail a un prospecto | `https://cmpsolutions.info/?utm_source=linkedin&utm_medium=mensaje&utm_campaign=prospeccion&utm_content=juan` |
| LinkedIn: perfil o publicación | `https://cmpsolutions.info/?utm_source=linkedin&utm_medium=social&utm_campaign=perfil&utm_content=juan` |
| WhatsApp: mensaje a un prospecto | `https://cmpsolutions.info/?utm_source=whatsapp&utm_medium=mensaje&utm_campaign=prospeccion&utm_content=juan` |
| Mail a un prospecto (también los de Clay) | `https://cmpsolutions.info/?utm_source=mail&utm_medium=mensaje&utm_campaign=prospeccion&utm_content=juan` |
| Firma de mail | `https://cmpsolutions.info/?utm_source=mail&utm_medium=firma&utm_campaign=firma&utm_content=juan` |

- Para una acción puntual (una lista de Sales Navigator, un evento), cambiá solo `utm_campaign`, por ejemplo `prospeccion-cordoba`.
- En GA4: Adquisición de tráfico, por "Fuente / medio de la sesión" y "Campaña de la sesión". El socio está en "Contenido manual de la sesión".

**UTM que ya usa el sitio:**

| Link | `utm_source` | `utm_medium` | `utm_campaign` |
|---|---|---|---|
| Botón "Mandásela por WhatsApp" de las notas del blog: un broker le pasa la nota a su cliente | `whatsapp` | `compartido` | `nota-broker` |

Para ver cuánta gente llega por esos links: Adquisición de tráfico, filtrado por campaña `nota-broker`.

## Cruzar un lead con su recorrido

1. Cada lead llega a la planilla con `vid`, el id al azar del visitante.
2. En GA4 ese mismo id es la propiedad de usuario `visitante`.
3. Para ver qué hizo esa persona: **Explorar → Exploración libre**, con la dimensión "visitante" y un filtro por ese valor. También sirve **Explorar → Exploración de usuario**.

A GA4 nunca le mandamos nombre, mail ni WhatsApp: lo prohíben los términos de Google.

## Configuración de GA4 (una sola vez)

**Hecho el 25/11/2026:** pasos 1 a 5, y el 6 en modo prueba. **29/11/2026:** filtro "Internal Traffic" activo. Falta vincular Search Console (paso 7) y dar acceso a Juan y a `equipo@cmpsolutions.info`.

**Limpieza del 03/12/2026 (hecha):** se apagó el scroll de la medición mejorada (paso 2), se sacaron `close_convert_lead` y `qualify_lead` de los eventos clave (paso 4), se creó la dimensión "Rubro" y "Pestaña demo" pasó a llamarse "Pestaña" (paso 5). El filtro "Pruebas locales" **no se activó** (paso 6): en modo prueba no había marcado ningún evento, porque `debug_mode` nunca salía. Desde ese día la compu y el equipo no le mandan nada a GA4, así que ya no hace falta.

1. **Propiedad:** "CMP Solutions web", creada el 24/11/2026, con zona horaria Argentina, moneda USD y flujo web `https://cmpsolutions.info`. El ID de medición va en `GA_ID`, en `analitica.js`.
2. **Medición mejorada** (Flujos de datos → el flujo → Medición mejorada):
   - apagar **Interacciones con formularios** (los formularios se miden con `form_*` y `checklist_*`);
   - apagar **Clics de salida** (ver "Automáticos de GA4");
   - apagar **Desplazamientos** (el `scroll` repite `scroll_profundidad`);
   - dejar prendido el resto.
3. **Retención de datos:** Administrar → Recopilación y modificación de datos → Retención de datos → **14 meses**. Viene en 2, y las exploraciones más viejas se pierden.
4. **Eventos clave** (Administrar → Eventos): `form_enviado`, `checklist_enviado`, `plantilla_enviado`, `clic_whatsapp` y `reunion_agendada`, sin valor predeterminado (GA4 propone USD 1 y eso inventa ingresos). `plantilla_enviado` y `reunion_agendada` se marcan con la estrella cuando llegue el primero: GA4 no deja marcar un evento que todavía no recibió. Ningún otro: `close_convert_lead` y `qualify_lead` los crea GA4 solo y no los mandamos; `purchase` viene de fábrica y no se puede sacar. `clic_whatsapp` es interés, no un lead: el lead real se ve en la planilla. `clic_mail` (desde el 06/12/2026) es lo mismo que `clic_whatsapp`: si se lo quiere como evento clave, se marca cuando llegue el primero.
5. **Dimensiones personalizadas** (Administrar → Definiciones personalizadas → Crear dimensión). Sin esto, los parámetros no aparecen en los informes. Cada una con su nombre exacto:

| Nombre a mostrar | Alcance | Parámetro |
|---|---|---|
| Sección | Evento | `seccion` |
| Plan | Evento | `plan` |
| Período | Evento | `periodo` |
| Destino | Evento | `destino` |
| Pestaña (hasta el 03/12/2026, "Pestaña demo") | Evento | `pestana` |
| Control demo | Evento | `control` |
| Valor demo | Evento | `valor` |
| Resultado demo | Evento | `resultado` |
| Pregunta | Evento | `pregunta` |
| Campo con error | Evento | `campo` |
| Motivo | Evento | `motivo` |
| Profundidad scroll | Evento | `porcentaje` |
| Segundos activo | Evento | `segundos` |
| Desarrolladoras | Evento | `desarrolladoras` (histórico) |
| Rubro | Evento | `rubro` (la home lo manda desde el 03/12/2026; sin esta dimensión no se ve) |
| Origen del lead | Evento | `origen` |
| Visitante | Usuario | `visitante` |

6. **Filtros de datos** (Administrar → Recopilación y modificación de datos → Filtros de datos):
   - "Pruebas locales" (tráfico de desarrolladores) queda en **modo prueba** y no se activa: desde el 03/12/2026 la compu no manda nada (ver "Pruebas en la compu").
   - **"Internal Traffic"** está activo desde el 29/11/2026. Descarta los eventos con `traffic_type=internal`, que `analitica.js` ya no manda (ver "Visitas del equipo"); se deja prendido por si algún día se definen IP internas en la etiqueta de Google.
7. **Search Console:** vincularla desde Administrar → Vínculos de productos, cuando esté verificada.

## Dónde mirar cada cosa en GA4

| Pregunta | Dónde |
|---|---|
| ¿Cuánta gente entra y de dónde viene? | Informes → Adquisición → Adquisición de tráfico (fuente / medio / campaña). Mirar "Sesiones con interacción", no "Sesiones": así no cuentan los bots |
| ¿Qué rubro nos visita? | Exploración libre: `pestana_elegida` por "Pestaña" (las áreas de "¿Qué te sirve a vos?"), y `form_enviado` por "Rubro" |
| ¿De qué campaña vienen los leads? | Misma pantalla; elegí `form_enviado` en la columna "Eventos clave" |
| ¿Qué está pasando ahora? | Informes → Tiempo real |
| ¿Hasta dónde llegan en la página? | Explorar → Exploración libre: evento `seccion_vista` por "Sección", o `scroll_profundidad` por "Profundidad scroll" |
| Embudo de la home | Explorar → Exploración de embudo: `page_view` → `seccion_vista` (una_sola_lista) → `page_view` de `/precios/` (hasta el 03/12/2026, `seccion_vista` de precios) → `clic_cta` → `form_inicio` → `form_enviado` → `clic_whatsapp` |
| ¿Cuántos quieren ver los precios? | Informes → Páginas y pantallas, `/precios/` (usuarios activos). De dónde llegan: `clic_nav` con `destino` `/precios/`, por `seccion` |
| ¿Qué plan les interesa? ¿Anual o mensual? | Exploración libre: `clic_cta` y `form_enviado` por "Plan" y "Período"; `precios_periodo` por "Período" |
| ¿Usan la demo? ¿Con qué presupuesto? | Exploración libre: `demo_slider` por "Control demo", "Valor demo" y "Resultado demo" (y `demo_pestana` por "Pestaña", hasta el 02/12/2026) |
| ¿Qué preguntas abren? | Exploración libre: `faq_abierta` por "Pregunta" |
| ¿Qué notas del blog comparten los brokers? | Exploración libre: `compartir_nota` por "Ruta de la página". Las visitas que traen esos links están en la campaña `nota-broker`. |
| ¿Dónde se traban en el formulario? | `form_inicio` contra `form_enviado`; `form_error` por "Campo con error" |
| ¿Funciona el popup del checklist? | `checklist_visto` por "Motivo" → `checklist_enviado` → `checklist_descarga`; `checklist_cerrado` por "Motivo" |
| ¿Cuánto tiempo se quedan? | Informes → Interacción → Páginas (tiempo de interacción promedio), y `tiempo_activo` por "Segundos activo" |
| ¿Qué hizo un lead puntual? | Explorar → Exploración libre filtrada por "Visitante" = el `vid` de la planilla |
| Probar cambios | La consola del navegador en localhost; ya publicado, Informes → Tiempo real desde un navegador sin marca de equipo |

**Tiempos de GA4:**
- Los informes estándar tardan hasta 24-48 h en completarse.
- Tiempo real es inmediato.
- Las dimensiones personalizadas solo muestran datos desde que se crean, no hacia atrás.
