document.documentElement.classList.add('js');
// Menú del celular: se cierra al elegir, al tocar fuera o con Escape.
document.querySelectorAll('details.menu').forEach(function (m) {
  function cerrar() { m.open = false; }
  m.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', cerrar); });
  document.addEventListener('click', function (e) { if (m.open && !m.contains(e.target)) cerrar(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && m.open) { cerrar(); m.querySelector('summary').focus(); } });
});
// Pestañas de tratamientos.
document.querySelectorAll('.pestanas').forEach(function (p) {
  var tabs = p.querySelectorAll('[role=tab]'), panes = p.querySelectorAll('[role=tabpanel]');
  function ver(i) { tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; panes[k].hidden = k !== i; }); }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { ver(i); });
    t.addEventListener('keydown', function (e) { var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { var n = (i + d + tabs.length) % tabs.length; ver(n); tabs[n].focus(); } });
  });
  ver(0);
  p.classList.add('lista');
});
// Selector «¿Qué te interesa?»: va directo a la reserva de ese tratamiento.
document.querySelectorAll('[data-agenda]').forEach(function (f) {
  f.addEventListener('submit', function (e) { e.preventDefault(); var v = f.querySelector('select').value; var a = document.createElement('a'); a.href = v; document.body.appendChild(a); a.click(); });
});
// Botón fijo del celular: aparece cuando el botón de la portada ya no se ve.
(function () {
  var fijo = document.querySelector('.fijo'), ancla = document.querySelector('.portada .btn');
  if (!fijo) return;
  if (!ancla || !('IntersectionObserver' in window)) { fijo.classList.add('ver'); return; }
  new IntersectionObserver(function (e) { fijo.classList.toggle('ver', !e[0].isIntersecting && e[0].boundingClientRect.top < 0); }).observe(ancla);
})();
// Pasa las UTM con que llegó la visita (por ejemplo desde un anuncio) al link de agendar,
// para que el panel sepa de dónde vino cada evaluación.
(function () {
  var q = new URLSearchParams(location.search), llevar = {};
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'fbclid', 'gclid'].forEach(function (k) {
    if (q.get(k)) llevar[k] = q.get(k);
  });
  try {
    if (Object.keys(llevar).length) sessionStorage.setItem('antu_utm', JSON.stringify(llevar));
    else llevar = JSON.parse(sessionStorage.getItem('antu_utm') || '{}');
  } catch (e) {}
  if (!Object.keys(llevar).length) return;
  document.querySelectorAll('a[href*="hooku.pro/reserva"]').forEach(function (a) {
    var u = new URL(a.href);
    Object.keys(llevar).forEach(function (k) { u.searchParams.set(k, llevar[k]); });
    a.href = u.toString();
  });
})();
// Consentimiento de cookies. Ningún script ni iframe de terceros (píxel de Meta, Analytics, TikTok,
// Hotjar, mapas, videos) se carga sin permiso. Se escriben así y este código los activa al aceptar:
//   <script type="text/plain" data-consentimiento="publicidad" data-src="https://..."></script>
//   <script type="text/plain" data-consentimiento="analitica">código en línea</script>
//   <iframe data-consentimiento="analitica" data-src="https://..."></iframe>
// Si la página no tiene ninguno, el aviso no aparece. El enlace «Preferencias de cookies» del pie
// lo abre siempre. Si se agrega un tipo nuevo, sube VERSION para volver a preguntar.
(function () {
  var CLAVE = 'antu_consentimiento', VERSION = 1;
  var TIPOS = [
    ['analitica', 'Analítica', 'Cuenta cuántas personas visitan la web y qué páginas leen.'],
    ['publicidad', 'Publicidad', 'Mide los anuncios de la clínica en Meta, Google o TikTok.']
  ];
  var BORRAR = /^(_ga|_gid|_gat|_gcl|_fbp|_fbc|_tt|_ttp|_hj)/;
  var caja;
  function pendientes() { return document.querySelectorAll('[data-consentimiento]'); }
  function leer() { try { var v = JSON.parse(localStorage.getItem(CLAVE)); return v && v.v === VERSION ? v : null; } catch (e) { return null; } }
  function activar(el) {
    if (el.tagName === 'SCRIPT') {
      var s = document.createElement('script');
      if (el.dataset.src) s.src = el.dataset.src; else s.text = el.text;
      s.async = true; el.parentNode.replaceChild(s, el);
    } else { el.src = el.dataset.src; el.removeAttribute('data-consentimiento'); }
  }
  function aplicar(v) {
    Array.prototype.forEach.call(pendientes(), function (el) { if (v && v[el.dataset.consentimiento]) activar(el); });
  }
  function borrarCookies() {
    var host = location.hostname, dom = host.split('.').slice(-2).join('.');
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!BORRAR.test(n)) return;
      [host, '.' + host, '.' + dom].forEach(function (d) { document.cookie = n + '=; Max-Age=0; path=/; domain=' + d; });
      document.cookie = n + '=; Max-Age=0; path=/';
    });
  }
  function guardar(eleccion) {
    var antes = leer() || {}, v = { v: VERSION, fecha: new Date().toISOString() }, quito = false;
    TIPOS.forEach(function (t) { v[t[0]] = !!eleccion[t[0]]; if (antes[t[0]] && !v[t[0]]) quito = true; });
    try { localStorage.setItem(CLAVE, JSON.stringify(v)); } catch (e) {}
    cerrar();
    if (quito) { borrarCookies(); location.reload(); return; } // lo ya cargado solo se apaga recargando
    aplicar(v);
    document.dispatchEvent(new CustomEvent('antu:consentimiento', { detail: estado() }));
  }
  function cerrar() { if (caja) { caja.remove(); caja = null; } document.documentElement.classList.remove('cookies-abierto'); }
  function estado() { var v = leer() || {}, o = {}; TIPOS.forEach(function (t) { o[t[0]] = !!v[t[0]]; }); return o; }
  // Para otros scripts propios: window.antuConsentimiento() y el evento «antu:consentimiento».
  window.antuConsentimiento = estado;
  function todos(si) { var o = {}; TIPOS.forEach(function (t) { o[t[0]] = si; }); return o; }
  function abrir(desdePie) {
    cerrar();
    var v = leer() || {}, hay = pendientes().length > 0;
    caja = document.createElement('div');
    caja.className = 'cookies';
    caja.setAttribute('role', 'dialog');
    caja.setAttribute('aria-labelledby', 'cookies-t');
    var html = '<div class="envoltura"><p class="cookies__tit" id="cookies-t">Cookies</p>';
    if (!hay) {
      html += '<p>Hoy esta web no usa cookies de analítica ni de publicidad. Si algún día las usamos, te preguntaremos antes. <a href="/política-de-cookies/">Política de cookies</a></p>' +
        '<div class="cookies__botones"><button type="button" class="btn--par" data-c="cerrar">Cerrar</button></div>';
    } else {
      html += '<p>Usamos cookies de analítica y de publicidad solo si aceptas. Las necesarias para que la web funcione no se pueden apagar. <a href="/política-de-cookies/">Política de cookies</a></p>' +
        '<fieldset class="cookies__tipos"' + (desdePie ? '' : ' hidden') + '><legend class="oculto">Elegir por tipo</legend>' +
        '<label><input type="checkbox" checked disabled> <span><strong>Necesarias</strong>: siempre activas.</span></label>' +
        TIPOS.map(function (t) { return '<label><input type="checkbox" name="' + t[0] + '"' + (v[t[0]] ? ' checked' : '') + '> <span><strong>' + t[1] + '</strong>: ' + t[2] + '</span></label>'; }).join('') +
        '</fieldset><div class="cookies__botones">' +
        '<button type="button" class="btn--par" data-c="rechazar">Rechazar</button>' +
        '<button type="button" class="btn--par" data-c="aceptar">Aceptar</button>' +
        '<button type="button" class="btn--par" data-c="guardar"' + (desdePie ? '' : ' hidden') + '>Guardar elección</button>' +
        '<button type="button" class="enlace" data-c="elegir"' + (desdePie ? ' hidden' : '') + '>Elegir por tipo</button></div>';
    }
    caja.innerHTML = html + '</div>';
    caja.addEventListener('click', function (e) {
      var c = e.target.closest('[data-c]'); if (!c) return;
      var a = c.dataset.c;
      if (a === 'cerrar') cerrar();
      else if (a === 'rechazar') guardar(todos(false));
      else if (a === 'aceptar') guardar(todos(true));
      else if (a === 'elegir') { caja.querySelector('fieldset').hidden = false; caja.querySelector('[data-c=guardar]').hidden = false; c.hidden = true; caja.querySelector('input[name]').focus(); }
      else if (a === 'guardar') { var o = {}; TIPOS.forEach(function (t) { o[t[0]] = caja.querySelector('input[name=' + t[0] + ']').checked; }); guardar(o); }
    });
    document.body.appendChild(caja);
    document.documentElement.classList.add('cookies-abierto');
    if (desdePie) caja.querySelector('button').focus();
  }
  document.querySelectorAll('[data-cookies]').forEach(function (b) { b.addEventListener('click', function () { abrir(true); }); });
  var v = leer();
  if (v) aplicar(v); else if (pendientes().length) abrir(false);
})();
