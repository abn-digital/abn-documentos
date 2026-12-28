(function () {
  'use strict';
  var raiz = document.documentElement;

  // ---------- visor: una slide a la vez, escalada a la pantalla ----------
  // Flechas, espacio, deslizar o los botones; F para pantalla completa; #n en la dirección abre la slide n.
  var slides = [].slice.call(document.querySelectorAll('.slide')), n = slides.length, cur = -1;
  var ctl = document.getElementById('ctl'), cont = document.getElementById('cont'), t = null;

  function escala() { raiz.style.setProperty('--s', Math.min(window.innerWidth / 1600, window.innerHeight / 900)); }
  function ir(i) {
    i = Math.max(0, Math.min(n - 1, i));
    if (i === cur) return;
    slides.forEach(function (s, j) {
      var on = j === i;
      s.classList.toggle('on', on);
      s.setAttribute('aria-hidden', on ? 'false' : 'true');
      if (on) s.removeAttribute('inert'); else s.setAttribute('inert', '');
    });
    cur = i;
    cont.textContent = (i + 1) + ' / ' + n;
    raiz.style.setProperty('--p', n > 1 ? i / (n - 1) : 1);
    try { history.replaceState(null, '', '#' + (i + 1)); } catch (e) { /* algunos visores no dejan tocar la dirección */ }
  }
  function desdeHash() { var h = parseInt(location.hash.slice(1), 10); ir(isNaN(h) ? 0 : h - 1); }
  function pantalla() {
    if (document.fullscreenElement) { if (document.exitFullscreen) document.exitFullscreen(); }
    else if (raiz.requestFullscreen) raiz.requestFullscreen().catch(function () {});
  }
  function mostrar() { ctl.classList.add('vivo'); clearTimeout(t); t = setTimeout(function () { ctl.classList.remove('vivo'); }, 2200); }

  // ---------- selector: botones que muestran un [data-panel] de la misma slide ----------
  [].forEach.call(document.querySelectorAll('.selector'), function (sel) {
    var slide = sel.closest('.slide') || document;
    var botones = [].slice.call(sel.querySelectorAll('button[data-ver]'));
    function ver(v) {
      botones.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-ver') === v ? 'true' : 'false'); });
      [].forEach.call(slide.querySelectorAll('[data-panel]'), function (p) { p.hidden = p.getAttribute('data-panel') !== v; });
    }
    sel.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-ver]');
      if (b) ver(b.getAttribute('data-ver'));
    });
    var activo = sel.querySelector('button[aria-pressed="true"]') || botones[0];
    if (activo) ver(activo.getAttribute('data-ver'));
  });

  // ---------- mapas: al pasar por un país o tocar su botón, el panel muestra su dato ----------
  [].forEach.call(document.querySelectorAll('.mapa[data-unidad]'), function (mapa) {
    var slide = mapa.closest('.slide') || document;
    var unidad = (mapa.getAttribute('data-unidad') || '').split(',');
    var pin = mapa.querySelector('.pin');
    var panel = slide.querySelector('.mapa-panel');
    var actual = null;
    function elegir(iso) {
      var p = mapa.querySelector('.pa[data-p="' + iso + '"]');
      if (!p || iso === actual) return;
      actual = iso;
      [].forEach.call(mapa.querySelectorAll('.pa[data-p]'), function (x) { x.classList.toggle('on', x === p); });
      [].forEach.call(slide.querySelectorAll('.mapa-chips button[data-p]'), function (b) {
        b.setAttribute('aria-pressed', b.getAttribute('data-p') === iso ? 'true' : 'false');
      });
      if (pin) { pin.style.setProperty('--x', p.getAttribute('data-cx') + 'px'); pin.style.setProperty('--y', p.getAttribute('data-cy') + 'px'); pin.style.display = ''; }
      if (!panel) return;
      var v = p.getAttribute('data-v');
      panel.querySelector('.mapa-pais').textContent = p.getAttribute('data-n');
      var valor = panel.querySelector('.mapa-valor');
      valor.textContent = '';
      if (v) {
        var b = document.createElement('b');
        b.textContent = v;
        valor.appendChild(b);
        valor.appendChild(document.createTextNode(' ' + (v === '1' ? unidad[0] : (unidad[1] || unidad[0]))));
      }
      var det = panel.querySelector('.mapa-detalle');
      if (det) {
        det.textContent = '';
        var tpl = slide.querySelector('template[data-pais="' + iso + '"]');
        if (tpl) det.appendChild(tpl.content.cloneNode(true));
      }
    }
    var on = mapa.querySelector('.pa.on');
    actual = on ? on.getAttribute('data-p') : null;
    if (actual) { var a = actual; actual = null; elegir(a); }
    slide.addEventListener('mouseover', function (e) {
      var x = e.target.closest && e.target.closest('.pa[data-p]');
      if (x && mapa.contains(x)) elegir(x.getAttribute('data-p'));
    });
    slide.addEventListener('click', function (e) {
      var x = e.target.closest && e.target.closest('[data-p]');
      if (x) elegir(x.getAttribute('data-p'));
    });
  });

  // ---------- revisión: con #revisar en la dirección, marca lo que pisa el pie o se sale de la slide ----------
  // La usa revisar.py con Chrome sin pantalla; deja el resultado en data-revision.
  function revisar() {
    var res = [];
    slides.forEach(function (s, i) {
      var r = s.getBoundingClientRect(), k = r.width / 1600, malos = [];
      [].forEach.call(s.querySelectorAll('*'), function (e) {
        if (e.closest('.pie,.globo,.con-mapa > .mapa,.ctl,template,svg')) return;
        var b = e.getBoundingClientRect();
        if (!b.width || !b.height) return;
        var abajo = (b.bottom - r.top) / k, derecha = (b.right - r.left) / k;
        if (abajo > 812) malos.push('pisa el pie: ' + (e.className || e.tagName) + ' «' + (e.textContent || '').trim().slice(0, 40) + '»');
        else if (derecha > 1548) malos.push('se sale por la derecha: ' + (e.className || e.tagName) + ' «' + (e.textContent || '').trim().slice(0, 40) + '»');
      });
      [].forEach.call(s.querySelectorAll('h1,h2,h3,h4,p,li,b,span,td,th'), function (e) {
        if (e.closest('.pie,.globo,svg,.fila-n')) return;
        if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'visible') malos.push('texto cortado: «' + e.textContent.trim().slice(0, 40) + '»');
      });
      if (malos.length) res.push({ slide: i + 1, nombre: s.getAttribute('aria-label'), problemas: malos.filter(function (m, j) { return malos.indexOf(m) === j; }).slice(0, 6) });
    });
    raiz.setAttribute('data-revision', JSON.stringify(res));
  }

  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var k = e.key, enBoton = e.target.closest && e.target.closest('button');
    if ((k === ' ' || k === 'Enter') && enBoton) return;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { e.preventDefault(); ir(cur + 1); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); ir(cur - 1); }
    else if (k === 'Home') { e.preventDefault(); ir(0); }
    else if (k === 'End') { e.preventDefault(); ir(n - 1); }
    else if (k === 'f' || k === 'F') pantalla();
  });
  document.getElementById('ant').addEventListener('click', function () { ir(cur - 1); });
  document.getElementById('sig').addEventListener('click', function () { ir(cur + 1); });
  document.getElementById('full').addEventListener('click', pantalla);
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; mostrar(); }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) ir(cur + (dx < 0 ? 1 : -1));
  });
  document.addEventListener('mousemove', mostrar);
  window.addEventListener('resize', escala);
  window.addEventListener('hashchange', desdeHash);
  escala();
  if (location.hash === '#revisar') {
    ir(0);
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () { setTimeout(revisar, 200); });
  } else desdeHash();
  mostrar();
})();
