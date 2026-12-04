/* Menú desplegable de "Soluciones". Con mouse se abre al pasar; con toque o teclado, con el botón. Escape lo cierra. */
(function(){
  'use strict';
  var m = document.querySelector('.menu'); if (!m) return;
  var b = m.querySelector('.menu-b'), t = 0, desde = 0;
  function poner(si){
    clearTimeout(t);
    if (si === m.classList.contains('abierto')) return;
    m.classList.toggle('abierto', si); b.setAttribute('aria-expanded', si ? 'true' : 'false');
    if (si) { desde = Date.now(); if (window.cmpTrack) window.cmpTrack('menu_abierto', { menu: 'soluciones' }); }
  }
  m.addEventListener('pointerenter', function(e){ if (e.pointerType === 'mouse') poner(true); });
  m.addEventListener('pointerleave', function(e){ if (e.pointerType === 'mouse') t = setTimeout(function(){ poner(false); }, 180); });
  m.addEventListener('pointerenter', function(){ clearTimeout(t); });
  /* Si lo acaba de abrir el mouse al pasar, el clic no lo cierra */
  b.addEventListener('click', function(){ if (m.classList.contains('abierto') && Date.now() - desde < 400) return; poner(!m.classList.contains('abierto')); });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && m.classList.contains('abierto')) { poner(false); b.focus(); } });
  document.addEventListener('pointerdown', function(e){ if (!m.contains(e.target)) poner(false); });
  m.addEventListener('focusout', function(e){ if (e.relatedTarget && !m.contains(e.relatedTarget)) poner(false); });
  m.addEventListener('click', function(e){ if (e.target.closest('a')) poner(false); });
})();
