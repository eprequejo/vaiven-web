# -*- coding: utf-8 -*-
"""python3 src/build.py prod|preview  ->  docs/ (lo que publica GitHub Pages)  o  preview/ (local, con huecos)

prod: si falta un dato obligatorio de config.py o check.py encuentra un fallo, no toca docs/ y sale con 1.
"""
import html, json, os, re, shutil, sys, tempfile
from urllib.parse import quote

import config as C
import check
from content import T, DEST, GOLF, TRIPS, MOVED, AREA, INCLUDED_LABELS, LANGS, LANG_NAMES, service_path
from legal import LEGAL

MODE = sys.argv[1] if len(sys.argv) > 1 else 'preview'
SRC = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SRC)
OUT = os.path.join(REPO, 'docs' if MODE == 'prod' else 'preview')
HOLE = check.HOLE
FONTS = ['outfit-latin-wght.woff2', 'manrope-latin-wght.woff2']


# --- datos de config: un hueco se pinta visible en preview y nunca llega a prod ------------
def val(name):
    v = getattr(C, name)
    return f'{HOLE}{name}' if v in (None, '') else str(v)

def hv(name):
    """Valor para texto HTML: escapado, o marcado en naranja si es un hueco."""
    v = val(name)
    return f'<mark class="hole">{v}</mark>' if v.startswith(HOLE) else html.escape(v)

def esc(s):
    return html.escape(s, quote=True)

SITE = 'https://' + val('DOMAIN')

def phone_display():
    p = val('PHONE')
    if p.startswith(HOLE):
        return hv('PHONE')
    if p.startswith('34') and len(p) == 11:
        return f'+34 {p[2:5]} {p[5:8]} {p[8:]}'
    return '+' + p

def fmt(s, **extra):
    """Texto de content.py con {vtc} (y los campos de extra) para HTML."""
    return s.format(vtc=hv('VTC_NO'), **extra)

def plain(s, **extra):
    """El mismo texto sin etiquetas, para JSON-LD (debe coincidir con lo visible)."""
    return re.sub(r'<[^>]+>', '', s.format(vtc=val('VTC_NO'), **extra))


# --- lo incluido y la FAQ: una fuente para el <details> y el FAQPage -------------------------
def and_list(items, lang, serial=False):
    """«a, b y c» en el idioma de la página. serial: coma también antes de la «y» (cuando los elementos ya llevan «y»)."""
    t = T[lang]
    if len(items) < 2:
        return ''.join(items)
    return ', '.join(items[:-1]) + (',' if serial and t.get('serial_comma') else '') + f" {t['and_word']} " + items[-1]

def included_text(lang):
    return and_list([INCLUDED_LABELS[k][lang] for k in (C.INCLUDED or [])], lang)

def alts(path_of):
    """hreflang de una página (HTML y sitemap): ella misma en cada idioma. x-default → inglés: en la Costa del Sol
    el visitante que no habla español entiende antes el inglés."""
    return [(l, path_of(l)) for l in LANGS] + [('x-default', path_of('en'))]

ALTERNATES = alts(lambda l: T[l]['path'])

GROUP_N = 10  # el grupo del ejemplo (sección Grupos y FAQ)

