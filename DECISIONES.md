# Decisiones

Solo las de consecuencias largas. Las más nuevas, arriba.
Formato: `AAAA-MM-DD — <decisión> — <por qué>`.
(Va en la raíz y no en `docs/`: `docs/` es la web publicada, se regenera entera y el gate prohíbe `.md` ahí.)

- 2026-12-03 — Solo español e inglés; DE, NL, FR y FI eliminados y sus 36 URLs a 404, sin redirección — no se atienden en esos idiomas y en 28 días dieron 61 impresiones y 0 clics. Los textos quedan en git (`94afd7d`, `src/content_i18n.py`).
- 2026-12-03 — Una sola plantilla por tipo de página: `place_page` para todo lugar (zona `DEST`, campo `GOLF`, excursión `TRIPS`; el tipo elige textos `route_*` / `golf_*` / `trip_*`) y `service_page` para todo servicio (`SERVICES`). Una página nueva es datos y textos en `content.py`, no otra función — regla «nunca una copia».
- 2026-12-03 — Se publican precios «desde» por coche en los traslados — es lo que se busca («how much is a taxi…»). Los fijó Claude a partir de tarifas publicadas de ~10 competidores (zona media-baja) y Estela los aprobó; deben ser precios que de verdad se den en el caso más barato. Sin precio (`None`) la página es hueco y prod no publica.
- 2026-12-03 — Minutos y km de zonas nuevas, campos y excursiones son estimaciones de Claude aprobadas por Estela, no medidas — se publican como «Unos X min»; pendiente de que Estela las corrija (BACKLOG).
- 2026-12-03 — Cambiar la URL de una página: el slug antiguo va a `MOVED` y queda como aviso `noindex` con meta refresh y canonical a la nueva — GitHub Pages no tiene 301 y así no se pierde lo indexado. No se aplicó a los idiomas eliminados (no hay página equivalente que mantener).
- 2026-12-03 — Nunca llamarnos «taxi»: las búsquedas con «taxi» se responden con una FAQ que dice que somos VTC y explica la diferencia.
- 2026-12-03 — Regla 11 del gate: toda página indexable se enlaza desde la portada de su idioma; única excepción, los campos de golf, que cuelgan de la portada de golf (y esta sí de la portada).
