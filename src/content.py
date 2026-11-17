# -*- coding: utf-8 -*-
"""Textos de la web en ES y EN. {brand} = config.BRAND (se resuelve al final de este fichero);
{vtc} y los de la FAQ los rellena build.py desde config.py.

Lo que es igual en los dos idiomas (minutos de trayecto, slugs) va una sola vez fuera del dict de idioma.
"""
from config import BRAND

T = {
'es': {
    'path': '/',
    'lang_label': 'Idioma',
    'serial_comma': True,
    'locale': 'es_ES',
    'title': 'Transfer aeropuerto Málaga y chófer privado · {brand}',
    'desc': 'Transfer privado y chófer en Málaga y la Costa del Sol: aeropuerto, cenas, golf, bodas y excursiones. Precio cerrado por WhatsApp y pagas al llegar.',
    'og_title': '{brand} · Un mensaje. Una persona. Un precio.',
    'og_desc': 'Transfer privado en Málaga y Costa del Sol. Escribes por WhatsApp, te contesta una persona real con el precio cerrado y pagas al llegar.',
    'nav': [('#como', 'Cómo funciona'), ('#destinos', 'Destinos'), ('#grupos', 'Grupos'), ('#equipo', 'Equipo'), ('#faq', 'Preguntas')],
    'nav_label': 'Secciones',
    'cta_nav': 'Reservar',
    'share_nav': 'Compartir',
    'wa_generic': 'Hola, quiero reservar un traslado',
    'go_q': '¿A dónde vas?',
    'go_ph': 'Marbella, aeropuerto, Granada…',
    'wa_to': ' a ',
    'wa_alt': '¿No se abre WhatsApp? Escríbenos al',
    # Va dentro del <h1> (palabras clave + lema). eyebrow_more se oculta en móvil para que quepa en una línea.
    'eyebrow': 'Transfer privado y chófer · Málaga',
    'eyebrow_more': ' y Costa del Sol',
    'h1': 'Un mensaje. Una persona. Un precio.',
    'summary': '{brand} es un servicio de transfer privado y chófer con autorización VTC, con base en Mijas (Málaga). Te llevamos donde quieras: al aeropuerto, a cenar, al golf o a una boda en la Costa del Sol, o más lejos, a Granada, Sevilla o Gibraltar, con precio cerrado por coche, reserva por WhatsApp y pago al llegar.',
    'sub': 'Sin app, sin formulario, sin bot, sin pagar por adelantado. Escribes, te contesta una persona real con el precio cerrado y te dice quién te recoge.',
    'promise': 'Pagas cuando te dejamos en tu destino.',
    'cta_hero': 'Reservar por WhatsApp',
    'checks': ['Aeropuerto, puerto, bodas, golf, excursiones', '{groups}', '{hours}', 'Hablamos {langs}'],
    'hours': '24 h, 365 días',
    'langs': 'español e inglés',
    'chat_label': 'Ejemplo de reserva por WhatsApp',
    'chat_status': 'en línea',
    'chat': [
        ('me', 'Hola! Somos 4, el sábado a las 21:00 de La Cala a Puerto Banús, vamos a cenar 🙂'),
        ('them', 'Hola 👋 La Cala → Puerto Banús, 4 personas, precio cerrado y sin suplementos. ¿Dónde os recojo?'),
        ('me', 'Urb. Calypso, portal 3'),
        ('them', 'Reservado ✅ El sábado a las 21:00 tu conductor os recoge en la puerta, Toyota gris 1234 ABC. Pagáis al llegar: efectivo, tarjeta o Bizum.'),
        ('them', 'Ya voy 🚗'),
    ],
    'strip_label': 'Garantías',
    'strip_reviews': '★★★★★ {n} reseñas en Google',
    'strip': ['Empresa de Mijas', 'Precio cerrado por escrito antes de confirmar', 'Efectivo, tarjeta o Bizum al terminar'],
    'how_eyebrow': 'Cómo funciona',
    'how_h2': 'Así de simple, de verdad',
    'how_lead': 'Nos escribes como escribirías a un amigo que te viene a buscar. Lo demás lo hacemos nosotros.',
    'steps': [
        ('Un mensaje', 'De dónde a dónde, día, hora y cuántos sois. Un WhatsApp y listo. Sin formularios ni cuentas.'),
        ('Una persona', 'Te contesta una persona real, no un bot. Al confirmar te dice quién es tu conductor, el coche y la matrícula, y el día antes te lo reconfirma.'),
        ('Un precio', 'El que te dimos por escrito, sin suplementos ni sorpresas. Llegamos a la hora. Pagas al llegar a tu destino.'),
    ],
    'dest_eyebrow': 'Destinos',
    'dest_h2': 'Transfer privado a donde tú quieras',
    'dest_lead': 'Precio fijo por coche, no por persona, y por escrito antes de confirmar. Te llevamos de puerta a puerta: a cenar, a la playa, al golf, a una boda o al aeropuerto. Estas son las zonas donde más nos movemos; para cualquier otra, pregunta.',
    'dest_cta': 'Pedir precio cerrado →',
    # Páginas de traslado desde el aeropuerto (una por zona de DEST). {name} = nombre de la zona;
    # {min} y {km} = datos del trayecto; {included} y {pax} = los de la FAQ general.
    'route_card': 'Traslado desde el aeropuerto →',
    'route_slug': 'aeropuerto-malaga-{slug}',
    'route_title': 'Transfer aeropuerto Málaga – {name} · {brand}',
    'route_desc': 'Traslado privado del aeropuerto de Málaga a {name}, puerta a puerta: precio cerrado por WhatsApp, conductor en llegadas y pago al llegar.',
    'route_eyebrow': 'Traslado privado desde el aeropuerto',
    'route_h1': 'Traslado del aeropuerto de Málaga a {name}',
    'route_lead': '{brand} te recoge en llegadas del aeropuerto de Málaga y te lleva hasta la puerta de tu alojamiento en {name}. Precio cerrado por coche, por escrito antes de confirmar, y pagas al llegar.',
    'route_facts': {'time': 'Duración aprox.', 'dist': 'Distancia', 'incl': 'Incluye'},
    'route_time': 'Unos {min} min',
    'route_zones_h2': 'Dónde te dejamos en {name}',
    'route_faq': [
        ('¿Cuánto se tarda del aeropuerto de Málaga a {name}?', 'Unos {min} minutos en coche, para unos {km} km, con tráfico normal. En hora punta o en pleno verano puede tardarse algo más, pero el precio cerrado que te damos por WhatsApp no cambia por el tráfico: al llegar a {name} pagas exactamente lo acordado.', []),
        ('¿Dónde me espera el conductor en el aeropuerto de Málaga?', 'En la zona de llegadas. Al confirmar la reserva por WhatsApp te mandamos el nombre del conductor, el coche y la matrícula para que os encontréis sin problema. Si tu vuelo se adelanta o se retrasa, avísanos por el mismo chat y ajustamos la recogida antes de salir hacia {name}.', []),
        ('¿Cuánto cuesta el traslado del aeropuerto de Málaga a {name}?', 'Es un precio cerrado por coche, no por persona, que te damos por escrito por WhatsApp antes de confirmar. Incluye {included}. Caben hasta {pax} personas con su equipaje y, si sois más, mandamos varios coches a la vez. Pagas al llegar, en efectivo, con tarjeta o por Bizum.', ['INCLUDED', 'MAX_PAX']),
    ],
    'route_more_h2': 'Otros traslados desde el aeropuerto',
    'route_home': 'Inicio',
    'route_wa': 'Hola, quiero un traslado del aeropuerto de Málaga a {to}',
    # Sección «¿Sois un grupo?». Los tipos (título, para la FAQ, texto, mensaje de WhatsApp) alimentan la sección y la FAQ.
    'groups_eyebrow': 'Grupos',
    'groups_h2': '¿Sois un grupo?',
    'groups_lead': 'Mandamos varios coches coordinados a la misma hora. Un solo WhatsApp, un solo trato y un precio cerrado para todo el grupo.',
    'groups_example': '<strong>{n} personas</strong> → <strong>{cars} coches</strong>, a la misma hora',
    'and_word': 'y',
    'group_types': [
        ('Bodas e invitados', 'bodas e invitados', 'Del hotel al banquete y de vuelta, con los invitados repartidos en varios coches.', 'Hola, quiero presupuesto para traslados de invitados de una boda'),
        ('Golf', 'grupos de golf', 'Jugadores y bolsas al campo y de vuelta al hotel, todos a la vez.', 'Hola, somos un grupo de golf y queremos un traslado'),
        ('Despedidas y fiestas', 'despedidas y fiestas', 'Ida y vuelta de noche, sin que nadie tenga que conducir.', 'Hola, queremos traslados para una despedida'),
        ('Empresas y eventos', 'empresas o eventos', 'Equipos que llegan al aeropuerto, congresos y cenas de empresa.', 'Hola, queremos traslados para un evento de empresa'),
    ],
    'chips': [
        ('Aeropuerto de Málaga', 'Hola, quiero un traslado desde o hasta el aeropuerto de Málaga'),
        ('Puerto y estación María Zambrano', 'Hola, necesito un traslado desde el puerto o la estación de Málaga'),
        ('Bodas y eventos', 'Hola, quiero presupuesto para traslados de una boda o evento'),
        ('Golf', 'Hola, quiero un traslado a un campo de golf'),
        ('Ronda, Granada, Sevilla, Gibraltar', 'Hola, quiero hacer una excursión'),
        ('Chófer por horas', 'Hola, quiero un conductor por horas'),
        ('Hoteles, apartamentos y empresas', 'Hola, gestiono alojamientos y necesito traslados recurrentes'),
    ],
    'team_eyebrow': 'Quiénes somos',
    'team_h2': 'Tres personas de Mijas, no una app con 500 ciudades',
    # Ficha de datos clave junto a «Quiénes somos» (formato etiqueta → valor: el que más citan los buscadores con IA)
    'facts_h': '{brand} en pocas palabras',
    'facts': {'base': 'Base', 'vtc': 'Autorización VTC', 'area': 'Zona', 'hours': 'Horario', 'langs': 'Idiomas',
              'pax': 'Plazas', 'groups': 'Grupos', 'book': 'Reserva', 'pay': 'Pago'},
    'groups_value': 'Varios coches a la vez',
    'area_more': 'y donde quieras',
    'pax_value': 'Hasta {n} personas por coche',
    'book_value': 'Por WhatsApp, te contesta una persona',
    'pay_when': 'al terminar',
    'team_lead': 'El WhatsApp lo contesta alguien que sabe dónde está tu urbanización, tu finca o tu campo de golf.',
    'reviews_h2': 'Lo que dicen quienes ya han viajado',
    'reviews_all': 'Ver todas en Google →',
    'stars_label': '5 estrellas',
    'faq_h2': 'Preguntas frecuentes',
    # (pregunta, respuesta, datos de config.py que necesita). Sin ese dato, la pregunta no se pinta.
    # GEO: la respuesta va en la primera frase, 25-90 palabras, entidades con nombre (lo vigila check.py).
    'faq': [
        ('¿Cuánto cuesta un transfer privado?', 'Depende del trayecto y de la hora, y siempre es un precio cerrado por coche, no por persona. Escríbenos por WhatsApp con origen, destino, día y hora, y te damos el precio exacto por escrito antes de confirmar. Es el que pagas al llegar a tu destino, sin suplementos ni sorpresas.', []),
        ('¿Cómo se reserva un chófer? ¿Se puede por WhatsApp?', 'Sí: en {brand} se reserva solo por WhatsApp. Envíanos origen, destino, día, hora y cuántos sois. Una persona te contesta con el precio cerrado por escrito y, cuando confirmas, te manda el nombre del conductor, el coche y la matrícula. El día antes te lo reconfirmamos.', []),
        ('¿Cómo funciona un transfer desde el aeropuerto de Málaga?', 'Muy fácil. Escríbenos por WhatsApp el día, la hora a la que aterriza tu vuelo, cuántos sois y a dónde vais: Marbella, Mijas, Fuengirola o cualquier otro sitio. Te damos un precio cerrado y, al confirmar, te decimos quién es tu conductor, el coche y la matrícula para encontraros en llegadas. Si tu vuelo cambia de hora, avísanos por WhatsApp. Pagas al llegar.', []),
        ('¿Hay que pagar el transfer por adelantado?', 'No. Con {brand} no pagas nada al reservar: pagas al conductor cuando te deja en tu destino, en efectivo, con tarjeta o por Bizum. El precio es el que te dimos por escrito al reservar. Si necesitas factura, te la hacemos.', []),
        ('¿Qué diferencia hay entre un VTC y un taxi en Málaga?', 'El precio y la reserva. Un taxi cobra por taxímetro según la tarifa oficial, más cara de noche y en festivos, y se puede coger en la parada. Un VTC como {brand} cobra un precio cerrado que acuerdas antes del viaje y solo puede trabajar con reserva previa: sabes lo que vas a pagar antes de subir.', []),
        ('¿Sois legales? ¿Tenéis licencia?', 'Sí. {brand} es una empresa con autorización VTC nº {vtc} de la Junta de Andalucía para el transporte de viajeros con conductor. Trabajamos solo con reserva previa, como exige la ley: tu confirmación por WhatsApp es el contrato. Por eso no recogemos a nadie en la calle ni en paradas sin reserva.', []),
        ('¿Qué incluye el precio? ¿Hay suplementos?', 'Todo lo del trayecto. El precio cerrado que te da {brand} por WhatsApp incluye {included}, así que no hay suplementos ni sorpresas: al llegar pagas exactamente la cifra que acordamos, en efectivo, con tarjeta o por Bizum.', ['INCLUDED']),
        ('¿Cuántas personas caben en el coche?', 'Hasta {pax} personas por coche, con su equipaje. Si sois más, mandamos varios coches a la vez; y si lleváis bolsas de golf o mucho equipaje, dínoslo al reservar por WhatsApp y te proponemos la mejor opción, siempre con el precio cerrado antes de confirmar.', ['MAX_PAX']),
        ('¿Hacéis traslados para grupos?', 'Sí. Para grupos, {brand} manda varios coches coordinados a la misma hora: si sois {group_n}, van {group_cars} coches. Lo hacemos para {group_types}. Dinos por WhatsApp cuántos sois, el día, la hora y el trayecto, y te damos un precio cerrado para todo el grupo antes de confirmar.', ['MAX_PAX']),
        ('¿Qué trayectos hacéis?', 'Cualquiera, dentro o fuera de la provincia de Málaga: aeropuerto, puerto y estación María Zambrano, cenas y salidas de noche, campos de golf, bodas, excursiones a Ronda, Granada, Sevilla o Gibraltar y servicios de chófer por horas. {brand} trabaja desde Mijas por toda la Costa del Sol, siempre con precio cerrado antes de salir.', []),
        ('¿Hacéis trayectos dentro del mismo pueblo o solo entre pueblos?', 'Los dos. {brand} hace trayectos dentro del mismo municipio, como de tu casa a un restaurante de Marbella o del centro de Málaga al aeropuerto, y entre municipios de toda la Costa del Sol, como de Mijas a Marbella o de La Cala a Fuengirola. Siempre con precio cerrado por coche antes de salir.', []),
        ('¿Puedo cancelar un transfer?', 'Sí, cuando quieras. Basta con un mensaje de WhatsApp; cuanto antes nos avises, antes podemos liberar el coche para otra persona. Como con {brand} no se paga nada por adelantado, no hay nada que devolver ni ningún trámite que hacer.', []),
    ],
    'cta_h2': '¿Nos vamos?',
    'cta_final': 'Reservar mi traslado',
    'share_btn': 'Pásaselo a quien venga a Málaga',
    'share_text': 'Si vienes a Málaga o a la Costa del Sol, mira esto: con {brand} reservas el traslado por WhatsApp, te contesta una persona, precio cerrado y pagas al llegar 👉',
    'cta_p': 'Un mensaje por WhatsApp y tienes precio cerrado en unos minutos.',
    'footer_tag': 'Transfer privado y chófer · Mijas, Málaga',
    'footer_vtc': 'Autorización VTC nº {vtc} · Servicio con reserva previa; no realizamos recogidas sin contratación previa.',
    'footer_legal': 'Legal',
    'wa_float': 'Escribir por WhatsApp',
    'ld_desc': 'Transfer privado y chófer con autorización VTC en Málaga y Costa del Sol. Reserva por WhatsApp, precio cerrado, pago al llegar.',
    'offers': ['Transfer aeropuerto de Málaga', 'Chófer para bodas y eventos', 'Transfer para grupos', 'Transfer golf Costa del Sol', 'Chófer por horas y excursiones'],
    'payment': 'Efectivo, tarjeta, Bizum',
},
'en': {
    'path': '/en/',
    'lang_label': 'Language',
    'serial_comma': True,
    'locale': 'en_GB',
    'title': 'Málaga Airport Transfers & Private Driver · {brand}',
    'desc': 'Private transfers and driver in Málaga and the Costa del Sol: airport, dinners, golf, weddings and day trips. Fixed price on WhatsApp, pay on arrival.',
    'og_title': '{brand} · One message. One person. One price.',
    'og_desc': 'Private transfers in Málaga and the Costa del Sol. Message us on WhatsApp, a real person replies with a fixed price and you pay when you arrive.',
    'nav': [('#como', 'How it works'), ('#destinos', 'Destinations'), ('#grupos', 'Groups'), ('#equipo', 'Team'), ('#faq', 'FAQ')],
    'nav_label': 'Sections',
    'cta_nav': 'Book now',
    'share_nav': 'Share',
    'wa_generic': 'Hi, I would like to book a transfer',
    'go_q': 'Where to?',
    'go_ph': 'Marbella, the airport, Granada…',
    'wa_to': ' to ',
    'wa_alt': 'WhatsApp not opening? Message us on',
    'eyebrow': 'Private transfers & driver · Málaga',
    'eyebrow_more': ' and Costa del Sol',
    'h1': 'One message. One person. One price.',
    'summary': '{brand} is a licensed (VTC) private transfer and driver service based in Mijas, Málaga. We take you wherever you want: the airport, dinner, golf or a wedding on the Costa del Sol, or further afield to Granada, Seville or Gibraltar, at a fixed price per car, booked on WhatsApp and paid when you arrive.',
    'sub': 'No app, no forms, no bots, no prepayment. You message us, a real person replies with a fixed price and tells you who will pick you up.',
    'promise': 'You pay when we drop you off.',
    'cta_hero': 'Book on WhatsApp',
    'checks': ['Airport, port, weddings, golf, day trips', '{groups}', '{hours}', 'We speak {langs}'],
    'hours': '24/7, 365 days a year',
    'langs': 'English and Spanish',
    'chat_label': 'Example of a WhatsApp booking',
    'chat_status': 'online',
    'chat': [
        ('me', 'Hi! There are 4 of us, Saturday at 9 pm from La Cala to Puerto Banús for dinner 🙂'),
        ('them', 'Hi 👋 La Cala → Puerto Banús, 4 people, fixed price with no extras. Where shall we pick you up?'),
        ('me', 'Urb. Calypso, block 3'),
        ('them', 'Booked ✅ On Saturday at 9 pm your driver picks you up at your door, grey Toyota 1234 ABC. Pay when you arrive: cash, card or Bizum.'),
        ('them', 'Ya voy 🚗'),
    ],
    'strip_label': 'Guarantees',
    'strip_reviews': '★★★★★ {n} Google reviews',
    'strip': ['Local company from Mijas', 'Fixed price in writing before you confirm', 'Cash, card or Bizum at the end'],
    'how_eyebrow': 'How it works',
    'how_h2': 'Really this simple',
    'how_lead': 'Message us the way you would message a friend who is picking you up. We take care of the rest.',
    'steps': [
        ('One message', 'From where to where, day, time and how many of you. One WhatsApp and that\'s it. No forms, no accounts.'),
        ('One person', 'A real person replies, not a bot. Once you confirm, we tell you who your driver is, the car and the plate, and we reconfirm the day before.'),
        ('One price', 'The one we gave you in writing, with no extras and no surprises. We arrive on time. You pay when you reach your destination.'),
    ],
    'dest_eyebrow': 'Destinations',
    'dest_h2': 'Private transfers wherever you want to go',
    'dest_lead': 'Fixed price per car, not per person, in writing before you confirm. Door to door: to dinner, the beach, golf, a wedding or the airport. These are the areas where we drive most; for anywhere else, just ask.',
    'dest_cta': 'Get a fixed price →',
    'route_card': 'Transfer from the airport →',
    'route_slug': 'malaga-airport-{slug}',
    'route_title': 'Málaga Airport to {name} Transfer · {brand}',
    'route_desc': 'Private transfer from Málaga Airport to {name}, door to door: fixed price on WhatsApp, driver at arrivals, pay on arrival.',
    'route_eyebrow': 'Private airport transfer',
    'route_h1': 'Málaga Airport to {name} transfer',
    'route_lead': '{brand} meets you at arrivals at Málaga Airport and drives you to the door of your accommodation in {name}. Fixed price per car, in writing before you confirm, and you pay when you arrive.',
    'route_facts': {'time': 'Approx. time', 'dist': 'Distance', 'incl': 'Included'},
    'route_time': 'About {min} min',
    'route_zones_h2': 'Where we drop you off in {name}',
    'route_faq': [
        ('How long does it take from Málaga Airport to {name}?', 'About {min} minutes by car, roughly {km} km, in normal traffic. At rush hour or in high summer it can take a little longer, but the fixed price we give you on WhatsApp does not change with traffic: you pay exactly what we agreed when you arrive in {name}.', []),
        ('Where does the driver meet me at Málaga Airport?', 'In the arrivals area. Once you confirm on WhatsApp, we send you the driver\'s name, the car and the plate so you can find each other easily. If your flight lands early or late, let us know in the same chat and we adjust the pickup before heading to {name}.', []),
        ('How much is a transfer from Málaga Airport to {name}?', 'It is a fixed price per car, not per person, which we give you in writing on WhatsApp before you confirm. It includes {included}. Up to {pax} people fit in each car with their luggage, and if there are more of you, we send several cars at once. You pay on arrival, in cash, by card or with Bizum.', ['INCLUDED', 'MAX_PAX']),
    ],
    'route_more_h2': 'Other transfers from the airport',
    'route_home': 'Home',
    'route_wa': 'Hi, I would like a transfer from Málaga Airport to {to}',
    'groups_eyebrow': 'Groups',
    'groups_h2': 'Travelling as a group?',
    'groups_lead': 'We send several cars together at the same time. One WhatsApp chat, one point of contact and one fixed price for the whole group.',
    'groups_example': '<strong>{n} people</strong> → <strong>{cars} cars</strong>, at the same time',
    'and_word': 'and',
    'group_types': [
        ('Weddings and guests', 'weddings and guests', 'From the hotel to the venue and back, with guests spread across several cars.', 'Hi, I would like a quote for wedding guest transfers'),
        ('Golf', 'golf groups', 'Players and bags to the course and back to the hotel, all together.', 'Hi, we are a golf group and would like a transfer'),
        ('Stag and hen parties', 'stag and hen parties', 'There and back at night, so nobody has to drive.', 'Hi, we would like transfers for a stag or hen party'),
        ('Companies and events', 'companies or events', 'Teams arriving at the airport, conferences and company dinners.', 'Hi, we would like transfers for a company event'),
    ],
    'chips': [
        ('Málaga Airport', 'Hi, I would like a transfer to or from Málaga Airport'),
        ('Port and María Zambrano station', 'Hi, I need a transfer from Málaga port or train station'),
        ('Weddings and events', 'Hi, I would like a quote for wedding or event transfers'),
        ('Golf', 'Hi, I would like a transfer to a golf course'),
        ('Ronda, Granada, Seville, Gibraltar', 'Hi, I would like to book a day trip'),
        ('Driver by the hour', 'Hi, I would like a driver by the hour'),
        ('Hotels, rentals and companies', 'Hi, I manage accommodation and need regular transfers'),
    ],
    'team_eyebrow': 'Who we are',
    'team_h2': 'Three people from Mijas, not an app with 500 cities',
    'facts_h': '{brand} at a glance',
    'facts': {'base': 'Based in', 'vtc': 'VTC licence', 'area': 'Area', 'hours': 'Hours', 'langs': 'Languages',
              'pax': 'Seats', 'groups': 'Groups', 'book': 'Booking', 'pay': 'Payment'},
    'groups_value': 'Several cars at the same time',
    'area_more': 'and anywhere you want',
    'pax_value': 'Up to {n} people per car',
    'book_value': 'On WhatsApp, a real person replies',
    'pay_when': 'at the end',
    'team_lead': 'Your WhatsApp is answered by someone who knows where your urbanización, villa or golf course is.',
    'reviews_h2': 'What our passengers say',
    'reviews_all': 'See all on Google →',
    'stars_label': '5 stars',
    'faq_h2': 'Frequently asked questions',
    'faq': [
        ('How much does a private transfer cost?', 'It depends on the route and the time of day, and it is always a fixed price per car, not per person. Message us on WhatsApp with your pickup, destination, day and time, and we will give you the exact price in writing before you confirm. That is what you pay on arrival, with no extras and no surprises.', []),
        ('How do I book a driver? Can I book on WhatsApp?', 'Yes: {brand} bookings are made on WhatsApp only. Send us your pickup, destination, day, time and number of passengers. A real person replies with a fixed price in writing and, once you confirm, sends you the driver\'s name, the car and the plate. We reconfirm the day before.', []),
        ('How does a Málaga Airport transfer work?', 'It is simple. Message us on WhatsApp with the day, the time your flight lands, how many of you there are and where you are going: Marbella, Mijas, Fuengirola or anywhere else. We give you a fixed price and, once you confirm, tell you who your driver is, the car and the plate so you can meet at arrivals. If your flight time changes, let us know on WhatsApp. You pay on arrival.', []),
        ('Do I have to pay for the transfer in advance?', 'No. With {brand} you pay nothing when you book: you pay the driver when you are dropped off, in cash, by card or with Bizum. The price is the one we gave you in writing when you booked. If you need an invoice, we will issue one.', []),
        ('What is the difference between a VTC and a taxi in Málaga?', 'Price and booking. A taxi charges by the meter at the official rate, which is higher at night and on public holidays, and you can take one at a rank. A VTC like {brand} charges a fixed price agreed before the ride and can only work with a prior booking, so you know what you will pay before you get in.', []),
        ('Are you legal? Do you have a licence?', 'Yes. {brand} is a company with VTC licence no. {vtc} from the Junta de Andalucía for passenger transport with a driver. As the law requires, we only work with prior bookings: your WhatsApp confirmation is the contract. That is why we never pick up passengers on the street or at ranks without a booking.', []),
        ('What does the price include? Are there any extras?', 'Everything for the ride. The fixed price {brand} gives you on WhatsApp includes {included}, so there are no extras and no surprises: on arrival you pay exactly the amount we agreed, in cash, by card or with Bizum.', ['INCLUDED']),
        ('How many people fit in the car?', 'Up to {pax} passengers per car, with their luggage. If there are more of you, we send several cars at once; and if you are bringing golf bags or a lot of luggage, tell us when you book on WhatsApp and we will suggest the best option, always with a fixed price before you confirm.', ['MAX_PAX']),
        ('Do you do group transfers?', 'Yes. For groups, {brand} sends several cars together at the same time: if there are {group_n} of you, we send {group_cars} cars. We do it for {group_types}. Tell us on WhatsApp how many you are, the day, the time and the route, and we will give you a fixed price for the whole group before you confirm.', ['MAX_PAX']),
        ('Which rides do you do?', 'Any ride inside or outside the province of Málaga: the airport, the port and María Zambrano station, dinners and nights out, golf courses, weddings, day trips to Ronda, Granada, Seville or Gibraltar, and hourly driver hire. {brand} is based in Mijas and drives all along the Costa del Sol, always with a fixed price before we set off.', []),
        ('Do you do rides within the same town, or only between towns?', 'Both. {brand} does rides within the same town, such as from your home to a restaurant in Marbella or from Málaga city centre to the airport, and between towns all along the Costa del Sol, such as Mijas to Marbella or La Cala to Fuengirola. Always with a fixed price per car before we set off.', []),
        ('Can I cancel a transfer?', 'Yes, whenever you need to. A WhatsApp message is enough; the sooner you tell us, the sooner we can free up the car for someone else. Since you pay nothing in advance with {brand}, there is nothing to refund and no paperwork.', []),
    ],
    'cta_h2': 'Ready to go?',
    'cta_final': 'Book my transfer',
    'share_btn': 'Send it to a friend coming to Málaga',
    'share_text': 'Coming to Málaga or the Costa del Sol? Check this out: with {brand} you book your ride on WhatsApp, a real person replies, fixed price and you pay on arrival 👉',
    'cta_p': 'One WhatsApp message and you have a fixed price in a few minutes.',
    'footer_tag': 'Private transfers & driver · Mijas, Málaga',
    'footer_vtc': 'VTC licence no. {vtc} · Pre-booked service only; we do not pick up passengers without a prior booking.',
    'footer_legal': 'Legal (in Spanish)',
    'wa_float': 'Message us on WhatsApp',
    'ld_desc': 'Licensed (VTC) private transfers and driver service in Málaga and the Costa del Sol. Book on WhatsApp, fixed price, pay on arrival.',
    'offers': ['Málaga Airport transfers', 'Wedding and event driver', 'Group transfers', 'Costa del Sol golf transfers', 'Hourly driver and day trips'],
    'payment': 'Cash, card, Bizum',
},
}

