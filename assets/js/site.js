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
    var texto = oscuro ? 'Encender la luz' : 'Apagar la luz';
    btn.setAttribute('aria-label', texto);
    btn.setAttribute('title', texto);
    var rotulo = btn.querySelector('span');
    if (rotulo) rotulo.textContent = texto;
    document.dispatchEvent(new Event('cl-luz'));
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
  // Pie animado: un personaje de píxeles corre por un carril y le pasan cosas al azar
  // (saltos, monedas, enemigos, murciélagos, sprints, pausas). Debajo, el total de visitas de
  // un contador propio en Abacus; si no responde, el carril sale igual sin número.
  (function () {
    var caja = document.querySelector('.arcade');
    if (!caja) return;
    var quieto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var NS = 'http://www.w3.org/2000/svg';
    var carril = caja.querySelector('.arcade-lane');
    var pie = caja.parentNode; // el marcador está en el suelo, debajo del carril
    caja.hidden = false;

    // Letras y números de 3x5 píxeles
    var G = {
      '0': '111101101101111', '1': '010110010010111', '2': '111001111100111', '3': '111001111001111',
      '4': '101101111001001', '5': '111100111001111', '6': '111100111101111', '7': '111001001001001',
      '8': '111101111101111', '9': '111101111001111', 'V': '101101101101010', 'I': '111010010010111',
      'S': '111100111001111', 'T': '111010010010010', 'A': '010101111101101', '+': '000010111010000', '-': '000000111000000'
    };
    function lienzo(w, h, px) {
      var svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('viewBox', '0 0 ' + w + ' ' + h);
      svg.setAttribute('width', w * px); svg.setAttribute('height', h * px);
      svg.setAttribute('shape-rendering', 'crispEdges');
      var path = document.createElementNS(NS, 'path');
      path.setAttribute('fill', 'currentColor');
      svg.appendChild(path);
      return { svg: svg, path: path };
    }
    function rotulo(txt, px) {
      var l = lienzo(txt.length * 4 - 1, 5, px), d = '';
      for (var i = 0; i < txt.length; i++) {
        var g = G[txt[i]] || '';
        for (var k = 0; k < 15; k++) if (g[k] === '1') d += 'M' + (i * 4 + k % 3) + ' ' + Math.floor(k / 3) + 'h1v1h-1z';
      }
      l.path.setAttribute('d', d);
      return l.svg;
    }

    // Sprites propios (no son de ningún juego)
    var S = {
      corre: [
        ['...###..', '..#####.', '..#.#.#.', '..#####.', '...###..', '..#####.', '.#.###.#', '..#...#.'],
        ['...###..', '..#####.', '..#.#.#.', '..#####.', '...###..', '.#####..', '...###..', '...#.#..'],
        ['...###..', '..#####.', '..#####.', '..#####.', '...###..', '..#####.', '..#####.', '..#...#.']
      ],
      moneda: [
        ['.###.', '#...#', '#.#.#', '#.#.#', '#.#.#', '#...#', '.###.'],
        ['.###.', '.#.#.', '.###.', '.###.', '.###.', '.#.#.', '.###.'],
        ['..#..', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
        ['.###.', '.#.#.', '.###.', '.###.', '.###.', '.#.#.', '.###.']
      ],
      bicho: [
        ['........', '..####..', '.######.', '##.##.##', '########', '.#.##.#.'],
        ['........', '........', '.######.', '########', '#.#..#.#', '########'],
        ['........', '........', '........', '........', '.######.', '########']
      ],
      murcielago: [
        ['#......#', '##.##.##', '.######.', '..#..#..', '........'],
        ['........', '...##...', '########', '#.#..#.#', '........']
      ]
    };
    function trazo(filas) {
      var d = '';
      filas.forEach(function (f, y) { for (var x = 0; x < f.length; x++) if (f[x] === '#') d += 'M' + x + ' ' + y + 'h1v1h-1z'; });
      return d;
    }
    function figura(frames, px, cls) {
      var l = lienzo(frames[0][0].length, frames[0].length, px), ds = frames.map(trazo);
      l.svg.setAttribute('class', 'arcade-sprite ' + cls);
      carril.appendChild(l.svg);
      return { el: l.svg, w: frames[0][0].length * px, h: frames.length && frames[0].length * px,
               f: function (i) { l.path.setAttribute('d', ds[i]); } };
    }
    function poner(el, x, y, extra) { el.style.transform = 'translate(' + x + 'px,' + (-y) + 'px)' + (extra || ''); }
    function azar(a, b) { return a + Math.random() * (b - a); }

    // Marcador: con null pinta rayas (todavía no hay dato); se puede llamar varias veces
    var puesto = 0, obsMarcador = null, turno = 0;
    function marcador(n) {
      var p = pie.querySelector('.arcade-score'), digitos = pie.querySelector('.arcade-digits');
      var etiqueta = pie.querySelector('.arcade-label');
      if (!etiqueta.firstChild) etiqueta.appendChild(rotulo('VISITAS', 3));
      p.hidden = false;
      function pinta(txt) { digitos.textContent = ''; digitos.appendChild(rotulo(txt, 5)); }
      if (n === null) { pinta('------'); return; }
      var largo = Math.max(6, String(n).length), yo = ++turno;
      pie.querySelector('.arcade-sr').textContent = n.toLocaleString('es-ES') + ' visitas';
      function cifra(v) { puesto = v; pinta(String(v).padStart(largo, '0')); }
      if (obsMarcador) { obsMarcador.disconnect(); obsMarcador = null; }
      if (quieto || !window.IntersectionObserver) { cifra(n); return; }
      var desde = puesto;
      cifra(desde);
      obsMarcador = new IntersectionObserver(function (e) {
        if (!e[0].isIntersecting || yo !== turno) return;
        obsMarcador.disconnect();
        var t0 = performance.now();
        (function paso(t) {
          if (yo !== turno) return;
          var q = Math.max(0, Math.min(1, (t - t0) / 1400));
          cifra(Math.round(desde + (n - desde) * (1 - Math.pow(1 - q, 3))));
          if (q < 1) requestAnimationFrame(paso);
        })(t0);
      });
      obsMarcador.observe(caja);
    }

    // Personaje y sucesos
    var R = figura(S.corre, 3, 'arcade-runner');
    R.f(0);
    if (quieto) { poner(R.el, 0, 0); arrancarMarcador(); return; }

    var GRAV = 640;
    var yo = { vx: 0, x: 0, y: 0, vy: 0, dir: 1, base: 70, sprint: 0, parado: 0, girar: false, giro: 0, rot: 0, t: 0, f: 0, polvo: 0, parpadeo: 0 };
    var cosas = [];
    var prox = azar(1, 2.5);

    function saltar(v, giro) {
      if (yo.y > 0 || yo.vy > 0) return;
      yo.vy = v; yo.giro = giro ? 1 : 0; yo.rot = 0;
    }
    function quitar(c) { c.fin = true; if (c.el.parentNode) c.el.parentNode.removeChild(c.el); }
    function particula(x, y, vx, vy, vida, cls) {
      var el = document.createElement('i');
      el.className = 'arcade-px ' + cls;
      carril.appendChild(el);
      cosas.push({ tipo: 'px', el: el, x: x, y: y, vx: vx, vy: vy, vida: vida, t: 0,
        paso: function (dt) {
          this.t += dt; this.x += this.vx * dt; this.y += this.vy * dt; this.vy -= GRAV * 0.6 * dt;
          if (this.y < 0) this.y = 0;
          this.el.style.opacity = String(1 - this.t / this.vida);
          poner(this.el, this.x, this.y);
          return this.t < this.vida;
        } });
    }
    function texto(txt, x, y) {
      var el = rotulo(txt, 2);
      el.setAttribute('class', 'arcade-sprite arcade-pop');
      carril.appendChild(el);
      cosas.push({ tipo: 'txt', el: el, x: x, y: y, t: 0,
        paso: function (dt) {
          this.t += dt; this.y += 30 * dt;
          this.el.style.opacity = String(Math.max(0, 1 - this.t / 0.8));
          poner(this.el, this.x, this.y);
          return this.t < 0.8;
        } });
    }
    function hay(tipo) { return cosas.some(function (c) { return c.tipo === tipo && !c.fin; }); }

    var sucesos = {
      salto: function () { saltar(azar(200, 240)); },
      voltereta: function () { saltar(280, true); },
      sprint: function () { if (!yo.parado) yo.sprint = azar(1.2, 2.2); },
      pausa: function () { if (yo.y === 0) { yo.parado = azar(1, 2.2); yo.girar = Math.random() < 0.5; } },
      // Moneda y bicho nunca coinciden: mientras haya uno en el carril no sale el otro
      moneda: function () {
        if (hay('moneda') || hay('bicho')) return false;
        var ancho = carril.clientWidth, F = figura(S.moneda, 3, 'arcade-coin');
        var x = Math.max(8, Math.min(ancho - 24, yo.x + yo.dir * azar(90, 170)));
        cosas.push({ tipo: 'moneda', el: F.el, F: F, x: x, y: 34, t: 0,
          paso: function (dt) {
            this.t += dt;
            this.F.f(Math.floor(this.t / 0.12) % 4);
            var dx = (this.x + 7) - (yo.x + 12);
            // Si la tiene delante y cerca, salta a por ella
            if (Math.sign(dx) === yo.dir && Math.abs(dx) < 46 && !yo.parado) saltar(250);
            if (Math.abs(dx) < 14 && yo.y + 24 > this.y && yo.y < this.y + 21) {
              for (var k = 0; k < 6; k++) particula(this.x + 6, this.y + 10, azar(-70, 70), azar(60, 160), 0.45, 'arcade-chispa');
              texto('+1', this.x, this.y + 18);
              return false;
            }
            this.el.style.opacity = this.t > 11 ? String(Math.max(0, 12 - this.t)) : '';
            poner(this.el, this.x, this.y + Math.sin(this.t * 4) * 2);
            return this.t < 12;
          } });
      },
      bicho: function () {
        if (hay('moneda') || hay('bicho')) return false;
        var ancho = carril.clientWidth, F = figura(S.bicho, 3, 'arcade-enemy');
        var desde = yo.dir === 1 ? ancho : -24;
        cosas.push({ tipo: 'bicho', el: F.el, F: F, x: desde, y: 0, vx: yo.dir === 1 ? -32 : 32, t: 0, aplastado: 0,
          paso: function (dt) {
            this.t += dt;
            if (this.aplastado) {
              this.aplastado -= dt; this.F.f(2);
              this.el.style.opacity = String(Math.max(0, this.aplastado / 0.5));
              poner(this.el, this.x, 0);
              return this.aplastado > 0;
            }
            this.x += this.vx * dt;
            this.F.f(Math.floor(this.t / 0.25) % 2);
            var dx = (this.x + 12) - (yo.x + 12), rel = this.vx - yo.vx;
            // Si se acercan (venga por delante o por detrás, corra o esté parado), salta a tiempo;
            // si cae encima, lo aplasta y rebota
            if (dx * rel < 0 && Math.abs(dx) < 28 + Math.abs(rel) * 0.25 && yo.y === 0) {
              if (!this.elegido) this.elegido = Math.random() < 0.3 ? 280 : 240;
              saltar(this.elegido, this.elegido === 280 && Math.random() < 0.5);
            }
            if (yo.vy < 0 && Math.abs(dx) < 18 && yo.y < 16 && yo.y > 0) {
              this.aplastado = 0.5; yo.vy = 220; yo.y = 16;
              texto('+1', this.x + 4, 22);
            }
            poner(this.el, this.x, 0, this.vx > 0 ? ' scaleX(-1)' : '');
            return this.x > -30 && this.x < carril.clientWidth + 30;
          } });
      },
      murcielago: function () {
        if (hay('murcielago')) return false;
        var ancho = carril.clientWidth, F = figura(S.murcielago, 3, 'arcade-enemy');
        var izq = Math.random() < 0.5, alto = azar(46, 62);
        cosas.push({ tipo: 'murcielago', el: F.el, F: F, x: izq ? -24 : ancho, y: alto, vx: izq ? azar(55, 85) : -azar(55, 85), t: 0,
          paso: function (dt) {
            this.t += dt; this.x += this.vx * dt;
            this.F.f(Math.floor(this.t / 0.11) % 2);
            poner(this.el, this.x, alto + Math.sin(this.t * 5) * 7);
            return this.x > -30 && this.x < carril.clientWidth + 30;
          } });
      }
    };
    var bolsa = [['salto', 3], ['moneda', 3], ['bicho', 2], ['sprint', 1.5], ['pausa', 1.5], ['voltereta', 1], ['murcielago', 1.2]];
    var totalPeso = bolsa.reduce(function (a, b) { return a + b[1]; }, 0);
    function sorteo() {
      for (var intento = 0; intento < 4; intento++) {
        var r = Math.random() * totalPeso, i = 0;
        while (r > bolsa[i][1]) { r -= bolsa[i][1]; i++; }
        if (sucesos[bolsa[i][0]]() !== false) return;
      }
    }

    function paso(dt) {
      var ancho = carril.clientWidth - 24;
      yo.t += dt;
      // Programar el siguiente suceso
      prox -= dt;
      if (prox <= 0) { sorteo(); prox = azar(1.2, 3.4); }
      // Movimiento horizontal
      yo.vx = 0;
      if (yo.parado > 0) {
        yo.parado -= dt;
        if (yo.parado <= 0 && yo.girar) yo.dir *= -1;
      } else {
        var v = yo.sprint > 0 ? 165 : yo.base;
        if (yo.sprint > 0) yo.sprint -= dt;
        yo.vx = yo.dir * v;
        yo.x += yo.vx * dt;
        if (yo.x > ancho) { yo.x = ancho; yo.dir = -1; }
        if (yo.x < 0) { yo.x = 0; yo.dir = 1; }
      }
      // Salto
      if (yo.y > 0 || yo.vy > 0) {
        yo.y += yo.vy * dt; yo.vy -= GRAV * dt;
        if (yo.giro) yo.rot = Math.min(360, yo.rot + 520 * dt);
        if (yo.y <= 0) {
          yo.y = 0; yo.vy = 0; yo.giro = 0; yo.rot = 0;
          for (var k = 0; k < 3; k++) particula(yo.x + 12, 0, azar(-40, 40), azar(20, 50), 0.3, 'arcade-polvo');
        }
      }
      // Fotograma: parpadea parado, corre en el suelo, piernas abiertas en el aire
      var f = 0;
      if (yo.parado > 0) { f = (yo.t % 0.9) < 0.12 ? 2 : 1; }
      else if (yo.y === 0) { f = Math.floor(yo.t / (yo.sprint > 0 ? 0.07 : 0.12)) % 2; }
      if (f !== yo.f) { yo.f = f; R.f(f); }
      // Polvo al esprintar
      if (yo.sprint > 0 && yo.y === 0 && !yo.parado) {
        yo.polvo -= dt;
        if (yo.polvo <= 0) { yo.polvo = 0.06; particula(yo.x + (yo.dir === 1 ? 2 : 20), 1, -yo.dir * azar(20, 50), azar(10, 40), 0.3, 'arcade-polvo'); }
      }
      poner(R.el, yo.x, yo.y, ' rotate(' + (yo.dir * yo.rot) + 'deg) scaleX(' + yo.dir + ')');
      // Resto de cosas
      for (var i = cosas.length - 1; i >= 0; i--) {
        var c = cosas[i];
        if (c.fin || !c.paso(dt)) { quitar(c); cosas.splice(i, 1); }
      }
    }

    // Solo se anima mientras el pie está en pantalla
    var visible = true, vivo = false, antes = null;
    function frame(t) {
      if (!visible) { vivo = false; return; }
      if (antes === null) antes = t;
      paso(Math.min(0.05, (t - antes) / 1000));
      antes = t;
      requestAnimationFrame(frame);
    }
    function arrancar() { if (!vivo) { vivo = true; antes = null; requestAnimationFrame(frame); } }
    if (window.IntersectionObserver) {
      visible = false;
      new IntersectionObserver(function (e) { visible = e[0].isIntersecting; if (visible) arrancar(); }, { rootMargin: '100px' }).observe(caja);
    } else { arrancar(); }
    arrancarMarcador();

    function arrancarMarcador() {
      var demo = caja.dataset.demo;
      if (demo) { marcador(parseInt(demo, 10)); return; }
      if (!window.fetch) return;
      // Contador propio en Abacus (abacus.jasoncameron.dev), no en GoatCounter: los bloqueadores
      // cortan goatcounter.com y este no. Suma una visita por sesión del navegador (la primera
      // página que se abre); en el resto de páginas solo lee el total.
      var API = 'https://abacus.jasoncameron.dev/', CLAVE = 'codexludus.github.io/visitas';
      // Para no contar las visitas del dueño: abrir la web una vez con ?nocontar en cada navegador
      // (se guarda en ese navegador hasta que se borren sus datos); ?contar lo deshace.
      var nueva = true;
      try {
        var q = location.search;
        if (/[?&]nocontar\b/.test(q)) localStorage.setItem('cl-nocontar', '1');
        if (/[?&]contar\b/.test(q)) localStorage.removeItem('cl-nocontar');
        nueva = !sessionStorage.getItem('cl-visita') && !localStorage.getItem('cl-nocontar');
      } catch (e) {}
      // Abacus a veces tarda varios segundos o falla: mientras llega el dato se ve el último total
      // guardado en este navegador (o rayas si no hay) y, si hay error, se reintenta solo leyendo.
      var ultimo = 0;
      try { ultimo = parseInt(localStorage.getItem('cl-visitas'), 10) || 0; } catch (e) {}
      marcador(ultimo > 0 ? ultimo : null);
      function pedir(sumar, quedan) {
        fetch(API + (sumar ? 'hit/' : 'get/') + CLAVE, { cache: 'no-store' })
          .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
          .then(function (j) {
            var n = parseInt(j.value, 10);
            if (!(n > 0)) throw new Error('sin dato');
            try {
              if (sumar) sessionStorage.setItem('cl-visita', '1');
              localStorage.setItem('cl-visitas', String(n));
            } catch (e) {}
            if (n !== ultimo) marcador(n);
          })
          .catch(function () {
            if (quedan > 0) setTimeout(function () { pedir(false, quedan - 1); }, (4 - quedan) * 3000);
          });
      }
      pedir(nueva, 3);
    }
  })();
})();
