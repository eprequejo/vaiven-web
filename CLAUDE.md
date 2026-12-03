# yavoymalaga.com (repo vaiven-web)

Web estática de yavoy (transfer privado VTC, Mijas). Cómo se construye, qué bloquea la publicación y cómo
añadir páginas: **LEEME.md**. Pendientes: **BACKLOG.md**. Por qué de las decisiones: **DECISIONES.md**.

- `src/` son las fuentes; `docs/` es la web publicada (generada por `python3 src/build.py prod`, no se edita a mano).
- `git push` a `main` publica en ~1 min (GitHub Pages). Tras publicar, medir en producción (códigos de respuesta
  de las URLs del sitemap) y dar el número.
- Datos reales siempre: lo que no se sabe va como `None` (hueco) y prod no publica. No inventar precios, tiempos ni reseñas.
- Search Console: propiedad `sc-domain:yavoymalaga.com`. El MCP de GSC es de solo lectura; reenviar el sitemap o
  pedir indexación se hace en la interfaz web, y solo si Estela lo pide.

## Current state

<!-- Se reescribe (no se añade) en cada cierre. Foto, no diario. Máx. ~15 líneas. -->

- Publicado (3-dic-2026, commit `e5f6193`): 66 páginas indexables en ES y EN, las 66 con 200 en producción:
  2 portadas, 26 traslados del aeropuerto con precio «desde» (13 zonas), golf (portada + 10 campos),
  4 excursiones, puerto, estación, bodas y chófer por horas. 45 tests del gate en verde.
- Google: indexadas las 18 páginas anteriores a hoy; las 48 nuevas, enviadas (sitemap reenviado, indexación
  pedida de 4) y sin indexar todavía. Bing: avisado por IndexNow.
- En curso: nada a medias en el código. Esperando a Google y a datos de Estela (ver BACKLOG).
- Siguiente: hacia el 10-dic-2026, inspeccionar en Search Console las 66 URLs de `docs/sitemap.xml` y contar
  cuántas de las 48 nuevas están indexadas (primera línea de BACKLOG.md).
