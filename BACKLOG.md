# Backlog

Una línea por tarea, accionable y con contexto para retomarla en frío.
Arriba, lo primero que debe mirar la siguiente sesión.

## Activo

- **medir (hacia el 10-dic-2026): indexación de las 48 páginas nuevas.** `gsc_url_inspect_batch` de las URLs de `docs/sitemap.xml` (66) contra `sc-domain:yavoymalaga.com`; el 3-dic estaban indexadas las 18 antiguas y 0 de las nuevas. Comprobar también que el contador del sitemap pasa de 54 a 66 y que las 36 URLs de DE/NL/FR/FI (404 desde el 3-dic) van saliendo del índice.
- **medir (hacia el 31-dic-2026): efecto en búsquedas.** Referencia del 5-nov al 2-dic: 266 impresiones, 1 clic, posición media 56; «transfer from málaga airport to fuengirola / mijas / estepona / marbella» en posición 76-91; «malaga airport to mijas costa» repartida entre Mijas Pueblo (79) y La Cala (60), debería quedar solo en La Cala; búsquedas con «golf»: 0.
- **Estela: ficha de Google Business Profile** (decidió hacerla el 3-dic). Pasos en LEEME.md, «Alta en buscadores». Cuando esté verificada: enlace → `GOOGLE_REVIEWS_URL` y `SAME_AS`, nº de reseñas → `GOOGLE_REVIEWS_COUNT`, reseñas literales → `REVIEWS` (todo en `src/config.py`, hoy vacío).
- **Estela: confirmar datos que puso Claude sin verificar.** Torremolinos 15 min / 8 km / desde 35 € (quizá 30 €, Málaga centro está a 30 €); Sevilla 135 min / 205 km y Gibraltar 100 min / 135 km (`TRIPS`); min/km de las 4 zonas nuevas y de los 10 campos (`DEST`, `GOLF`), que son estimaciones aprobadas con un «vale».
- **Estela: confirmar lo que prometen los textos nuevos.** Excursiones = ida + espera + vuelta el mismo día con un precio cerrado (`trip_faq`); Gibraltar: se deja en La Línea para cruzar a pie (no se afirma que el coche entre); escala de crucero: vuelta al puerto antes del embarque (`port_pack`).
- **Estela: ¿caben 4 jugadores con 4 bolsas en un coche?** Hoy golf dice «dinos cuántos sois y cuántas bolsas; si hace falta, más de un coche» (`golf_hub_faq`, `golf_faq`). Si caben, decirlo claro.
- **revisar en el navegador las páginas nuevas** (nadie las ha visto pintadas, solo su texto): portada con 13 tarjetas y 11 chips, selector de idioma como enlace, portada de golf, una excursión, bodas. `python3 src/build.py preview && python3 -m http.server 8931 -d preview`.
- **enlaces externos: 0** (Bing InLinks 0; Google solo lista páginas propias). Preparar lista de sitios (hoteles, villas, campos, agencias, directorios Costa del Sol) y mensaje para pedirlos.
- **vender el paquete de golf**: lista de campos y agencias de viajes de golf + correo ES/EN que enlace a `/traslados-golf-costa-del-sol/`. Idea del documento de invierno de Estela (el invierno entra casi todo por Bolt y Uber).
- **más ideas del documento «VTC en invierno»**: Estela solo pegó el apartado de golf; pedirle el resto y ver qué da para páginas.
- Bing: el 3-dic tenía 6 páginas en el índice; se le enviaron las 66 por IndexNow (HTTP 200). Medir con `python3 -I ~/.claude/skills/seo-pulse/bing.py report https://yavoymalaga.com/`.
- Instagram @yavoymalaga: comprobar y registrar (a mano); luego a `SAME_AS`.
- Textos legales: son borrador, que los revise la gestoría (LEEME.md, «Notas»).

## Hecho

- 2026-12-03 — Solo ES y EN: fuera DE, NL, FR y FI (36 páginas → 404). Sitemap 54 → 18.
- 2026-12-03 — Precio «desde» en los traslados; zonas nuevas Calahonda, Elviria, Puerto Banús, San Pedro; Benalmádena y Torremolinos separados (la URL antigua redirige); La Cala → «La Cala de Mijas y Mijas Costa».
- 2026-12-03 — Golf (portada + 10 campos), excursiones (4), puerto, estación, bodas y chófer por horas. Sitemap final: 66 URLs, las 66 con 200 en producción.
- 2026-12-03 — FAQ «¿Es un taxi?» en los 26 traslados (somos VTC).
- 2026-12-03 — Sitemap reenviado en Search Console e indexación pedida de 4 URLs (golf ES/EN, bodas, Torremolinos EN); IndexNow a Bing.
