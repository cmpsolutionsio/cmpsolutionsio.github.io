/* Agenda de reuniones de cmpsolutions.info: cada "Quiero mi comparativo" (links a #form o /#form) abre la agenda
   en un diálogo, sin salir de la página. Va en el <head> de cada página: <script src="/agenda.js" defer></script>
   Plan de medición (eventos agenda_*): _docs/plan-de-medicion.md

   - El diálogo y sus estilos los arma este archivo: las páginas no necesitan nada más.
   - El iframe de la agenda se carga recién la primera vez que alguien la abre.
   - Con Calendly, la reunión guarda las UTM de la visita y la página recibe los avisos de horario elegido y reunión agendada.
   - Si este archivo no carga, los links siguen llevando al formulario de la home. */
(function(){
  'use strict';
  /* CONFIGURAR: link de la agenda: Calendly (https://calendly.com/...) o una página de citas de Google Calendar.
     Vacío = los links llevan al formulario de la home, como antes. Si cambia de servicio, actualizar privacidad.html. */
  var AGENDA_URL = 'https://calendly.com/cmp-solutions/comparativo';
  if (!AGENDA_URL) return;

  var dlgOk = typeof HTMLDialogElement === 'function' && 'showModal' in HTMLDialogElement.prototype;
  if (!dlgOk) return;
  function host(u){ try { return new URL(u).hostname; } catch(e){ return ''; } }
  var calendly = /(^|\.)calendly\.com$/i.test(host(AGENDA_URL));
  function track(ev, p, unaVez){
    if (unaVez) { track.hechos = track.hechos || {}; if (track.hechos[ev]) return; track.hechos[ev] = 1; }
    if (window.cmpTrack) window.cmpTrack(ev, p || {});
  }
  function guardar(k, v){ try { localStorage.setItem(k, v); } catch(e){} }

  var css = [
    'dialog#agenda{border:0;padding:0;border-radius:18px;width:min(1000px,calc(100vw - 32px));max-width:none;height:min(780px,calc(100dvh - 32px));max-height:none;background:#fff;color:var(--ink,#0B1020);box-shadow:0 40px 100px rgba(0,0,0,.5);overflow:hidden}',
    'dialog#agenda[open]{display:flex;flex-direction:column;animation:ag-in .35s cubic-bezier(.2,.7,.2,1)}',
    'dialog#agenda::backdrop{background:rgba(11,16,32,.72);backdrop-filter:blur(3px)}',
    '@keyframes ag-in{from{opacity:0;transform:translateY(24px) scale(.97)}to{opacity:1;transform:none}}',
    '.ag-top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 10px 10px 24px;border-bottom:1px solid var(--line,#DCDAD0)}',
    '.ag-top h3{margin:0;font:700 20px var(--display,system-ui,sans-serif);letter-spacing:-.01em}',
    '.ag-x{flex:none;width:44px;height:44px;border:0;border-radius:50%;background:transparent;color:var(--ink,#0B1020);font-size:26px;line-height:1;cursor:pointer}',
    '.ag-x:hover{background:var(--blue-soft,#E9EDFF)}',
    '.ag-body{position:relative;flex:1;min-height:0}',
    '.ag-body iframe{position:absolute;inset:0;width:100%;height:100%;border:0}',
    '.ag-load{position:absolute;inset:0;margin:0;display:flex;align-items:center;justify-content:center;color:var(--muted,#4A5266)}',
    '.ag-pie{margin:0;padding:10px 24px;border-top:1px solid var(--line,#DCDAD0);font-size:14px;color:var(--muted,#4A5266)}',
    '.ag-pie a{color:var(--blue,#2B50FF)}',
    '@media (max-width:760px){dialog#agenda{width:100vw;height:100dvh;border-radius:0}}',
    '@media (prefers-reduced-motion:reduce){dialog#agenda[open]{animation:none}}'
  ].join('\n');

  var dlg, frame;
  function armar(){
    if (dlg) return;
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    dlg = document.createElement('dialog');
    dlg.id = 'agenda'; dlg.setAttribute('aria-labelledby', 'agenda-t');
    dlg.innerHTML = '<div class="ag-top"><h3 id="agenda-t">Elegí día y horario</h3><button type="button" class="ag-x" aria-label="Cerrar">×</button></div>' +
      '<div class="ag-body"><p class="ag-load">Cargando la agenda…</p><iframe title="Agenda de CMP Solutions"></iframe></div>' +
      '<p class="ag-pie">¿No carga? <a class="ag-link" target="_blank" rel="noopener">Abrí la agenda en otra pestaña</a> o escribinos por <a href="https://wa.me/5491158714730" target="_blank" rel="noopener">WhatsApp</a>.</p>';
    document.body.appendChild(dlg);
    frame = dlg.querySelector('iframe');
    dlg.querySelector('.ag-link').href = AGENDA_URL;
    frame.addEventListener('load', function(){ dlg.querySelector('.ag-load').hidden = true; });
    dlg.querySelector('.ag-x').addEventListener('click', function(){ dlg.close(); });
    dlg.addEventListener('click', function(e){ if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function(){ track('agenda_cerrada', { motivo: agendada ? 'con_reunion' : 'sin_reunion' }); });
  }

  function url(){
    var u = new URL(AGENDA_URL);
    if (calendly) { u.searchParams.set('embed_domain', location.hostname); u.searchParams.set('embed_type', 'Inline'); u.searchParams.set('hide_gdpr_banner', '1'); }
    else u.searchParams.set('gv', 'true');
    /* La reunión queda con el mismo origen (UTM) con el que llegó la visita. */
    try { var q = new URLSearchParams(location.search); ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'].forEach(function(k){ var v = q.get(k); if (v) u.searchParams.set(k, v.slice(0, 100)); }); } catch(e){}
    return u.toString();
  }

  var agendada = false;
  function abrir(seccion, extra){
    armar();
    if (dlg.open) return;
    Array.prototype.forEach.call(document.querySelectorAll('dialog[open]'), function(d){ d.close(); });
    if (!frame.getAttribute('src')) frame.src = url();
    try { dlg.showModal(); } catch(e){ location.href = AGENDA_URL; return; }
    var p = { seccion: seccion || '' };
    if (extra) { p.plan = extra.plan; p.periodo = extra.periodo; }
    track('agenda_abierta', p);
  }
  window.cmpAgenda = { abrir: abrir };

  /* Cualquier link al formulario de la home abre la agenda. */
  var FORM = /^(https:\/\/cmpsolutions\.info)?\/?#form$/;
  document.addEventListener('click', function(e){
    if (e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a || !FORM.test(a.getAttribute('href'))) return;
    e.preventDefault();
    var plan = a.closest('[data-plan]'), extra = null;
    if (plan) { var b = document.querySelector('#bill [aria-pressed="true"]'); extra = { plan: plan.getAttribute('data-plan'), periodo: b ? b.getAttribute('data-p') : '' }; }
    abrir(window.cmpSeccion ? window.cmpSeccion(a) : '', extra);
  });

  /* Calendly avisa por postMessage cuando eligen horario y cuando agendan. */
  window.addEventListener('message', function(e){
    if (!calendly || !/(^|\.)calendly\.com$/i.test(host(e.origin))) return;
    var ev = e.data && e.data.event; if (typeof ev !== 'string') return;
    if (ev === 'calendly.date_and_time_selected') track('agenda_horario', {}, true);
    if (ev === 'calendly.event_scheduled' && !agendada) { agendada = true; guardar('lead', '1'); track('reunion_agendada'); }
  });

  /* En el cierre de la home, la agenda pasa a ser el botón principal y el formulario queda para quien prefiere que le escriban. */
  var alt = document.getElementById('agenda-alt');
  if (alt) {
    alt.hidden = false;
    var enviar = document.querySelector('#lead button[type="submit"]');
    if (enviar) { enviar.textContent = 'Que me escriban'; enviar.className = 'btn line'; }
  }

  /* Los "Quiero mi comparativo" de otras páginas que llegan como /#form abren la agenda directo. */
  if (location.hash === '#form') abrir('link');
})();
