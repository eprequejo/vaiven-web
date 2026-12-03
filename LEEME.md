# yavoy · web pública (yavoymalaga.com)

Transfer privado y chófer en Málaga y Costa del Sol. Web estática: HTML plano, CSS incrustado, 0 JS, fuentes autoalojadas. Se sirve con **GitHub Pages** desde la carpeta `docs/`.

```
src/   → fuentes (Python 3, sin librerías): datos, textos, estilos, generador y gate
docs/  → la web publicada (generada; NO se edita a mano)
```

| Fichero | Qué contiene |
|---|---|
| `src/config.py` | **Todos los datos del negocio** (marca, dominio, WhatsApp, nº VTC, CIF, reseñas…). Cada dato está una sola vez: la marca (`BRAND`) también, y el logotipo «ya» + V + «oy» se deriva de ella. |
| `src/content.py` | Textos ES y EN: portada, destinos, FAQ… Y la lista de idiomas (`LANGS`). |
| `src/legal.py` | Aviso legal y privacidad (solo ES, noindex) |
| `src/site.css` | Estilos (se incrustan minificados en cada página) |
| `src/build.py` | Generador |
| `src/check.py` | Gate de publicación: SEO, enlaces, huecos y peso |
| `src/test_check.py` | Tests del gate (cada rotura debe hacerlo fallar) |
| `src/make_assets.py` | Genera una vez favicon, icono iPhone e imágenes para redes (`src/static/`) |

## Cambiar algo
```bash
python3 src/build.py preview                      # → preview/, con los huecos en naranja
python3 -m http.server 8931 -d preview            # http://localhost:8931
python3 src/build.py prod                         # → docs/ ; si falta algo o check falla, NO toca docs/
python3 -m unittest src/test_check.py             # tests del gate
git add -A && git commit -m "…" && git push       # GitHub Pages publica en ~1 min
```
- Datos (teléfono, VTC, reseñas…): `src/config.py`. Textos: `src/content.py`.
- Reseñas: solo **reales** de Google, copiadas literalmente en `REVIEWS`. Sin reseñas, la sección no sale.
- Idiomas: `/` (es) y `/en/`, los dos en los que atendemos; x-default → `/en/`. Hasta el 3-dic-2026 hubo también DE, NL, FR y FI (se quitaron: no se atienden y no traían clics); sus textos y su montaje están en git, commit `94afd7d` (`src/content_i18n.py`). Las legales siguen solo en español.
- Si cambia el contenido de verdad, actualiza `CONTENT_DATE` (va al `lastmod` del sitemap). No en cada build.
- **Traslados desde el aeropuerto** (`/aeropuerto-malaga-marbella/`, `/en/malaga-airport-marbella/`…): una página por zona de `DEST` (`src/content.py`) y por idioma, enlazada desde su tarjeta de Destinos. `min`, `km` y `price` (precio «desde», en euros por coche) son datos reales: con `None` salen como hueco y prod no publica. El precio se escribe una vez y sale en la ficha, la FAQ, la description, el JSON-LD y la tarjeta de la portada. Para añadir un trayecto: su entrada en `DEST` (slug, min, km, price y textos ES/EN). Las plantillas de la página son las claves `route_*` de cada idioma.
- **Cambiar la dirección de un traslado**: GitHub Pages no tiene redirecciones, así que el slug antiguo se apunta en `MOVED` (`content.py`) y el build deja en la dirección antigua un aviso `noindex` que redirige a la nueva (así se separaron Benalmádena y Torremolinos el 3-dic-2026).
- **Golf** (`/traslados-golf-costa-del-sol/`, `/en/golf-transfers-costa-del-sol/`): la portada de golf (paquete para grupos, claves `golf_hub_*` y `golf_pack*`) y una página por campo de `GOLF` (`/traslado-golf-mijas-golf/`…, claves `golf_*`). Los campos usan la misma plantilla que los traslados (`place_page` en `build.py`), sin precio; `min` y `km` son desde el aeropuerto. La portada de golf se enlaza desde la tarjeta y el chip «Golf» de la portada; los campos, desde la portada de golf. Para añadir un campo: su entrada en `GOLF`.
- **Páginas de servicio** (`service_page` en `build.py`, lista `SERVICES`): golf, puerto de cruceros, estación María Zambrano, bodas y chófer por horas. Cada una pone sus textos en `content.py` con su prefijo (`port_*`, `station_*`, `wed_*`, `hourly_*`, `golf_hub_*`): slug, title, desc, h1, lead, tres tarjetas (`_pack`), FAQ y mensaje de WhatsApp. Se enlazan desde los chips y tarjetas de la portada con `page('clave')` en vez de un mensaje. Para añadir una: sus claves en ES y EN, su entrada en `SERVICES` y un chip que la enlace.
- **Excursiones** (`/excursion-ronda/`, `/en/day-trip-ronda/`…): una página por destino de `TRIPS`, con la misma plantilla de lugar (claves `trip_*`); `min` y `km` son desde Málaga capital. Se enlazan desde los chips de la portada (`page('trip:ronda')`).

