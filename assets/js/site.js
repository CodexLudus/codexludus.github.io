// Codex Ludus: modo claro/oscuro y botón de volver arriba (comunes a toda la web)
(function () {
  var root = document.documentElement;
  var media = window.matchMedia('(prefers-color-scheme: dark)');

  function actual() {
    return root.dataset.theme || (media.matches ? 'dark' : 'light');
  }

  // Comentarios (giscus): que sigan el mismo modo que la web
  function giscus(tema) {
    var f = document.querySelector('iframe.giscus-frame');
    if (f && f.contentWindow) {
      f.contentWindow.postMessage({ giscus: { setConfig: { theme: tema } } }, 'https://giscus.app');
    }
  }

  // Botón de modo
  var btn = document.querySelector('.theme-toggle');
  function pintar() {
    if (!btn) return;
    var oscuro = actual() === 'dark';
    btn.setAttribute('aria-label', oscuro ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro');
    btn.setAttribute('title', oscuro ? 'Modo claro' : 'Modo oscuro');
    btn.dataset.mode = oscuro ? 'dark' : 'light';
  }
  if (btn) {
    btn.hidden = false;
    btn.addEventListener('click', function () {
      var nuevo = actual() === 'dark' ? 'light' : 'dark';
      root.dataset.theme = nuevo;
      try { localStorage.setItem('theme', nuevo); } catch (e) {}
      pintar();
      giscus(nuevo);
    });
    media.addEventListener('change', pintar);
    pintar();
  }
  window.addEventListener('message', function (e) {
    if (e.origin === 'https://giscus.app' && root.dataset.theme) giscus(root.dataset.theme);
  });

  // Volver arriba
  var arriba = document.createElement('button');
  arriba.type = 'button';
  arriba.className = 'to-top';
  arriba.setAttribute('aria-label', 'Volver arriba');
  arriba.title = 'Volver arriba';
  arriba.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 5l-7 7m7-7l7 7M12 5v14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  document.body.appendChild(arriba);
  var suave = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  arriba.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: suave ? 'smooth' : 'auto' });
  });
  var visible = false;
  function revisar() {
    var mostrar = window.scrollY > 700;
    if (mostrar !== visible) { visible = mostrar; arriba.classList.toggle('show', mostrar); }
  }
  window.addEventListener('scroll', revisar, { passive: true });
  revisar();

  // Compartir (artículos): copiar enlace y menú de compartir del sistema si el navegador lo tiene
  document.querySelectorAll('.share .copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = b.dataset.copy, txt = b.textContent;
      function ok() { b.textContent = 'Enlace copiado'; setTimeout(function () { b.textContent = txt; }, 2000); }
      if (navigator.clipboard) { navigator.clipboard.writeText(t).then(ok, function () { prompt('Copia el enlace:', t); }); }
      else { prompt('Copia el enlace:', t); }
    });
  });
  if (navigator.share) {
    document.querySelectorAll('.share-native').forEach(function (b) {
      b.hidden = false;
      b.addEventListener('click', function () {
        navigator.share({ title: b.dataset.title, url: b.dataset.url }).catch(function () {});
      });
    });
  }
})();
