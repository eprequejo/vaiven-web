# -*- coding: utf-8 -*-
"""python3 -m unittest src/test_check.py  — el gate debe pasar con datos completos y caer con cada rotura."""
import os, re, shutil, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config
CIF_REAL, ADDRESS_REAL = config.CIF, config.LEGAL_ADDRESS  # antes de que FAKE los sustituya

FAKE = dict(DOMAIN='example.test', PHONE='34600000000', VTC_NO='MA-0000', RAZON_SOCIAL='Prueba S.L.',
            CIF='B00000000', LEGAL_ADDRESS='Calle Prueba 1, Mijas', EMAIL='hola@example.test',
            MAX_PAX=4, INCLUDED=['toll', 'night', 'luggage'])
for k, v in FAKE.items():
    setattr(config, k, v)
import build, check  # build lee config al importarse: después de rellenarlo
# Minutos, km y precio de prueba para zonas y campos (los reales los pone Estela en content.DEST y content.GOLF)
for _d in build.DEST + build.GOLF + build.TRIPS:
    _d['min'], _d['km'] = _d['min'] or 30, _d['km'] or 25
    if 'price' in _d:
        _d['price'] = _d['price'] or 60
GOLF_HUB_ES, COURSE_ES = 'traslados-golf-costa-del-sol', 'traslado-golf-mijas-golf'
ROUTE_ES, ROUTE_EN = 'aeropuerto-malaga-marbella', 'en/malaga-airport-marbella'


class Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.good = tempfile.mkdtemp()
        build.build(cls.good)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.good)

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        shutil.copytree(self.good, self.dir, dirs_exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def edit(self, rel, old, new):
        p = os.path.join(self.dir, rel)
        txt = open(p, encoding='utf-8').read()
        self.assertIn(old, txt)
        open(p, 'w', encoding='utf-8').write(txt.replace(old, new, 1))

    def errors(self):
        return check.run(self.dir, domain='example.test')

    def assertFails(self, needle):
        errs = self.errors()
        self.assertTrue(any(needle in e for e in errs), f'esperaba "{needle}" en {errs}')

    def test_complete_site_passes(self):
        self.assertEqual(self.errors(), [])

    def test_hole(self):
        self.edit('index.html', 'MA-0000', 'HUECO:VTC_NO')
        self.assertFails('hueco sin rellenar: VTC_NO')

    def test_template_hole(self):
        self.edit('index.html', 'Prueba S.L.', '[RAZÓN SOCIAL]')
        self.assertFails('hueco sin rellenar: [RAZÓN SOCIAL]')

    def test_wrong_domain(self):
        self.assertTrue(any('esperado https://otro.test' in e for e in check.run(self.dir, domain='otro.test')))

    def test_one_way_hreflang(self):
        self.edit('en/index.html', '<link rel="alternate" hreflang="es" href="https://example.test/">\n', '')
        self.assertFails('hreflang no recíproco')

    def test_bad_jsonld(self):
        self.edit('index.html', '"@graph":[', '"@graph":[,')
        self.assertFails('JSON-LD no parsea')

    def test_faq_diverges(self):
        self.edit('index.html', '<summary>¿Puedo cancelar un transfer?', '<summary>¿Puedo anular un transfer?')
        self.assertFails('FAQPage no coinciden')

    def test_broken_link(self):
        self.edit('index.html', 'href="/privacidad/"', 'href="/privacy/"')
        self.assertFails('enlace roto /privacy/')

    def test_broken_anchor(self):
        self.edit('index.html', 'id="faq"', 'id="preguntas"')
        self.assertFails('ancla inexistente')

    def test_two_h1(self):
        self.edit('index.html', '<h2>Preguntas frecuentes</h2>', '<h1>Preguntas frecuentes</h1>')
        self.assertFails('2 <h1>')

    def test_long_title(self):
        self.edit('en/index.html', '<title>', '<title>' + 'x' * 30)
        self.assertFails('title de')

    def test_noindex_on_home(self):
        self.edit('index.html', 'content="index,follow', 'content="noindex,follow')
        self.assertFails('sitemap')

    def test_canonical(self):
        self.edit('en/index.html', '<link rel="canonical" href="https://example.test/en/">', '<link rel="canonical" href="https://example.test/">')
        self.assertFails('canonical')

    def test_external_css(self):
        self.edit('index.html', '</head>', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit"></head>')
        self.assertFails('hoja de estilos externa')

    def test_internal_file_published(self):
        open(os.path.join(self.dir, 'notas.md'), 'w').write('x')
        self.assertFails('no debe publicarse: notas.md')

    def test_html_budget(self):
        self.edit('index.html', '</main>', os.urandom(20000).hex() + '</main>')
        self.assertFails('bytes gzip')

    def test_no_phone_calls(self):
        self.edit('index.html', '</main>', '<a href="tel:+34600000000">Llámanos</a></main>')
        self.assertFails('enlace de llamada')

    def test_no_telephone_in_jsonld(self):
        self.edit('index.html', '"@type":"LocalBusiness",', '"@type":"LocalBusiness","telephone":"+34600000000",')
        self.assertFails('telephone en JSON-LD')

    def first_answer(self, rel):
        txt = open(os.path.join(self.dir, rel), encoding='utf-8').read()
        return re.search(r'<details><summary>[^<]*</summary><p>([^<]*)</p>', txt).group(1)

    def replace_answer(self, rel, new):
        """Cambia la primera respuesta en el <details> y en el FAQPage a la vez (siguen coincidiendo)."""
        p = os.path.join(self.dir, rel)
        old = self.first_answer(rel)
        txt = open(p, encoding='utf-8').read()
        self.assertEqual(txt.count(old), 2)
        open(p, 'w', encoding='utf-8').write(txt.replace(old, new))

    def test_faq_answer_too_short(self):
        self.replace_answer('index.html', 'Sí, claro.')
        self.assertFails('palabras')

    def test_faq_answer_too_long(self):
        self.replace_answer('en/index.html', ' '.join(['word'] * 120))
        self.assertFails('palabras')

    def test_faq_visible_answer_differs_from_jsonld(self):
        self.edit('index.html', self.first_answer('index.html'), 'Otra respuesta distinta a la del JSON-LD, ' * 4)
        self.assertFails('respuesta visible')

    def test_whatsapp_message_with_blanks(self):
        self.edit('index.html', 'text=Hola%2C%20quiero%20reservar%20un%20traslado', 'text=Hola%2C%20de%20%5Borigen%5D%20a%20%5Bdestino%5D')
        self.assertFails('huecos para rellenar')

    def test_form_posting_elsewhere(self):
        self.edit('index.html', '<form class="go" action="https://wa.me/', '<form class="go" action="https://evil.test/')
        self.assertFails('solo se permite wa.me')

    def test_whatsapp_link_same_tab(self):
        self.edit('index.html', '<a target="_blank" rel="noopener" class="wa-float"', '<a class="wa-float"')
        self.assertFails('pestaña nueva')

    def test_sitemap_hreflang_differs_from_page(self):
        self.edit('sitemap.xml', 'hreflang="x-default" href="https://example.test/en/"', 'hreflang="x-default" href="https://example.test/"')
        self.assertFails('sitemap: hreflang de')

    def test_lang(self):
        self.edit('en/index.html', '<html lang="en">', '<html lang="es">')
        self.assertFails('lang="es", esperado "en"')

    # --- páginas de trayecto ---
    def test_place_pages_exist_in_every_language(self):
        for d in build.DEST + build.GOLF + build.TRIPS:
            for lang in build.LANGS:
                self.assertTrue(os.path.isfile(os.path.join(self.dir, build.place_path(lang, d).lstrip('/'), 'index.html')))

    def test_service_pages_exist_in_every_language(self):
        for key in build.SERVICES:
            for lang in build.LANGS:
                self.assertTrue(os.path.isfile(os.path.join(self.dir, build.service_path(lang, key).lstrip('/'), 'index.html')))

    def test_service_not_linked_from_home(self):
        """Bodas se enlaza desde un chip y desde la tarjeta de Grupos: sin los dos enlaces, el gate cae."""
        href = f'href="{build.service_path("es", "wed")}"'
        with open(os.path.join(self.dir, 'index.html'), encoding='utf-8') as f:
            n = f.read().count(href)
        self.assertEqual(n, 2)
        for _ in range(n):
            self.edit('index.html', href, 'href="/#destinos"')
        self.assertFails(f'{build.service_path("es", "wed")}: no está enlazada desde la portada /')

    def test_route_not_linked_from_home(self):
        self.edit('index.html', f'href="/{ROUTE_ES}/"', 'href="/#destinos"')
        self.assertFails(f'/{ROUTE_ES}/: no está enlazada desde la portada /')

    def test_route_missing_in_one_language(self):
        os.remove(os.path.join(self.dir, ROUTE_EN, 'index.html'))
        self.assertFails(f'/{ROUTE_EN}/, que no existe')

    def test_route_lang(self):
        self.edit(f'{ROUTE_EN}/index.html', '<html lang="en">', '<html lang="es">')
        self.assertFails('lang="es", esperado "en"')

    def test_route_faq_diverges(self):
        self.edit(f'{ROUTE_ES}/index.html', '<summary>¿Dónde me espera', '<summary>¿Dónde me recoge')
        self.assertFails('FAQPage no coinciden')

    def assertHoleWithout(self, d, key, hole):
        """Sin el dato real el lugar no se publica: nunca se inventa."""
        saved, d[key] = d[key], None
        out = tempfile.mkdtemp()
        try:
            build.build(out)
            errs = check.run(out, domain='example.test')
            self.assertTrue(any(f'hueco sin rellenar: {hole}' in e for e in errs), errs)
        finally:
            d[key] = saved
            shutil.rmtree(out)

    def test_route_without_time_is_a_hole(self):
        self.assertHoleWithout(build.DEST[0], 'min', 'RUTA_MIJAS_PUEBLO_MIN')

    def test_route_without_price_is_a_hole(self):
        self.assertHoleWithout(build.DEST[0], 'price', 'RUTA_MIJAS_PUEBLO_PRICE')

    def test_golf_course_without_km_is_a_hole(self):
        self.assertHoleWithout(build.GOLF[0], 'km', 'GOLF_MIJAS_GOLF_KM')

    def test_route_price_is_everywhere(self):
        """El precio sale de un solo sitio: ficha, FAQ, description, JSON-LD y tarjeta de la portada."""
        d = next(x for x in build.DEST if x['slug'] == 'marbella')  # la zona de ROUTE_ES
        n = d['price']
        with open(os.path.join(self.dir, ROUTE_ES, 'index.html'), encoding='utf-8') as f:
            txt = f.read()
        self.assertEqual(txt.count(f'desde {n} €') + txt.count(f'Desde {n} €'), 5)  # description ×3 (meta, og, JSON-LD), ficha, FAQ
        self.assertIn(f'"minPrice":{n}', txt)
        with open(os.path.join(self.dir, 'index.html'), encoding='utf-8') as f:
            home = f.read()
        for x in build.DEST:
            self.assertIn(f'Desde {x["price"]} €', home)

    # --- páginas movidas (content.MOVED): redirigen a la nueva y no se indexan ---
    MOVED_ES = 'aeropuerto-malaga-benalmadena-torremolinos'

    def test_moved_page_redirects_to_the_new_one(self):
        with open(os.path.join(self.dir, self.MOVED_ES, 'index.html'), encoding='utf-8') as f:
            txt = f.read()
        self.assertIn('<meta http-equiv="refresh" content="0;url=https://example.test/aeropuerto-malaga-benalmadena/">', txt)
        self.assertIn('<link rel="canonical" href="https://example.test/aeropuerto-malaga-benalmadena/">', txt)
        self.assertIn('noindex', txt)
        with open(os.path.join(self.dir, 'sitemap.xml'), encoding='utf-8') as f:
            self.assertNotIn(self.MOVED_ES, f.read())

    def test_moved_page_to_nowhere(self):
        self.edit(f'{self.MOVED_ES}/index.html', 'content="0;url=https://example.test/aeropuerto-malaga-benalmadena/"', 'content="0;url=https://example.test/no-existe/"')
        self.assertFails('que no existe o no es indexable')

    def test_moved_page_indexable(self):
        self.edit(f'{self.MOVED_ES}/index.html', 'content="noindex,follow"', 'content="index,follow"')
        self.assertFails('página movida sin noindex')

    # --- golf: la portada cuelga de la portada del sitio y los campos, de ella ---
    def test_golf_hub_not_linked_from_home(self):
        with open(os.path.join(self.dir, 'index.html'), encoding='utf-8') as f:
            n = f.read().count(f'href="/{GOLF_HUB_ES}/"')
        for _ in range(n):
            self.edit('index.html', f'href="/{GOLF_HUB_ES}/"', 'href="/#destinos"')
        self.assertFails(f'/{GOLF_HUB_ES}/: no está enlazada desde la portada /')
        self.assertFails(f'/{COURSE_ES}/: no está enlazada desde la portada /')

    def test_golf_course_orphan(self):
        self.edit(f'{GOLF_HUB_ES}/index.html', f'href="/{COURSE_ES}/"', f'href="/{GOLF_HUB_ES}/"')
        self.assertFails(f'/{COURSE_ES}/: no está enlazada desde la portada /')


class TitularMirror(unittest.TestCase):
    """El titular es el mismo que el de Nautelia: si allí cambia el CIF, aquí debe cambiar también."""
    NAUTELIA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'nautelia-landing', 'src', 'parts.py')

    # Sin skipUnless: un guard entre repos que se salta solo cuando falta el otro repo se apaga
    # sin avisar (lección de Padelia, CLAUDE.md). Saltarlo es un acto explícito: VAIVEN_SKIP_MIRROR=1.
    def test_cif_matches_nautelia(self):
        if os.environ.get('VAIVEN_SKIP_MIRROR') == '1':
            self.skipTest('VAIVEN_SKIP_MIRROR=1')
        self.assertTrue(os.path.exists(self.NAUTELIA), f'falta el espejo {self.NAUTELIA}')
        with open(self.NAUTELIA, encoding='utf-8') as f:
            src = f.read()
        self.assertEqual(re.search(r"^CIF = '([^']+)'", src, re.M).group(1), CIF_REAL)

    def test_address_matches_nautelia(self):
        if os.environ.get('VAIVEN_SKIP_MIRROR') == '1':
            self.skipTest('VAIVEN_SKIP_MIRROR=1')
        path = os.path.join(os.path.dirname(self.NAUTELIA), 'build.py')
        self.assertTrue(os.path.exists(path), f'falta el espejo {path}')
        with open(path, encoding='utf-8') as f:
            src = f.read()
        self.assertEqual(re.search(r"^ADDRESS = '([^']+)'", src, re.M).group(1), ADDRESS_REAL)


class NoInventedData(unittest.TestCase):
    def test_without_data_its_questions_disappear(self):
        """Una pregunta que necesita un dato de config (plazas, qué incluye) no sale si falta: nunca se inventa."""
        saved = {n: getattr(config, n) for n in ('MAX_PAX', 'INCLUDED')}
        for n in saved:
            setattr(config, n, None)
        out = tempfile.mkdtemp()
        try:
            build.build(out)
            for lang in build.LANGS:
                with open(os.path.join(out, build.T[lang]['path'].lstrip('/'), 'index.html'), encoding='utf-8') as f:
                    txt = f.read()
                gated = [q for q, a, needs in build.T[lang]['faq'] if needs]
                self.assertEqual(len(gated), 3)
                for q in gated:
                    self.assertNotIn(q, txt)
                d = build.DEST[0]
                with open(os.path.join(out, build.place_path(lang, d).lstrip('/'), 'index.html'), encoding='utf-8') as f:
                    txt = f.read()
                gated = [q.format(name=d[lang][0]) for q, a, needs in build.T[lang]['route_faq'] if needs]
                self.assertEqual(len(gated), 1)
                for q in gated:
                    self.assertNotIn(q, txt)
            self.assertEqual(check.run(out, domain='example.test'), [])
        finally:
            for n, v in saved.items():
                setattr(config, n, v)
            shutil.rmtree(out)


if __name__ == '__main__':
    unittest.main()