# Zonas donde más trabajamos: tarjetas de Destinos y, cada una, su página de traslado desde el aeropuerto.
# slug, min y km son iguales en todos los idiomas. min y km son datos REALES del trayecto (minutos y km desde
# el aeropuerto): None = hueco, se pinta en naranja en preview y `build.py prod` no publica.
# Valores (17-nov-2026): ruta en coche de OSRM sobre OpenStreetMap desde la terminal de AGP hasta el centro de
# cada destino (Benalmádena y Torremolinos: Benalmádena Costa, el más lejano); km redondeados y minutos sin
# tráfico redondeados al alza a múltiplos de 5.
# Por idioma: (nombre, nota de la tarjeta, destino del mensaje de WhatsApp, texto propio de la página del trayecto).
DEST = [
    {'slug': 'mijas-pueblo', 'min': 30, 'km': 25,
     'es': ('Mijas Pueblo', 'Pueblo, Mijas Golf, Osunillas y Valtocado.', 'Mijas Pueblo',
            'Mijas Pueblo está en la sierra, sobre Fuengirola, y el último tramo es de subida. Te dejamos en la puerta, también en las urbanizaciones y casas de campo de los alrededores.'),
     'en': ('Mijas Pueblo', 'The village, Mijas Golf, Osunillas and Valtocado.', 'Mijas Pueblo',
            'Mijas Pueblo sits in the hills above Fuengirola, and the last stretch is uphill. We drop you at the door, including the urbanizaciones and country houses around the village.')},
    {'slug': 'la-cala-mijas', 'min': 35, 'km': 34,
     'es': ('La Cala y Mijas Costa', 'La Cala, Calahonda, Riviera, Miraflores, El Chaparral.', 'La Cala de Mijas',
            'Es la costa de Mijas, entre Fuengirola y Marbella, y es donde tenemos la base: conocemos cada urbanización, así que basta con que nos digas el nombre de la tuya.'),
     'en': ('La Cala and Mijas Costa', 'La Cala, Calahonda, Riviera, Miraflores, El Chaparral.', 'La Cala de Mijas',
            'This is the Mijas coastline, between Fuengirola and Marbella, and it is where we are based: we know every urbanización, so just tell us the name of yours.')},
    {'slug': 'fuengirola', 'min': 30, 'km': 27,
     'es': ('Fuengirola', 'Los Boliches, Torreblanca, Carvajal y centro.', 'Fuengirola',
            'Fuengirola está en la costa, entre Benalmádena y Mijas Costa. Te llevamos a cualquier hotel o apartamento del paseo marítimo, de Los Boliches o de Torreblanca, y también a las urbanizaciones de las afueras.'),
     'en': ('Fuengirola', 'Los Boliches, Torreblanca, Carvajal and the centre.', 'Fuengirola',
            'Fuengirola is on the coast between Benalmádena and Mijas Costa. We take you to any hotel or apartment on the seafront, in Los Boliches or Torreblanca, and to the urbanizaciones on the outskirts.')},
    {'slug': 'benalmadena-torremolinos', 'min': 25, 'km': 13,
     'es': ('Benalmádena y Torremolinos', 'Costa, pueblo y Arroyo de la Miel.', 'Benalmádena',
            'Son los destinos más cercanos al aeropuerto en dirección oeste por la Costa del Sol. Te dejamos tanto en la costa como en Benalmádena Pueblo o Arroyo de la Miel.'),
     'en': ('Benalmádena and Torremolinos', 'Coast, village and Arroyo de la Miel.', 'Benalmádena',
            'These are the closest destinations to the airport heading west along the Costa del Sol. We drop you on the coast as well as in Benalmádena Pueblo or Arroyo de la Miel.')},
    {'slug': 'marbella', 'min': 45, 'km': 53,
     'es': ('Marbella', 'Centro, Elviria, Puerto Banús, San Pedro.', 'Marbella',
            'Marbella está más al oeste, por la costa. Te llevamos al centro, a Puerto Banús, a San Pedro de Alcántara o a cualquier urbanización de la Milla de Oro o de Elviria.'),
     'en': ('Marbella', 'Centre, Elviria, Puerto Banús, San Pedro.', 'Marbella',
            'Marbella is further west along the coast. We take you to the centre, Puerto Banús, San Pedro de Alcántara or any urbanización on the Golden Mile or in Elviria.')},
    {'slug': 'estepona', 'min': 65, 'km': 84,
     'es': ('Estepona', 'Centro, puerto deportivo y urbanizaciones de la costa.', 'Estepona',
            'Estepona es el más occidental de estos destinos, pasada Marbella. Te dejamos en el centro, junto al puerto deportivo o en las urbanizaciones de la costa entre Estepona y San Pedro.'),
     'en': ('Estepona', 'Town centre, marina and coastal urbanizaciones.', 'Estepona',
            'Estepona is the furthest west of these destinations, past Marbella. We drop you in the town centre, by the marina or at the coastal urbanizaciones between Estepona and San Pedro.')},
    {'slug': 'malaga-centro', 'min': 25, 'km': 14,
     'es': ('Málaga centro', 'Centro histórico, puerto y estación María Zambrano.', 'Málaga centro',
            'Es el trayecto más corto desde el aeropuerto. Te dejamos en tu hotel o apartamento del centro histórico, en el puerto para un crucero o en la estación María Zambrano.'),
     'en': ('Málaga city centre', 'Old town, port and María Zambrano station.', 'Málaga city centre',
            'This is the shortest ride from the airport. We drop you at your hotel or apartment in the old town, at the port for a cruise or at María Zambrano station.')},
    {'slug': 'nerja', 'min': 60, 'km': 71,
     'es': ('Nerja', 'Centro, Balcón de Europa, Burriana y Maro.', 'Nerja',
            'Nerja está al este de Málaga, en dirección contraria a Marbella, en la Axarquía. Te dejamos en el centro, junto al Balcón de Europa, en la playa de Burriana o en Maro.'),
     'en': ('Nerja', 'Centre, Balcón de Europa, Burriana and Maro.', 'Nerja',
            'Nerja lies east of Málaga, in the opposite direction to Marbella, in the Axarquía. We drop you in the centre, by the Balcón de Europa, at Burriana beach or in Maro.')},
]

