document.documentElement.classList.add('js');
// Pestañas de tratamientos.
document.querySelectorAll('.pestanas').forEach(function (p) {
  var tabs = p.querySelectorAll('[role=tab]'), panes = p.querySelectorAll('[role=tabpanel]');
  function ver(i) { tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; panes[k].hidden = k !== i; }); }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { ver(i); });
    t.addEventListener('keydown', function (e) { var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { var n = (i + d + tabs.length) % tabs.length; ver(n); tabs[n].focus(); } });
  });
  ver(0);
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
// Mapa de Google en contacto: es de un tercero, así que solo se carga cuando la visita lo pide.
document.querySelectorAll('[data-mapa]').forEach(function (m) {
  var b = m.querySelector('[data-mapa-cargar]');
  if (!b) return;
  b.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = m.getAttribute('data-mapa'); f.title = 'Mapa de Clínica Antü en Google Maps';
    f.width = 600; f.height = 400; f.setAttribute('allowfullscreen', ''); f.referrerPolicy = 'no-referrer-when-downgrade';
    m.textContent = ''; m.appendChild(f); m.classList.add('mapa--cargado');
  });
});