## Qué bloquea la publicación (`build.py prod`)
Faltan datos obligatorios (`REQUIRED` en config.py) · quedan huecos · JSON-LD inválido · FAQ visibles ≠ FAQPage · ≠1 `<h1>` · `lang` incorrecto · title >60 / description >160 · canonical o hreflang mal · sitemap ≠ páginas indexables · página indexable sin enlace desde la portada de su idioma (los campos de golf, desde la portada de golf) · enlace o ancla rota · CSS/JS externo · ficheros internos en `docs/` · HTML >18 KB gzip, fuentes >80 KB, portada >120 KB.

## Puesta en marcha
1. Rellenar en `src/config.py` todo lo de `REQUIRED` → `python3 src/build.py prod` → commit + push.
2. GitHub → Settings → Pages: *Deploy from a branch* → `main` → `/docs` (ya configurado). Custom domain: el de `DOMAIN` (el build escribe `docs/CNAME`).
3. DNS del dominio:
   - `A` @ → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `AAAA` @ → `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`
   - `CNAME` www → `eprequejo.github.io`
4. Cuando propague: **Enforce HTTPS**. Recomendado: verificar el dominio en *Settings de la cuenta → Pages → Verified domains*.

## Alta en buscadores (tras publicar con dominio)
1. **Google Business Profile** (lo más importante para «transfer Mijas / aeropuerto Málaga»): nombre «yavoy · Transfer Málaga», categoría principal *Servicio de transporte al aeropuerto*, secundaria *Servicio de chófer*; **nunca «Taxi»**. Zona de servicio sin dirección pública si no recibís clientes. Foto de perfil: la V sobre azul (`src/brand/favicon.svg`). Sin teléfono de llamadas (solo WhatsApp), o Google mostrará «Llamar». Su URL → `GOOGLE_REVIEWS_URL` en config.py (va a `sameAs` del JSON-LD y al enlace de reseñas).
2. **Google Search Console**: propiedad de dominio (registro TXT) → enviar `https://DOMINIO/sitemap.xml` → Inspección de URL → «Solicitar indexación» de `/` y `/en/`.
3. **Bing Webmaster Tools**: *Importar desde Google Search Console* (alimenta también Copilot y ChatGPT Search).
4. **IndexNow** tras cada cambio de contenido (solo las URLs que cambian): la clave está en `config.INDEXNOW_KEY` y se publica en `/<clave>.txt`:
   `https://api.indexnow.org/indexnow?url=https://DOMINIO/&key=<clave>`

## Medir
- Velocidad: PageSpeed Insights móvil de `/` y `/en/` → esperado ≥95 y LCP <2 s. En local (19-oct-2026, con datos de prueba): **100/100/100/100, LCP 1,4 s, CLS 0, TBT 0 ms**.
- Rich Results Test de `/` → LocalBusiness + FAQPage sin errores.
- Search Console: `/` y `/en/` «URL is on Google» a los 3-7 días.

## Notas
- Instagram: comprobar y registrar **@yavoymalaga** (a mano; Instagram no deja comprobarlo sin sesión).
- Sin cookies ni analítica → no hace falta banner. Si algún día se añade analítica con cookies, hará falta banner.
- **Hojas de quejas y reclamaciones:** la web no las menciona (decisión de Estela, 20-oct-2026): las quejas, por WhatsApp o email (aviso legal, «Quejas»). Si alguien pide la hoja oficial, se la mandáis por WhatsApp.
- Los textos legales son un borrador; que los revise la gestoría. Si sois S.L., añadir datos registrales en `src/legal.py`.
- El chat del hero es un ejemplo (matrícula 1234 ABC inventada). Sin nombres de personas en la web, por privacidad.