# Zonas servidas (JSON-LD areaServed y ficha): nombres propios, iguales en todos los idiomas.
AREA = ['Mijas', 'Fuengirola', 'Benalmádena', 'Torremolinos', 'Marbella', 'Estepona', 'Málaga', 'Nerja']


# Qué incluye el precio (config.INCLUDED los referencia por clave), por idioma.
INCLUDED_LABELS = {
    'toll': {'es': 'el peaje de autopista', 'en': 'motorway tolls'},
    'night': {'es': 'el servicio de noche', 'en': 'night service'},
    'luggage': {'es': 'el equipaje', 'en': 'luggage'},
}

# --- alemán, neerlandés, francés (content_i18n.py) ---------------------------------------------
# Atendemos en español e inglés: lo que viaja por WhatsApp (mensajes, destinos, chips, grupos) y el chat de
# ejemplo se toman de la versión inglesa. Así el equipo lee siempre inglés y no hay textos repetidos.
from content_i18n import TEXT as _I18N
_EN = T['en']
for _lang, _t in _I18N.items():
    _t = dict(_t)
    for _k in ('wa_generic', 'wa_to', 'route_wa', 'chat'):
        _t[_k] = _EN[_k]
    _t['chips'] = [(label, msg) for label, (_, msg) in zip(_t['chips'], _EN['chips'], strict=True)]
    _t['group_types'] = [g + (en[3],) for g, en in zip(_t['group_types'], _EN['group_types'], strict=True)]
    for _d, (_name, _note, _route) in zip(DEST, _t.pop('dest'), strict=True):
        _d[_lang] = (_name, _note, _d['en'][2], _route)
    for _key, _label in _t.pop('included').items():
        INCLUDED_LABELS[_key][_lang] = _label
    T[_lang] = _t

# Orden de los idiomas (selector, hreflang, sitemap). El primero es el de la raíz.
LANGS = list(T)
LANG_NAMES = {'es': 'Español', 'en': 'English', 'de': 'Deutsch', 'nl': 'Nederlands', 'fr': 'Français', 'fi': 'Suomi'}


def _brand(x):
    """La marca vive en config.BRAND: aquí se pone en todos los textos, una vez."""
    if isinstance(x, str):
        return x.replace('{brand}', BRAND)
    if isinstance(x, dict):
        return {k: _brand(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(_brand(v) for v in x)
    return x

T, DEST = _brand(T), _brand(DEST)
