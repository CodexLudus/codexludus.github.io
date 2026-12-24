# Blog Codex Ludus: reglas de trabajo

Blog estático en GitHub Pages (https://codexludus.github.io) para compartir cultura del videojuego. Sin fines comerciales: nada de enlaces de afiliado ni publicidad.

## Proceso
1. Mincho propone el tema y dice qué debe incluir el post.
2. Investigar y contrastar con fuentes fiables. Lo que no se pueda verificar se marca o se quita. Fuentes enlazadas al final.
3. Enseñar el borrador como vista privada (artifact) con el aspecto final.
4. Iterar hasta que Mincho lo apruebe.
5. Cuando Mincho aprueba el texto, dice qué hacer con él:
   - "publica": el artículo va a articulos/<slug>/ y a posts.json, y se sube a main. Push a main = publicado en la web (y aviso automático en Telegram).
   - "déjalo en borradores" (o "guárdalo"): el artículo va a borradores/<slug>/ y a borradores.json, y se sube a main. Esas rutas están excluidas en _config.yml, así que no aparecen en la web, ni en el feed, ni en Telegram. build.py genera BORRADORES.md con la lista de borradores pendientes.
   - Para publicar un borrador más tarde ("publica el borrador X"): mover la carpeta de borradores/ a articulos/, pasar la entrada de borradores.json a posts.json con la fecha del día de publicación, ejecutar build.py y subir.
6. NUNCA publicar (push a main de un post nuevo en articulos/ o de cambios en uno publicado) sin un OK explícito de Mincho ("publica"). Guardar en borradores también necesita su OK, pero no publica nada.
   - Esto vale para CUALQUIER cambio que se suba a main, no solo artículos: categorías, diseño, build.py, CLAUDE.md, flujos de GitHub... Que Mincho diga "hay que hacer esto" no es permiso para subirlo: se prepara en local, se le enseña y solo se sube cuando dice explícitamente "publícalo" o "súbelo".
7. Si Mincho pregunta qué borradores hay, leer BORRADORES.md.
- Ojo: el repositorio es público, así que el código de los borradores se puede ver en GitHub, aunque no esté en la web.

## Rigor y revisión (obligatorio antes de enseñar el borrador)
- No enseñar borradores a medias: revisar todo antes de presentarlo. No hay prisa; mejor tarde y correcto.
- Cada dato (fechas, plataformas, cifras, nombres, ventas, situación actual) contrastado con fuentes fiables; preferir fuentes oficiales (tiendas, notas de prensa, informes de la empresa) y luego Wikipedia y medios especializados. OKDiario nunca vale como fuente.
- Si algo no se puede verificar, decirlo en el texto o quitarlo; nunca dar cifras de memoria.
- Para la actualidad (estudios, empresas, juegos recientes), buscar las noticias más recientes antes de cerrar el texto y decir hasta qué fecha llega la información.
- Fuentes: todas enlazadas al final, incluidas las de trofeos, logros y tiendas.

## Tiendas y plataformas (todas, siempre)
- Revisar TODAS las tiendas oficiales en España para cada juego: PlayStation Store, Xbox Store, Nintendo eShop y Steam como mínimo, más otras si existen (móviles: App Store y Google Play).
- En PC, además de Steam, revisar siempre GOG y Epic Games Store: la variedad de tiendas es una ventaja del PC. Si el juego está en ellas, nombrarlas en el texto del juego y enlazarlas en la tabla "Dónde jugar hoy". Si no está, no decir nada (no poner "no está en GOG/Epic").
  - GOG: buscar en el catálogo (catalog.gog.com con countryCode=ES) y abrir la ficha gog.com/es/game/<slug>.
  - Epic: su web bloquea la comprobación automática, así que se usa egdata.app (región España) para confirmar que el juego está a la venta y sacar el enlace exacto (botón "View Store Page" > "Web Browser", que da el slug). Enlace final: store.epicgames.com/es-ES/p/<slug>. Si alguien avisa de un enlace roto, se revisa a mano.
- Comprobar cada enlace abriendo la página real de la tienda (región es-es); no deducir URLs. Si un juego tiene página pero no se puede comprar, o fue retirado, decirlo.
- Tabla final "Dónde jugar hoy" con enlaces a todas las tiendas comprobadas y la fecha de comprobación. Explicar las ausencias (por qué un juego no está en una plataforma).
- No mencionar catálogos de suscripción (Game Pass, PlayStation Plus Extra/Premium, etc.): cambian demasiado y el artículo envejece mal.

## Trofeos y logros (cada juego, cada plataforma)
- PlayStation: número total de trofeos y reparto (platino, oro, plata, bronce), si hay online, dificultad y horas estimadas según guías, partidas mínimas, perdibles y si la dificultad afecta. Investigar con guías (PowerPyx, PSTHC, PlayStationTrophies, PlatGet, etc.), nunca pedírselo a Mincho.
- Xbox: número de logros y Gamerscore. Steam: número de logros. Nintendo no tiene logros: decirlo cuando el juego esté en Switch.
- Si el juego no salió en PlayStation, hablar de "logros" (no de trofeos). En general el término es "trofeos", pero se adapta a la plataforma.
- Si un dato de trofeos/logros no se puede confirmar, decirlo en lugar de inventarlo.

## Estilo
- Español, tono divulgativo y cercano, riguroso con los datos.
- Nada de lenguaje esquemático ni con pinta de ficha: prosa natural, que no parezca escrito por un robot.
- Títulos y subtítulos personales, aunque cueste algo de SEO. El <title> y la meta description pueden ser más descriptivos.
- Nunca usar el guion largo; usar siempre el corto.
- Las frases de fuentes en inglés se traducen por su sentido, no palabra por palabra. Revisar especialmente las expresiones hechas (por ejemplo, "put out to pasture" es jubilar o retirar, no "mandar a pastar"). Si se cita entre comillas, la traducción tiene que ser fiel al original.
- Nada de referencias vagas o de "trastienda" como "la tienda", "la ficha", "la página": suenan a texto copiado de una ficha de producto y el lector no sabe de qué tienda se habla. Si un dato viene de una fuente concreta y conviene nombrarla, se nombra con claridad (una revista, una guía de trofeos, un ranking); si no aporta nada, se da el dato tal cual. Las fuentes siempre van también en la lista del final.
- Extensión la que pida el tema; índice si es largo; tabla resumen cuando encaje.

## Imágenes
- Material promocional oficial de tiendas (Steam, PlayStation Store, Nintendo, Microsoft), citando la fuente en el pie.
- También fotos de Wikimedia Commons con licencia libre (dominio público, CC BY o CC BY-SA), con autor, licencia y enlace a la ficha de Commons en el pie y en las fuentes. Sirven para edificios, consolas, objetos y lugares; nunca retratos de personas reales.
- Ilustraciones propias en SVG dentro del HTML (esquemas, diagramas), con el pie "Ilustración de Codex Ludus".
- Juegos antiguos, que ya no están en tiendas: portadas y capturas de libretro-thumbnails (repos de github.com/libretro-thumbnails por sistema, carpetas Named_Boxarts y Named_Snaps, nombres No-Intro), guardadas como assets/img/retro-SAGA-JUEGO-portada.jpg y -captura.png|jpg y con "Fuente: libretro-thumbnails." en el pie y en las fuentes. Mirar cada imagen antes de usarla: hay marcas de agua y ficheros mal puestos. Van juntas en una fila: figure con class="fig-fila", un div dentro y cada img con style="flex:ANCHO/ALTO 1 0". Cada juego con apartado propio debe llevar imagen siempre que exista: un artículo largo sin ellas no se lee.
- Nada de fan art ni imágenes sacadas de otras webs.
- Imágenes verticales o pequeñas: figure con class="fig-narrow". Ilustraciones SVG: figure con class="fig-svg".
- Steam: referenciar assets/img/steam-APPID-header.jpg o steam-APPID-shotN.jpg en el HTML; el flujo .github/workflows/imagenes.yml las descarga.
- Otras tiendas oficiales y Wikimedia Commons: añadir "url: assets/img/NOMBRE URL" a .github/image-requests.txt (dominios admitidos en OFICIALES de .github/scripts/fetch_images.py).

## Estructura
- Posts en articulos/<slug>/index.html usando assets/css/style.css.
- Cada post se registra en posts.json (slug, title, summary, date, image, categories, tags, keywords).
- Categorías definidas en build.py (CATEGORIAS); se pueden añadir nuevas cuando haga falta. Claude elige la categoría de cada post.
- build.py añade a cada artículo el bloque "¿Te ha gustado? Compártelo" (X, Bluesky, Threads, WhatsApp, Telegram, copiar enlace y, si el navegador lo permite, el menú de compartir del sistema), y deja el final de cada artículo siempre en este orden: texto, compartir, comentarios ("¿Y tú qué opinas?") y por último las fuentes, porque la mayoría de lectores no baja hasta el final. Al escribir un artículo nuevo, poner los comentarios antes de las fuentes. Son enlaces de compartir oficiales de cada red, sin scripts de terceros ni API. Mincho lo usa para publicar cada artículo nuevo en sus redes.
- Tras añadir o cambiar un post, ejecutar `python3 build.py`: regenera portada, archivo con buscador (/articulos/), categorías, menú y pie comunes de cada artículo, y sitemap.xml.

## Del cómic al videojuego (sección de los domingos)
- Categoría "Del cómic al videojuego": un artículo cada domingo por la mañana sobre un cómic (europeo, español, americano o manga) y los videojuegos que salieron de él. Siempre en esa dirección, del cómic al videojuego.
- Es un artículo como los demás: sin pestaña propia, solo su categoría. Se prepara durante la semana anterior, se guarda en borradores y el domingo solo se publica.
- Estructura: el cómic primero (autores, historia, situación actual de la obra) y luego los juegos: plataformas, desarrolladores, particularidades jugables y una sinopsis muy corta. Cuantos más juegos, menos texto por juego.
- Manga: las fuentes son más difíciles; contrastar con especial cuidado.

## Diseño: el cuarto del muñeco (desde el 20 de diciembre de 2026)
- La idea: el muñeco de píxeles vive en un cuarto con su tele, su lámpara y un gato dormido en el sillón. Son los tres gatos de Mincho y sale uno al azar en cada carga: el naranja (panza blanca con rayitas y manchita blanca en la frente), la tricolor y la blanca. No cambiarlos. En los textos se escribe "el gato" y build.py (con_gato) lo cambia a "la gata" cuando toca. El dibujo está en plantillas/cuarto.svg y los colores, en las variables de style.css.
- En la tele del cuarto sale un jueguito al azar en cada carga, sin repetir el anterior (grupos "jg" de plantillas/cuarto.svg, lista en build.py y regla en style.css). Son dibujos propios y genéricos, a un solo color y muy sencillos, porque en el móvil la pantalla mide unos 70 píxeles; nada de personajes ni juegos reconocibles.
- Modo claro: pared vainilla suave (nada de mostaza fuerte). Modo oscuro: "apagar la luz"; anochece en la ventana y solo queda encendida la lámpara.
- Portada: el último artículo sale en la tele y los seis siguientes en baldas. En cada carga el muñeco comenta al azar uno de los seis últimos, sin repetir el de la carga anterior. Se pone justo a la derecha del artículo que comenta y en su misma fila; por eso el último de cada fila no se comenta (en PC, el tercero de las baldas; en el móvil, con una sola columna, se comentan todos).
- Cuando el muñeco comenta un artículo, siempre está de pie sobre una balda. En cada artículo sale 2 o 3 veces, sin cortar párrafos ni salir dos veces seguidas.
- Sus frases están en muneco.json: "portada" (dos por artículo, que nombren el juego o el tema, porque no siempre cae justo al lado; pueden tener versión "claro" y "oscuro") y "articulo" (id del apartado en "tras" y, si hace falta, "junto_a" con un texto del párrafo tras el que debe salir). Con cada borrador nuevo se escriben también sus frases y se le enseñan a Mincho. Tono: guasón y corto, sin datos que no estén en el artículo. Un artículo sin frases sale sin muñeco.
- Nada de notas firmadas por Mincho en la web.
- Tipografías: Young Serif en títulos, Literata para leer, Grandstander solo para lo que dice el muñeco, menús y botones. El texto, siempre sobre fondo liso. Sin esquinas redondeadas, sombras ni degradados.
- image_balda en posts.json (opcional): otra imagen para la balda si la principal se corta mal.

## Entrevistas y análisis
- Son artículos como los demás: no tienen sección propia en la web, solo sus categorías ("Entrevistas" y "Análisis") para poder filtrarlos.
- Salen de los juegos que los desarrolladores ceden al canal de YouTube. La entrevista se publica el día siguiente al short del juego.
- Un análisis NUNCA se publica antes que el short del canal sobre ese juego. Antes de publicar un análisis, comprobar que el short ya ha salido; si no, se deja en borradores.
- Si la clave del juego la ha cedido el estudio, el análisis lo dice claramente al principio, y la opinión no depende de ello.

## Mejoras pendientes
- Las ideas para la web que se hablan y no se implementan en el momento se apuntan en PENDIENTES.md (excluido de la web en _config.yml). Al implementarlas y publicarlas, se quitan de la lista.

## Suscripción y avisos
- Página /suscribirse/ (enlace "Suscríbete" en el menú y el pie), generada por build.py. Opciones: Telegram (TELEGRAM_CANAL), correo con follow.it (FOLLOWIT_URL; si está vacío no aparece) y RSS.
- build.py genera feed.xml (RSS con los 30 últimos artículos). follow.it y los lectores RSS lo leen solos.
- Aviso en Telegram automático: .github/workflows/telegram.yml se lanza cuando GitHub Pages termina de publicar y ejecuta .github/scripts/aviso_telegram.py, que publica en el canal cada artículo de posts.json que no esté en .github/telegram-enviados.txt. El token del bot está en el secreto TELEGRAM_BOT_TOKEN (nunca en el repositorio ni en el chat).
- Corregir un artículo ya publicado no genera aviso nuevo (el slug ya está en telegram-enviados.txt).
- Aviso en Telegram de vídeos de YouTube: .github/workflows/youtube.yml se ejecuta cada hora (minuto 17) y lanza .github/scripts/aviso_youtube.py, que lee el RSS del canal (@codexludus, ID UC_ucVUl0HPjRj8sdE-w-9vg) y publica cada vídeo nuevo con su miniatura, apuntándolo en .github/youtube-enviados.txt. El RSS solo muestra vídeos públicos, así que un vídeo programado se avisa cuando se hace público (con hasta una hora de retraso). La primera ejecución apunta los vídeos que ya hay sin avisar. Ojo: GitHub desactiva las tareas programadas de un repositorio público tras 60 días sin actividad; si pasa, se reactiva desde la pestaña Actions.

## Contador de visitas y pie animado
- El pie de todas las páginas lleva un carril con el muñeco, al que le pasan cosas al azar, y, en el suelo, los enlaces y el número de visitas. El código está en assets/js/site.js y assets/css/style.css; el bloque HTML (FOOTER) en build.py.
- El número sale de un contador propio en Abacus (abacus.jasoncameron.dev, clave codexludus.github.io/visitas), no de GoatCounter: la lista EasyPrivacy de los bloqueadores corta goatcounter.com y el número no salía. Suma una visita por sesión del navegador (la primera página que se abre) y en el resto de páginas solo lee el total. Para que no cuenten las visitas de Mincho, se abre la web una vez con ?nocontar en cada navegador y dispositivo (se guarda en ese navegador; ?contar lo deshace; si se borran los datos del sitio, hay que repetirlo). Es gratis, sin cuenta; el contador caduca si pasa 6 meses sin ninguna visita.
- GoatCounter (codexludus.goatcounter.com) sigue en el pie para las estadísticas, pero no se usa para el número.
- build.py añade a style.css y site.js una huella de su contenido (?v=) para que los cambios lleguen al momento pese a la caché de 10 minutos de GitHub Pages.