def group_example():
    """(personas, coches) del ejemplo: los coches salen de MAX_PAX, no se escriben a mano (10 → 3 coches de 4)."""
    return GROUP_N, (-(-GROUP_N // C.MAX_PAX) if C.MAX_PAX else None)

def group_types_text(lang):
    """«bodas e invitados, grupos de golf, … y empresas o eventos»: la misma lista que las tarjetas de Grupos."""
    return and_list([g[1] for g in T[lang]['group_types']], lang, serial=True)

def with_data(faq, extra):
    """[(pregunta, respuesta, campos)] que se pintan: fuera las que piden un dato que falta en config."""
    return [(q, a, extra) for q, a, needs in faq if all(getattr(C, n) for n in needs)]

def faq_items(lang):
    n, cars = group_example()
    extra = {'included': included_text(lang), 'pax': C.MAX_PAX, 'group_n': n, 'group_cars': cars,
             'group_types': group_types_text(lang)}
    return with_data(T[lang]['faq'], extra)


# --- páginas de lugar: una por zona de DEST (traslado desde el aeropuerto), por campo de GOLF y por excursión
#     de TRIPS, en cada idioma. Una sola plantilla: el tipo del lugar (d['kind']) elige sus textos en T.
AIRPORT = {'@type': 'Airport', 'name': 'Aeropuerto de Málaga-Costa del Sol', 'iataCode': 'AGP'}
# hole: prefijo del hueco · offer: índice en T[lang]['offers'] · place: tipo schema.org del lugar
# origin/origin_ld: desde dónde se cuentan minutos y km (rótulo de la ficha y JSON-LD)
KIND = {'route': {'items': DEST, 'hole': 'RUTA', 'offer': 0, 'place': 'Place', 'origin': 'AGP', 'origin_ld': AIRPORT},
        'golf': {'items': GOLF, 'hole': 'GOLF', 'offer': 3, 'place': 'GolfCourse', 'origin': 'AGP', 'origin_ld': AIRPORT},
        'trip': {'items': TRIPS, 'hole': 'EXCURSION', 'offer': 4, 'place': 'City', 'origin': 'Málaga',
                 'origin_ld': {'@type': 'City', 'name': 'Málaga'}}}

def tk(lang, d, key):
    return T[lang][f"{d['kind']}_{key}"]

def place_path(lang, d):
    return T[lang]['path'] + tk(lang, d, 'slug').format(slug=d['slug']) + '/'

def place_alternates(d):
    return alts(lambda l: place_path(l, d))

def place_parents(lang, d):
    """Migas entre el inicio y el lugar: los campos cuelgan de la portada de golf."""
    return [(T[lang]['golf_hub_name'], service_path(lang, 'golf_hub'))] if d['kind'] == 'golf' else []

def place_val(d, key):
    """Minutos, km o precio del lugar. Sin dato, hueco visible (como los de config): prod no publica."""
    if d[key] is None:
        name = f'{HOLE}{KIND[d["kind"]]["hole"]}_{d["slug"]}_{key}'.upper().replace('-', '_')
        return f'<mark class="hole">{name}</mark>'
    return str(d[key])

def place_price(lang, d):
    """«desde 65 €»: el mismo texto en la ficha, la FAQ, la tarjeta de la portada y la description."""
    return T[lang]['price_from'].format(price=place_val(d, 'price'))

def place_dur(d):
    """«30 min» o, desde hora y media, «1 h 30 min» (las excursiones)."""
    m = d['min']
    if m is None or m < 90:
        return f"{place_val(d, 'min')} min"
    return f'{m // 60} h' + (f' {m % 60} min' if m % 60 else '')

def place_extra(lang, d):
    x = {'name': d[lang][0], 'min': place_val(d, 'min'), 'km': place_val(d, 'km'), 'dur': place_dur(d),
         'included': included_text(lang), 'pax': C.MAX_PAX}
    if 'price' in d:
        x['price'] = place_price(lang, d)
    return x

def place_faq_items(lang, d):
    return with_data(tk(lang, d, 'faq'), place_extra(lang, d))

def place_title(lang, d):
    """Con la marca si cabe; si el nombre es largo (Benalmádena y Torremolinos), sin ella."""
    full = tk(lang, d, 'title').format(name=d[lang][0])
    return full if len(full) <= check.MAX_TITLE else full.rsplit(' · ', 1)[0]

def place_desc(lang, d):
    """Description (meta y JSON-LD). Lleva el precio si lo hay; sin él no pinta hueco (ya lo pinta la página)."""
    price = ' ' + place_price(lang, d) if d.get('price') else ''
    return tk(lang, d, 'desc').format(name=d[lang][0], price=price)


def link(lang, target):
    """A dónde lleva un chip o una tarjeta: a WhatsApp con su mensaje o, si es content.page(clave),
    a esa página: de servicio ('golf_hub') o de lugar ('trip:ronda')."""
    if isinstance(target, str):
        return wa(target)
    key = target[1]
    if ':' not in key:
        return service_path(lang, key)
    kind, slug = key.split(':')
    return place_path(lang, next(d for d in KIND[kind]['items'] if d['slug'] == slug))


def wa(text):
    return esc(f'https://wa.me/{val("PHONE")}?text={quote(text)}')


# --- iconos (SVG inline: cero peticiones) ---------------------------------------------------
def wa_icon(size):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.7-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8c-1-.5-1.8-1.3-2.3-2.3l.8-1-1-2z" fill="currentColor"/></svg>')

CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l4 4L19 6" fill="none" stroke="#F0A202" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()

BRAND = os.path.join(SRC, 'brand')  # logo.svg y favicon.svg: única fuente del logo (make_assets.py lee los mismos)
LOGO = read(os.path.join(BRAND, 'logo.svg')).strip().replace(
    'xmlns="http://www.w3.org/2000/svg"', 'class="wm-v" aria-hidden="true"', 1)
# El favicon tal cual (la V sobre azul): avatar del chat de ejemplo
FAVICON = read(os.path.join(BRAND, 'favicon.svg')).strip()

def wordmark(on_dark=False):
    """«ya» + V del logo + «oy», en una pieza (Outfit 800). Sobre azul, el trazo izquierdo va en crema."""
    left, right = C.BRAND.split('v', 1)
    v = re.sub(r'stroke-width="[\d.]+"', f'stroke-width="{C.WM_V["stroke"]}"', LOGO)
    v = v.replace('#0E2B40', '#FBF8F2') if on_dark else v
    # El dibujo se oculta al lector y el nombre va como texto oculto a la vista: así el nombre accesible
    # coincide con el texto (WCAG 2.5.3) y la V no se lee como «ya oy».
    return f'<span class="wm" aria-hidden="true">{left}{v}{right}</span><span class="vh">{C.BRAND}</span>'
DOT = '<svg width="8" height="8" viewBox="0 0 8 8" aria-hidden="true"><circle cx="4" cy="4" r="4" fill="#F0A202"/></svg>'


# --- CSS incrustado y minificado ------------------------------------------------------------
def minify_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    css = re.sub(r'\s*([{}:;,>])\s*', r'\1', css)
    return css.replace(';}', '}').strip()

CSS = minify_css(read(os.path.join(SRC, 'site.css')))
for _k, _v in ((k, v) for k, v in C.WM_V.items() if k != 'stroke'):
    CSS = CSS.replace(f'%WM_{_k.upper()}%', f'{_v:g}')

WA_LINK = re.compile(r'<a ([^>]*href="https://wa\.me/[^"]*")')

def wa_new_tab(s):
    """Todo enlace a WhatsApp abre en pestaña nueva (Estela, 19-oct): un solo sitio, no en cada <a>."""
    return WA_LINK.sub(r'<a target="_blank" rel="noopener" \1', s)

def minify_html(s):
    return re.sub(r'\n\s*', '\n', s).strip() + '\n'


# --- <head> ---------------------------------------------------------------------------------
def _icon_version():
    """Huella de los iconos: si cambia el logo, cambia la URL y el navegador deja su caché (son muy pegajosos)."""
    import hashlib
    h = hashlib.sha1()
    for p in (os.path.join(BRAND, 'favicon.svg'), os.path.join(SRC, 'static', 'favicon.ico'), os.path.join(SRC, 'static', 'apple-touch-icon.png')):
        with open(p, 'rb') as f:
            h.update(f.read())
    return h.hexdigest()[:8]

ICON_V = _icon_version()

def og_image(lang):
    """Imagen para redes de cada idioma (la generan make_assets.py): og.jpg la raíz, og-<lang>.jpg el resto."""
    return 'og.jpg' if lang == LANGS[0] else f'og-{lang}.jpg'
INDEX = 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1'
NOINDEX = 'noindex,follow'

def head(lang, title, desc, path, robots=INDEX, alternates=(), og=None, ld=None, moved_to=None):
    """moved_to: ruta nueva de una página que se ha movido. Redirige al instante (Google lo trata como
    redirección permanente) y pone el canonical en la nueva."""
    url = SITE + path
    canonical = SITE + (moved_to or path)
    refresh = f'<meta http-equiv="refresh" content="0;url={canonical}">\n' if moved_to else ''
    alt = ''.join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{p}">\n' for h, p in alternates)
    pre = ''.join(f'<link rel="preload" href="/assets/fonts/{f}" as="font" type="font/woff2" crossorigin>\n' for f in FONTS)
    ogs = ''
    if og:
        t = T[lang]
        others = ''.join(f'<meta property="og:locale:alternate" content="{T[l]["locale"]}">\n' for l in LANGS if l != lang)
        img = f'{SITE}/{og_image(lang)}'
        ogs = f'''<meta property="og:type" content="website">
<meta property="og:site_name" content="{C.BRAND}">
<meta property="og:locale" content="{t['locale']}">
{others}<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(t['og_title'])}">
<meta property="og:description" content="{esc(t['og_desc'])}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t['og_title'])}">
<meta name="twitter:card" content="summary_large_image">
'''
    lds = ''
    if ld:
        graph = json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False, separators=(',', ':'))
        graph = graph.replace('</', '<\\/')
        lds = f'<script type="application/ld+json">{graph}</script>\n'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
{refresh}{alt}<meta name="theme-color" content="#0E2B40">
<!-- Verificación (si no se usa la del DNS): -->
<!-- <meta name="google-site-verification" content="CODIGO_GSC"> -->
<!-- <meta name="msvalidate.01" content="CODIGO_BING"> -->
{ogs}{pre}<link rel="icon" href="/favicon.svg?v={ICON_V}" type="image/svg+xml">
<link rel="icon" href="/favicon.ico?v={ICON_V}" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v={ICON_V}">
<style>{CSS}</style>
{lds}</head>
'''


# --- piezas comunes -------------------------------------------------------------------------
def header(lang, paths=None):
    """paths: {idioma: ruta} de esta misma página en cada idioma (sin él, el selector lleva a las portadas)."""
    t = T[lang]
    base = t['path']
    paths = paths or {l: T[l]['path'] for l in LANGS}
    # #grupos solo existe si hay MAX_PAX (los coches del ejemplo salen de ahí)
    links = ''.join(f'<a href="{base}{h}">{n}</a>' for h, n in t['nav'] if h != '#grupos' or C.MAX_PAX)
    # Cambio de idioma: un enlace directo a esta misma página en cada uno de los otros idiomas
    sw = ''.join(f'<a class="lang" href="{paths[l]}" hreflang="{l}" lang="{l}">{l.upper()}<span class="vh"> · {LANG_NAMES[l]}</span></a>'
                 for l in LANGS if l != lang)
    return f'''<header class="nav">
<div class="wrap">
<a class="brand" href="{base}">{wordmark()}</a>
<nav class="nav-links" aria-label="{t['nav_label']}">{links}</nav>
<div class="nav-right">
{sw}
{share_link(lang, 'share_nav', 'share btn btn-sm btn-line share-nav')}
<a class="btn btn-wa btn-sm nav-cta" href="{wa(t['wa_generic'])}">{wa_icon(18)}{t['cta_nav']}</a>
</div>
</div>
</header>
{SHARE_JS}
'''

# Botón flotante: escondido mientras se ve el buscador «¿A dónde vas?» (ya es el CTA). Sin JS o sin buscador, siempre visible.
FLOAT_JS = ("<script>(function(){var f=document.querySelector('.wa-float'),g=document.querySelector('form.go');"
            "if(f&&g&&'IntersectionObserver'in window)new IntersectionObserver(function(e){"
            "f.classList.toggle('off',e[0].isIntersecting)}).observe(g)})()</script>")

def footer(lang):
    t = T[lang]
    lg = ''.join(f'<a href="/{slug}/">{p["title"]}</a>' for slug, p in LEGAL.items())
    return f'''<footer>
<div class="wrap">
<div class="col">
<span class="brand-f">{wordmark(on_dark=True)}</span>
<span>{t['footer_tag']}</span>
<span>{fmt(t['footer_vtc'])}</span>
<span>WhatsApp: {phone_display()}</span>
<span>{hv('RAZON_SOCIAL')} · {hv('CIF')}</span>
</div>
<div class="col"><strong>{t['footer_legal']}</strong>{lg}</div>
</div>
</footer>
<a class="wa-float" href="{wa(t['wa_generic'])}" aria-label="{t['wa_float']}">{wa_icon(28)}</a>
{FLOAT_JS}
</body>
</html>
'''


# --- «¿A dónde vas?» → WhatsApp con el destino ya escrito ----------------------------------
# Sin JS el formulario va igual a wa.me con el mensaje genérico. El destino solo viaja a WhatsApp.
# Con JS el enlace se arma con encodeURIComponent (espacios como %20, no «+», que es lo que manda un form GET).
GO_JS = ("<script>document.querySelectorAll('form.go').forEach(function(f){f.addEventListener('submit',function(e){"
         "var d=f.querySelector('.go-dest').value.trim(),h=f.querySelector('[name=text]'),s=d?f.dataset.to+d:'';"
         "if(f.dataset.al)s=s.replace(/^ a el /i,' al ');e.preventDefault();"
         "window.open(f.action+'?text='+encodeURIComponent(h.dataset.msg+s),'_blank','noopener')})})</script>")

def go_form(lang):
    t = T[lang]
    al = ' data-al="1"' if lang == 'es' else ''  # «a el aeropuerto» → «al aeropuerto»
    return f'''<form class="go" action="https://wa.me/{esc(val('PHONE'))}" method="get" target="_blank" data-to="{esc(t['wa_to'])}"{al}>
<label class="go-label" for="go-{lang}">{t['go_q']}</label>
<div class="go-row"><input id="go-{lang}" class="go-dest" type="text" autocomplete="off" enterkeyhint="go" maxlength="80" placeholder="{esc(t['go_ph'])}">
<input type="hidden" name="text" value="{esc(t['wa_generic'])}" data-msg="{esc(t['wa_generic'])}">
<button class="btn btn-wa" type="submit">{wa_icon(20)}{t['cta_hero']}</button></div>
<p class="go-alt">{t['wa_alt']} <strong>{phone_display()}</strong></p>
</form>
{GO_JS}
'''


# --- «Pásaselo a quien venga»: menú nativo de compartir en el móvil; si no hay, WhatsApp sin destinatario ---
SHARE_ICON = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V3m0 0L7.5 7.5M12 3l4.5 4.5'
              'M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7" fill="none" stroke="currentColor" stroke-width="2" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')
# Solo «text», con el enlace dentro: si se pasa «url» aparte, WhatsApp se queda solo con el enlace (19-oct).
# Delegado en document: va una vez por página (en la cabecera) y sirve a todos los botones, también a los de abajo.
SHARE_JS = ("<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.share');"
            "if(!a||!navigator.share)return;e.preventDefault();"
            "navigator.share({text:a.dataset.text}).catch(function(){})})</script>")

def share_link(lang, label_key='share_btn', cls='share'):
    """Botón de compartir. Mismo texto y destino en la cabecera y en el bloque final: solo cambia la etiqueta."""
    t = T[lang]
    url = SITE + t['path']
    text = f"{t['share_text']} {url}"
    href = 'https://wa.me/?text=' + quote(text)
    return (f'<a class="{cls}" href="{esc(href)}" data-text="{esc(text)}" aria-label="{t[label_key]}">'
            f'{SHARE_ICON}<span>{t[label_key]}</span></a>')


# --- «yavoy en pocas palabras»: cada valor sale de config/content, nada escrito dos veces ------
def cap(s):
    return s[:1].upper() + s[1:]

def facts_box(title, rows, labels):
    dl = ''.join(f'<div><dt>{labels[k]}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'<div class="facts"><h3>{title}</h3><dl>{dl}</dl></div>'

def booking_rows(t):
    """Plazas, reserva y pago: las mismas filas en la ficha de la portada y en la de cada trayecto."""
    rows = [('pax', t['pax_value'].format(n=C.MAX_PAX))] if C.MAX_PAX else []
    return rows + [('book', t['book_value']), ('pay', f"{t['payment']} · {t['pay_when']}")]

def facts(lang):
    t = T[lang]
    rows = [('base', f'{C.BASE_TOWN} ({C.BASE_REGION})'), ('vtc', hv('VTC_NO')),
            ('area', f"{', '.join(AREA)} {t['area_more']}"), ('hours', t['hours']),
            ('langs', cap(t['langs']))]
    book = booking_rows(t)
    if C.MAX_PAX:
        book.insert(1, ('groups', t['groups_value']))
    return facts_box(t['facts_h'], rows + book, t['facts'])


# --- JSON-LD --------------------------------------------------------------------------------
def ld_faq(url, lang, items):
    """FAQPage con la misma lista que las FAQ visibles (faq_html): no pueden divergir."""
    return {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': lang, 'isPartOf': {'@id': url + '#webpage'}, 'mainEntity': [
        {'@type': 'Question', 'name': plain(q, **x), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a, **x)}} for q, a, x in items]}

def ld_page(lang, path, title, desc, h1, offer, area, parents, faq, price=None):
    """WebPage + Service + migas + FAQPage de una página de servicio (lugar o portada de golf)."""
    t = T[lang]
    url = SITE + path
    page = {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title,
            'description': desc, 'inLanguage': lang, 'dateModified': C.CONTENT_DATE,
            'isPartOf': {'@id': SITE + '/#website'}, 'breadcrumb': {'@id': url + '#breadcrumb'}, 'mainEntity': {'@id': url + '#service'}}
    service = {'@type': 'Service', '@id': url + '#service', 'name': h1, 'serviceType': t['offers'][offer],
               'provider': {'@id': SITE + '/#business'}, 'areaServed': area}
    if price:
        service['offers'] = {'@type': 'Offer', 'priceCurrency': 'EUR',
                             'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': price, 'priceCurrency': 'EUR'}}
    trail = [(t['route_home'], t['path'])] + parents + [(h1, path)]
    crumbs = {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + p} for i, (n, p) in enumerate(trail, 1)]}
    return [page, service, crumbs, ld_faq(url, lang, faq)]

def ld_place(lang, d):
    k = KIND[d['kind']]
    name = d[lang][0]
    return ld_page(lang, place_path(lang, d), place_title(lang, d), place_desc(lang, d), tk(lang, d, 'h1').format(name=name),
                   k['offer'], [k['origin_ld'], {'@type': k['place'], 'name': name}], place_parents(lang, d),
                   place_faq_items(lang, d), d.get('price'))

def ld_home(lang):
    t = T[lang]
    url = SITE + t['path']
    biz = {
        '@type': 'LocalBusiness', '@id': SITE + '/#business', 'name': C.BRAND,
        'description': t['ld_desc'], 'url': SITE + '/', 'email': val('EMAIL'),
        'image': SITE + '/og.jpg', 'logo': SITE + '/apple-touch-icon.png',
        'currenciesAccepted': 'EUR', 'paymentAccepted': t['payment'], 'knowsLanguage': ['es', 'en'],
        'address': {'@type': 'PostalAddress', 'addressLocality': C.BASE_TOWN, 'addressRegion': C.BASE_REGION, 'addressCountry': 'ES'},
        'areaServed': [AIRPORT, {'@type': 'AdministrativeArea', 'name': 'Costa del Sol'}] + [{'@type': 'City', 'name': a} for a in AREA],
        'openingHoursSpecification': {'@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
            'opens': '00:00', 'closes': '23:59'},
        # Solo WhatsApp: sin 'telephone', para que Google no ofrezca un botón de llamar.
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'reservations', 'url': f'https://wa.me/{val("PHONE")}',
                         'availableLanguage': ['es', 'en']},
        'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': o}} for o in t['offers']],
    }
    if C.GEO:
        biz['geo'] = {'@type': 'GeoCoordinates', 'latitude': C.GEO[0], 'longitude': C.GEO[1]}
    same = list(C.SAME_AS) + ([C.GOOGLE_REVIEWS_URL] if C.GOOGLE_REVIEWS_URL else [])
    if same:
        biz['sameAs'] = list(dict.fromkeys(same))
    web = {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': C.BRAND,
           'inLanguage': LANGS, 'publisher': {'@id': SITE + '/#business'}}
    page = {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': t['title'], 'description': t['desc'],
            'inLanguage': lang, 'dateModified': C.CONTENT_DATE, 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#business'}}
    return [biz, web, page, ld_faq(url, lang, faq_items(lang))]


# --- portada (ES y EN) ----------------------------------------------------------------------
def home(lang):
    t = T[lang]
    alternates = ALTERNATES
    out = head(lang, t['title'], t['desc'], t['path'], alternates=alternates, og=True, ld=ld_home(lang))
    out += '<body>\n' + header(lang) + '<main>\n'

    # «Grupos: varios coches a la vez»: la misma etiqueta y valor que la ficha
    groups = f"{t['facts']['groups']}: {t['groups_value'][0].lower()}{t['groups_value'][1:]}"
    checks = ''.join(f'<span>{CHECK}{fmt(c, hours=t["hours"], langs=t["langs"], groups=groups)}</span>' for c in t['checks'])
    chat = ''.join(f'<div class="msg {who}">{fmt(m)}</div>' for who, m in t['chat'])
    out += f'''<section id="top" class="hero">
<div class="wrap">
<div class="hero-top">
<h1><span class="eyebrow on-dark">{DOT}<span>{t['eyebrow']}<span class="eb-more">{t['eyebrow_more']}</span></span></span> <span class="h1-main">{t['h1']}</span></h1>
</div>
<div class="hero-copy">
{go_form(lang)}<p class="promise">{t['promise']}</p>
<p class="summary">{t['summary']}</p><p class="sub">{t['sub']}</p>
<div class="hero-checks">{checks}</div>
</div>
<div class="chat-col">
<div class="chat" role="img" aria-label="{t['chat_label']}">
<div class="chat-head"><div class="chat-avatar" aria-hidden="true">{FAVICON}</div><div><span class="chat-name">{C.BRAND}</span><span class="chat-status">{t['chat_status']}</span></div></div>
{chat}
</div>
<p class="chat-note" aria-hidden="true">{t['chat_label']}</p>
</div>
</div>
</section>
'''
    strip = list(t['strip'])
    if C.GOOGLE_REVIEWS_COUNT:
        r = t['strip_reviews'].format(n=C.GOOGLE_REVIEWS_COUNT)
        strip.insert(0, f'<a href="{esc(C.GOOGLE_REVIEWS_URL)}">{r}</a>' if C.GOOGLE_REVIEWS_URL else r)
    out += f'<section class="strip" aria-label="{t["strip_label"]}"><div class="wrap">' + ''.join(f'<span>{s}</span>' for s in strip) + '</div></section>\n'

    out += f'''<section id="como" class="section">
<div class="wrap">
<div class="section-head"><span class="eyebrow">{t['how_eyebrow']}</span><h2>{t['how_h2']}</h2><p class="lead">{t['how_lead']}</p></div>
<div class="grid-3">{steps_html(t['steps'])}</div>
</div>
</section>
'''
    # Cada zona lleva a su página de traslado desde el aeropuerto (el WhatsApp está en el buscador, los chips y esa página)
    cards = place_cards(lang, DEST)
    chips = ''.join(f'<a class="chip" href="{link(lang, m)}">{n}</a>' for n, m in t['chips'])
    out += f'''<section id="destinos" class="section sand">
<div class="wrap">
<div class="section-head"><span class="eyebrow">{t['dest_eyebrow']}</span><h2>{t['dest_h2']}</h2><p class="lead">{t['dest_lead']}</p></div>
<div class="grid-4">
{cards}</div>
<div class="chips">{chips}</div>
</div>
</section>
'''
    if C.MAX_PAX:
        n, cars = group_example()
        gcards = ''.join(f'<a class="card dest" href="{link(lang, m)}"><h3>{h}</h3><p class="dest-note">{d}</p>'
                         f'<span class="dest-cta">{t["dest_cta"]}</span></a>\n' for h, _, d, m in t['group_types'])
        out += f'''<section id="grupos" class="section">
<div class="wrap">
<div class="section-head"><span class="eyebrow">{t['groups_eyebrow']}</span><h2>{t['groups_h2']}</h2><p class="lead">{t['groups_lead']}</p></div>
<p class="group-example">{t['groups_example'].format(n=n, cars=cars)}</p>
<div class="grid-4">
{gcards}</div>
</div>
</section>
'''
    out += f'''<section id="equipo" class="section team">
<div class="wrap">
<div class="section-head"><span class="eyebrow on-dark">{t['team_eyebrow']}</span><h2>{t['team_h2']}</h2><p class="lead">{t['team_lead']}</p></div>
{facts(lang)}
</div>
</section>
'''
    if C.REVIEWS:
        quotes = ''
        for r in C.REVIEWS:
            la = f' lang="{r["lang"]}"' if r.get('lang') and r['lang'] != lang else ''
            quotes += (f'<blockquote class="card"{la}><span class="stars" role="img" aria-label="{t["stars_label"]}">★★★★★</span>'
                       f'<p>{esc(r["text"])}</p><cite>{esc(r["name"])} · {esc(r["route"])}</cite></blockquote>\n')
        more = f'<a href="{esc(C.GOOGLE_REVIEWS_URL)}">{t["reviews_all"]}</a>' if C.GOOGLE_REVIEWS_URL else ''
        out += f'''<section class="section" aria-labelledby="reviews-title">
<div class="wrap">
<div class="reviews-head"><h2 id="reviews-title">{t['reviews_h2']}</h2>{more}</div>
<div class="grid-3">
{quotes}</div>
</div>
</section>
'''
    out += faq_section(t, faq_items(lang)) + cta_section(lang) + '</main>\n'
    return out + footer(lang)


# --- piezas que comparten la portada y las páginas de trayecto -------------------------------
def steps_html(items):
    return ''.join(f'<div class="card"><span class="step-num">{i}</span><h3>{h}</h3><p class="dest-note">{p}</p></div>' for i, (h, p) in enumerate(items, 1))

def place_cards(lang, items):
    """Tarjetas que llevan a la página de cada lugar: destinos en la portada, campos en la de golf."""
    out = ''
    for d in items:
        price = f'<p class="dest-note"><strong>{cap(place_price(lang, d))}</strong></p>' if 'price' in d else ''
        out += (f'<a class="card dest" href="{place_path(lang, d)}"><h3>{d[lang][0]}</h3>'
                f'<p class="dest-note">{d[lang][1]}</p>{price}<span class="dest-cta">{tk(lang, d, "card")}</span></a>\n')
    return out

def service_hero(lang, parents, name, eyebrow, h1, lead, msg, box):
    """Cabecera de una página de servicio: migas, h1, botón de WhatsApp y ficha."""
    t = T[lang]
    trail = ''.join(f'<a href="{p}">{n}</a> › ' for n, p in [(t['route_home'], t['path'])] + parents)
    return f'''<section class="section team route-hero">
<div class="wrap">
<div class="section-head">
<p class="crumbs">{trail}{name}</p>
<span class="eyebrow on-dark">{DOT}<span>{eyebrow}</span></span>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<a class="btn btn-wa" href="{wa(msg)}">{wa_icon(20)}{t['cta_hero']}</a>
</div>
{box}
</div>
</section>
'''

def faq_section(t, items):
    """FAQ visible. ld_faq() pinta el FAQPage con los mismos items."""
    faq = ''.join(f'<details><summary>{fmt(q, **x)}</summary><p>{fmt(a, **x)}</p></details>\n' for q, a, x in items)
    return f'''<section id="faq" class="section sand faq">
<div class="wrap">
<h2>{t['faq_h2']}</h2>
<div>
{faq}</div>
</div>
</section>
'''

def cta_section(lang, msg=None):
    t = T[lang]
    return f'''<section class="section">
<div class="wrap">
<div class="cta-box">
<div><h2>{t['cta_h2']}</h2><p>{t['cta_p']}</p></div>
<div class="cta-actions">
<a class="btn btn-navy" href="{wa(msg or t['wa_generic'])}">{wa_icon(20)}{t['cta_final']}</a>
{share_link(lang)}
</div>
</div>
</div>
</section>
'''


# --- página de lugar: traslado desde el aeropuerto a una zona o a un campo de golf -----------------
def place_page(lang, d):
    t = T[lang]
    name, note, to, text = d[lang]
    x = place_extra(lang, d)
    alternates = place_alternates(d)
    h1 = tk(lang, d, 'h1').format(name=name)
    msg = tk(lang, d, 'wa').format(to=to)
    out = head(lang, place_title(lang, d), place_desc(lang, d), place_path(lang, d),
               alternates=alternates, og=True, ld=ld_place(lang, d))
    out += '<body>\n' + header(lang, dict(alternates)) + '<main>\n'

    rows = [('price', cap(x['price']))] if 'price' in x else []
    rows += [('time', t['route_time'].format(dur=x['dur'])), ('dist', f"{x['km']} km")]
    if C.INCLUDED:
        rows.append(('incl', cap(included_text(lang))))
    box = facts_box(f"{KIND[d['kind']]['origin']} → {name}", rows + booking_rows(t), {**t['facts'], **t['route_facts']})
    out += service_hero(lang, place_parents(lang, d), name, tk(lang, d, 'eyebrow'), h1, tk(lang, d, 'lead').format(name=name), msg, box)
    out += f'''<section class="section">
<div class="wrap">
<div class="section-head"><h2>{tk(lang, d, 'zones_h2').format(name=name)}</h2><p class="lead">{text}</p><p class="dest-note">{note}</p></div>
<div class="grid-3">{steps_html(t['steps'])}</div>
</div>
</section>
'''
    out += faq_section(t, place_faq_items(lang, d))
    others = ''.join(f'<a class="chip" href="{place_path(lang, o)}">{o[lang][0]}</a>' for o in KIND[d['kind']]['items'] if o is not d)
    out += f'''<section class="section">
<div class="wrap">
<h2>{tk(lang, d, 'more_h2')}</h2>
<div class="chips">{others}</div>
</div>
</section>
'''
    return out + cta_section(lang, msg) + '</main>\n' + footer(lang)


# --- páginas de servicio: golf (con sus campos), puerto, estación, bodas y chófer por horas -------------
#     Una sola plantilla; cada servicio pone sus textos en T con su prefijo (golf_hub_*, port_*…).
def golf_extra(lang):
    """Lo que solo tiene la portada de golf: los campos (cada uno con su página de lugar) y la temporada."""
    t = T[lang]
    return f'''<section class="section sand">
<div class="wrap">
<div class="section-head"><h2>{t['golf_courses_h2']}</h2><p class="lead">{t['golf_courses_lead']}</p></div>
<div class="grid-4">
{place_cards(lang, GOLF)}</div>
</div>
</section>
<section class="section">
<div class="wrap">
<div class="section-head"><h2>{t['golf_winter_h2']}</h2><p class="lead">{t['golf_winter_p']}</p></div>
</div>
</section>
'''

# offer: índice en T[lang]['offers'] · example: clave de la frase destacada (necesita MAX_PAX) · extra: secciones propias
SERVICES = {'golf_hub': {'offer': 3, 'example': 'golf_pack_example', 'extra': golf_extra},
            'port': {'offer': 0}, 'station': {'offer': 0}, 'wed': {'offer': 1}, 'hourly': {'offer': 4}}

def service_faq_items(lang, key):
    """FAQ de un servicio. {mc_*}: el traslado aeropuerto – Málaga centro (puerto y estación están ahí)."""
    mc = next(d for d in DEST if d['slug'] == 'malaga-centro')
    n, cars = group_example()
    extra = {'pax': C.MAX_PAX, 'included': included_text(lang), 'group_n': n, 'group_cars': cars,
             'courses': and_list([g[lang][0] for g in GOLF], lang),
             'mc_min': place_val(mc, 'min'), 'mc_km': place_val(mc, 'km'), 'mc_price': place_price(lang, mc)}
    return with_data(T[lang][f'{key}_faq'], extra)

def service_page(lang, key):
    t, sv = T[lang], SERVICES[key]
    tx = lambda k: t[f'{key}_{k}']
    path, alternates, faq = service_path(lang, key), alts(lambda l: service_path(l, key)), service_faq_items(lang, key)
    area = [AIRPORT, {'@type': 'AdministrativeArea', 'name': 'Costa del Sol'}]
    out = head(lang, tx('title'), tx('desc'), path, alternates=alternates, og=True,
               ld=ld_page(lang, path, tx('title'), tx('desc'), tx('h1'), sv['offer'], area, [], faq))
    out += '<body>\n' + header(lang, dict(alternates)) + '<main>\n'
    rows = [('incl', cap(included_text(lang)))] if C.INCLUDED else []
    box = facts_box(tx('box'), rows + booking_rows(t), {**t['facts'], **t['route_facts']})
    out += service_hero(lang, [], tx('name'), tx('eyebrow'), tx('h1'), tx('lead'), tx('wa'), box)
    example = f'<p class="group-example">{t[sv["example"]].format(pax=C.MAX_PAX)}</p>\n' if sv.get('example') and C.MAX_PAX else ''
    out += f'''<section class="section">
<div class="wrap">
<div class="section-head"><h2>{tx('pack_h2')}</h2><p class="lead">{tx('pack_lead')}</p></div>
{example}<div class="grid-3">{steps_html(tx('pack'))}</div>
</div>
</section>
'''
    out += sv['extra'](lang) if sv.get('extra') else ''
    return out + faq_section(t, faq) + cta_section(lang, tx('wa')) + '</main>\n' + footer(lang)


# --- páginas legales (solo ES, noindex) y 404 --------------------------------------------
def legal_page(slug):
    p = LEGAL[slug]
    body = p['body'].format(**{k: hv(k) for k in ('RAZON_SOCIAL', 'CIF', 'LEGAL_ADDRESS', 'EMAIL', 'VTC_NO', 'DOMAIN')},
                            PHONE=phone_display(), LEGAL_DATE=C.LEGAL_DATE)
    out = head('es', f'{p["title"]} · {C.BRAND}', p['desc'], f'/{slug}/', robots=NOINDEX)
    return out + '<body>\n' + header('es') + f'<main class="wrap doc">\n<h1>{p["title"]}</h1>\n{body}\n</main>\n' + footer('es')

def moved_pages():
    """[(ruta antigua, pintar)] de los traslados de content.MOVED: aviso noindex que redirige a la página actual."""
    out = []
    for old, new in MOVED.items():
        d = next(x for x in DEST if x['slug'] == new)
        for lang in LANGS:
            out.append((T[lang]['path'] + T[lang]['route_slug'].format(slug=old) + '/', lambda lang=lang, d=d, old=old: moved_page(lang, d, old)))
    return out

def moved_page(lang, d, old):
    t = T[lang]
    new = place_path(lang, d)
    old_path = t['path'] + t['route_slug'].format(slug=old) + '/'
    h1 = tk(lang, d, 'h1').format(name=d[lang][0])
    out = head(lang, place_title(lang, d), place_desc(lang, d), old_path, robots=NOINDEX, moved_to=new)
    return out + '<body>\n' + header(lang) + f'''<main class="wrap doc">
<h1>{t['moved_h1']}</h1>
<p>{t['moved_p'].format(name=d[lang][0])}</p>
<p><a href="{new}">{h1}</a></p>
</main>
''' + footer(lang)

def page_404():
    other_langs = ' · '.join(f'<a href="{T[l]["path"]}" lang="{l}" hreflang="{l}">{LANG_NAMES[l]}</a>' for l in LANGS[1:])
    out = head('es', f'Página no encontrada · {C.BRAND}', f'Esta página no existe. Vuelve al inicio de {C.BRAND}, transfer privado en Málaga y Costa del Sol.', '/404.html', robots=NOINDEX)
    return out + '<body>\n' + header('es') + f'''<main class="wrap doc">
<h1>Esta página no existe</h1>
<p>Puede que el enlace esté mal escrito o que la página se haya movido.</p>
<p><a href="/">Ir al inicio</a> · {other_langs}</p>
<a class="btn btn-wa" href="{wa(T['es']['wa_generic'])}">{wa_icon(20)}{T['es']['cta_nav']}</a>
</main>
''' + footer('es')


# --- ficheros de indexación ------------------------------------------------------------------
def robots_txt():
    return f'''# {C.BRAND} · robots.txt
# Política: la tienda abierta. Buscadores y asistentes de IA (búsqueda, citas y entrenamiento)
# pueden leer toda la web; que nos citen es lo que buscamos. No hay zonas privadas que proteger:
# las páginas legales llevan noindex en su propia etiqueta, no aquí (si se bloquearan, Google
# no podría ver ese noindex).
User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
'''

def indexable_pages():
    """[(ruta, alternates, pintar)] de todas las páginas indexables: la misma lista para build() y el sitemap."""
    pages = [(T[l]['path'], ALTERNATES, lambda l=l: home(l)) for l in LANGS]
    for d in DEST:
        pages += [(place_path(l, d), place_alternates(d), lambda l=l, d=d: place_page(l, d)) for l in LANGS]
    for key in SERVICES:
        pages += [(service_path(l, key), alts(lambda l, key=key: service_path(l, key)), lambda l=l, key=key: service_page(l, key)) for l in LANGS]
    for d in GOLF + TRIPS:
        pages += [(place_path(l, d), place_alternates(d), lambda l=l, d=d: place_page(l, d)) for l in LANGS]
    return pages

def sitemap_xml():
    urls = ''
    for path, alternates, _ in indexable_pages():
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{p}"/>' for h, p in alternates)
        urls += f'<url><loc>{SITE}{path}</loc><lastmod>{C.CONTENT_DATE}</lastmod>{alts}</url>\n'
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + urls + '</urlset>\n')


# --- montaje --------------------------------------------------------------------------------
def write(out, rel, content):
    path = os.path.join(out, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(minify_html(wa_new_tab(content)) if rel.endswith('.html') else content)

def build(out):
    for path, _, render in indexable_pages():
        write(out, path.lstrip('/') + 'index.html', render())
    for slug in LEGAL:
        write(out, f'{slug}/index.html', legal_page(slug))
    for path, render in moved_pages():
        write(out, path.lstrip('/') + 'index.html', render())
    write(out, '404.html', page_404())
    write(out, 'robots.txt', robots_txt())
    write(out, 'sitemap.xml', sitemap_xml())
    write(out, f'{C.INDEXNOW_KEY}.txt', C.INDEXNOW_KEY)
    write(out, '.nojekyll', '')
    if C.DOMAIN:
        write(out, 'CNAME', C.DOMAIN + '\n')
    shutil.copytree(os.path.join(SRC, 'assets'), os.path.join(out, 'assets'), dirs_exist_ok=True)
    for f in os.listdir(os.path.join(SRC, 'static')):
        shutil.copy(os.path.join(SRC, 'static', f), os.path.join(out, f))
    shutil.copy(os.path.join(BRAND, 'favicon.svg'), os.path.join(out, 'favicon.svg'))

def main():
    if MODE not in ('prod', 'preview'):
        sys.exit('uso: python3 src/build.py prod|preview')
    if MODE == 'prod':
        missing = [n for n in C.REQUIRED if getattr(C, n) in (None, '')]
        if missing:
            print('NO SE PUBLICA: faltan datos obligatorios en src/config.py:')
            for n in missing:
                print('  -', n)
            sys.exit(1)
        tmp = tempfile.mkdtemp(prefix='vaiven-')
        build(tmp)
        errors = check.run(tmp, domain=C.DOMAIN)
        if errors:
            print('NO SE PUBLICA: check.py ha encontrado fallos (docs/ sin tocar):')
            for e in errors:
                print('  -', e)
            shutil.rmtree(tmp)
            sys.exit(1)
        shutil.rmtree(OUT, ignore_errors=True)
        shutil.move(tmp, OUT)
        print(f'OK: docs/ generado y verificado ({SITE})')
    else:
        shutil.rmtree(OUT, ignore_errors=True)
        build(OUT)
        errors = check.run(OUT, allow_holes=True)
        holes = check.holes(OUT)
        print(f'preview/ generado · huecos pendientes: {", ".join(holes) or "ninguno"}')
        for e in errors:
            print('  FALLO -', e)
        sys.exit(1 if errors else 0)

if __name__ == '__main__':
    main()
