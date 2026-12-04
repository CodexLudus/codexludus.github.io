# Mejoras pendientes de la web

Ideas que hemos hablado y que todavía no están en la web. Cuando una se implemente y se publique, se quita de aquí.

## Diseño y uso (PC y móvil)

- **Barra de progreso de lectura** (propuesta el 3 de diciembre de 2026). Una línea fina bajo la cabecera que se va llenando mientras se lee un artículo. Útil en los artículos largos. Solo en las páginas de artículo.
- **Botón "Compartir"** (propuesta el 3 de diciembre de 2026). En móvil abre el menú de compartir del teléfono (WhatsApp, Telegram...); en PC, copia el enlace del artículo y avisa de que se ha copiado. Solo en las páginas de artículo.

## Suscripción y avisos

- **Aviso en Telegram de los vídeos nuevos de YouTube** (propuesto el 4 de diciembre de 2026). Tarea programada de GitHub (por ejemplo, cada hora) que lee el feed RSS del canal (https://www.youtube.com/feeds/videos.xml?channel_id=UC...; el ID se saca de la página del canal) y publica en t.me/codexludus cada vídeo nuevo con miniatura y enlace, apuntando los avisados para no repetir, igual que con los artículos. Usa el mismo bot y el secreto TELEGRAM_BOT_TOKEN. Ojo: GitHub desactiva las tareas programadas de un repositorio público tras 60 días sin actividad.
- **Suscripción por correo con follow.it** (pendiente de que Mincho se dé de alta con el feed https://codexludus.github.io/feed.xml). Cuando pase el enlace de alta, ponerlo en FOLLOWIT_URL de build.py y regenerar: el bloque de correo aparece solo en /suscribirse/.
