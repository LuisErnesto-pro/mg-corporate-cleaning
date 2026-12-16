#!/usr/bin/env python3
"""Builds every page of the MG Corporate Cleaning site in English and Spanish.

Edit the text in this file (or in partials/), then run:  python3 build.py
It rewrites index.html, review.html, industries/, areas/, es/ and sitemap.xml.
"""
from pathlib import Path
import re
from html import escape

ROOT = Path(__file__).parent
SITE_URL = "https://luisernesto-pro.github.io/mg-corporate-cleaning/"  # change when the custom domain is live
PHONE_MAIN = ("(623) 498-7514", "+16234987514")
PHONE_OWNER = ("(623) 628-9490", "+16236289490")
EMAIL = "info@mgcorporatecleaning.com"

ICONS = (ROOT / "partials/icons.svg").read_text()
SKYLINE = (ROOT / "partials/skyline.svg").read_text()
OFFICE_ART = (ROOT / "partials/office-art.svg").read_text()
SCENES = {n: (ROOT / f"partials/scene-{n}.svg").read_text() for n in ("offices", "government", "medical", "warehouses")}


def scene(name, sfx):
    """A scene SVG with its internal ids made unique, so it can appear more than once on a page."""
    svg = SCENES[name]
    for i in re.findall(r'id="([a-z]+)"', svg):
        svg = svg.replace(f'id="{i}"', f'id="{i}-{sfx}"').replace(f"url(#{i})", f"url(#{i}-{sfx})")
    return svg


def hero_scenes(active=None):
    """All building scenes stacked behind the hero; the form's facility choice picks which one shows."""
    return '<div class="hero-scenes" aria-hidden="true">' + "".join(
        f'<div class="hero-scene{" is-on" if n == active else ""}" data-scene="{n}">{scene(i["slug"], "h")}</div>'
        for n, i in enumerate(INDUSTRIES)) + "</div>"


def ic(name):
    return f'<svg class="ic"><use href="#i-{name}"/></svg>'


# --------------------------------------------------------------------------
# Shared text
# --------------------------------------------------------------------------
T = {
    "en": {
        "brand_sub": "Services",
        "nav": [("#industries", "Who We Serve"), ("#services", "Services"), ("#areas", "Areas"), ("#reviews", "Reviews"), ("#faq", "FAQ")],
        "quote_btn": "Get a Free Quote",
        "lang_label": "Español", "lang_short": "ES", "lang_aria": "Ver el sitio en español",
        "topbar_tag": "Licensed Arizona LLC · Fully insured · Day & night crews",
        "call": "Call",
        "menu": "Toggle menu",
        "form_title": "Request your free walkthrough",
        "form_sub": "Tell us a little about your building. We reply within one business day.",
        "f_name": "Name", "f_company": "Company", "f_phone": "Phone", "f_email": "Email", "opt": "(optional)",
        "f_facility": "Type of facility", "f_choose": "Choose one",
        "facilities": ["Office", "Government or state-funded office", "Medical clinic", "Warehouse", "Other"],
        "f_city": "City", "f_msg": "Anything we should know?", "f_msg_ph": "Approximate size, how often, preferred hours...",
        "f_submit": "Request My Free Quote",
        "trust": [("shield", "Fully insured", "General liability & workers' comp"),
                  ("badge", "Licensed LLC", "Registered in Arizona"),
                  ("users", "Same crew every visit", "People who know your building"),
                  ("clock", "Day & night crews", "Cleaning on your hours")],
        "cta_h": "Let us handle the cleaning. You run the business.",
        "cta_p": "Book a free walkthrough and get a written quote within 48 hours.",
        "foot_about": "Commercial cleaning for offices, clinics, government offices and warehouses. Licensed Arizona LLC, fully insured.",
        "foot_contact": "Contact", "foot_ind": "Who we serve", "foot_areas": "Areas we serve",
        "luis_role": "Quotes & scheduling", "juliete_role": "Owner",
        "foot_review": "Leave a review",
        "rights": "All rights reserved.", "top": "Back to top ↑",
        "callbar_call": "📞 Call Now", "callbar_quote": "Free Quote",
        "more_ind": "Other buildings we clean", "more_areas": "Cities we serve",
        "included": "What's included", "why_title": "Why businesses choose MG",
        "sub_why": ["The same trained crew in your building, so nothing gets missed",
                    "Day or night schedules built around your business hours",
                    "A checklist for your space, walked through with you",
                    "Licensed Arizona LLC with general liability and workers' comp",
                    "Free walkthrough and a written quote within 48 hours"],
        "home": "Home",
    },
    "es": {
        "brand_sub": "Services",
        "nav": [("#industries", "A Quién Servimos"), ("#services", "Servicios"), ("#areas", "Áreas"), ("#reviews", "Reseñas"), ("#faq", "Preguntas")],
        "quote_btn": "Cotización Gratis",
        "lang_label": "English", "lang_short": "EN", "lang_aria": "View the site in English",
        "topbar_tag": "LLC con licencia en Arizona · Totalmente asegurados · Equipos de día y noche",
        "call": "Llame al",
        "menu": "Abrir menú",
        "form_title": "Solicite su visita gratuita",
        "form_sub": "Cuéntenos un poco sobre su edificio. Respondemos en un día hábil.",
        "f_name": "Nombre", "f_company": "Empresa", "f_phone": "Teléfono", "f_email": "Correo electrónico", "opt": "(opcional)",
        "f_facility": "Tipo de instalación", "f_choose": "Elija una opción",
        "facilities": ["Oficina", "Oficina de gobierno o del estado", "Clínica médica", "Almacén", "Otro"],
        "f_city": "Ciudad", "f_msg": "¿Algo que debamos saber?", "f_msg_ph": "Tamaño aproximado, frecuencia, horario preferido...",
        "f_submit": "Solicitar Mi Cotización Gratis",
        "trust": [("shield", "Totalmente asegurados", "Responsabilidad civil y compensación laboral"),
                  ("badge", "LLC con licencia", "Registrada en Arizona"),
                  ("users", "El mismo equipo siempre", "Personas que conocen su edificio"),
                  ("clock", "Equipos de día y noche", "Limpiamos en su horario")],
        "cta_h": "Nosotros nos encargamos de la limpieza. Usted, de su negocio.",
        "cta_p": "Agende una visita gratuita y reciba una cotización por escrito en 48 horas.",
        "foot_about": "Limpieza comercial para oficinas, clínicas, oficinas de gobierno y almacenes. LLC con licencia en Arizona, totalmente asegurada.",
        "foot_contact": "Contacto", "foot_ind": "A quién servimos", "foot_areas": "Áreas de servicio",
        "luis_role": "Cotizaciones y horarios", "juliete_role": "Dueña",
        "foot_review": "Deje una reseña",
        "rights": "Todos los derechos reservados.", "top": "Volver arriba ↑",
        "callbar_call": "📞 Llamar", "callbar_quote": "Cotización",
        "more_ind": "Otros edificios que limpiamos", "more_areas": "Ciudades que servimos",
        "included": "Qué incluye", "why_title": "Por qué las empresas eligen MG",
        "sub_why": ["El mismo equipo capacitado en su edificio, para que nada se pase por alto",
                    "Horarios de día o de noche según el horario de su negocio",
                    "Una lista de tareas para su espacio, revisada con usted",
                    "LLC con licencia en Arizona, con seguro de responsabilidad civil y compensación laboral",
                    "Visita gratuita y cotización por escrito en 48 horas"],
        "home": "Inicio",
    },
}

# --------------------------------------------------------------------------
# Industries
# --------------------------------------------------------------------------
INDUSTRIES = [
    {"slug": "offices", "icon": "office",
     "en": {"name": "Offices", "tile": "Workstations, conference rooms, lobbies and break rooms kept clean and presentable.",
            "h1": "Office cleaning in Phoenix & surrounding areas",
            "intro": "Your office is the first thing clients and new hires see. We keep desks, meeting rooms, lobbies, kitchens and restrooms clean on a schedule that never interrupts your team.",
            "items": ["Desks, counters and surfaces dusted and wiped", "Conference rooms and lobbies reset", "Kitchens and break rooms cleaned", "Restrooms sanitized and restocked", "Carpets vacuumed and hard floors mopped", "Trash and recycling removed every visit"]},
     "es": {"name": "Oficinas", "tile": "Escritorios, salas de juntas, recepciones y comedores limpios y presentables.",
            "h1": "Limpieza de oficinas en Phoenix y sus alrededores",
            "intro": "Su oficina es lo primero que ven sus clientes y nuevos empleados. Mantenemos escritorios, salas de juntas, recepciones, cocinas y baños limpios, con un horario que nunca interrumpe a su equipo.",
            "items": ["Escritorios, mostradores y superficies sin polvo", "Salas de juntas y recepciones ordenadas", "Cocinas y comedores limpios", "Baños desinfectados y con suministros", "Alfombras aspiradas y pisos trapeados", "Basura y reciclaje retirados en cada visita"]}},
    {"slug": "government", "icon": "gov",
     "en": {"name": "Government & state-funded offices", "tile": "Reliable, documented service for public offices and the people who visit them.",
            "h1": "Cleaning for government & state-funded offices",
            "intro": "Public offices serve a steady flow of visitors and need a contractor who shows up every time. MG already cleans state-funded offices, with consistent crews, clear checklists and the paperwork purchasing teams ask for.",
            "items": ["Lobbies, waiting areas and service counters", "Offices, cubicles and conference rooms", "Restrooms sanitized and restocked", "High-touch points disinfected daily", "Floor care for high-traffic areas", "Certificate of insurance provided on request"]},
     "es": {"name": "Oficinas de gobierno y del estado", "tile": "Servicio confiable y documentado para oficinas públicas y sus visitantes.",
            "h1": "Limpieza para oficinas de gobierno y del estado",
            "intro": "Las oficinas públicas reciben visitantes todo el día y necesitan un contratista que cumpla siempre. MG ya limpia oficinas financiadas por el estado, con equipos constantes, listas de tareas claras y los documentos que piden los departamentos de compras.",
            "items": ["Recepciones, salas de espera y mostradores", "Oficinas, cubículos y salas de juntas", "Baños desinfectados y con suministros", "Puntos de contacto desinfectados a diario", "Cuidado de pisos en áreas de mucho tráfico", "Certificado de seguro disponible a solicitud"]}},
    {"slug": "medical", "icon": "clinic",
     "en": {"name": "Medical clinics", "tile": "Careful disinfection of waiting rooms, exam rooms and high-touch surfaces.",
            "h1": "Medical clinic cleaning in Phoenix & surrounding areas",
            "intro": "Patients notice a clean clinic, and your staff depend on it. We disinfect waiting rooms, exam rooms and high-touch surfaces with care, after hours or between shifts.",
            "items": ["Waiting rooms and front desks", "Exam rooms cleaned and surfaces disinfected", "High-touch points: handles, rails, counters, switches", "Restrooms sanitized and restocked", "Floors cleaned and mopped", "Trash removed and liners replaced"]},
     "es": {"name": "Clínicas médicas", "tile": "Desinfección cuidadosa de salas de espera, consultorios y superficies de contacto.",
            "h1": "Limpieza de clínicas médicas en Phoenix y sus alrededores",
            "intro": "Los pacientes notan una clínica limpia y su personal depende de ella. Desinfectamos salas de espera, consultorios y superficies de contacto con cuidado, fuera de horario o entre turnos.",
            "items": ["Salas de espera y recepción", "Consultorios limpios y superficies desinfectadas", "Puntos de contacto: manijas, barandales, mostradores, apagadores", "Baños desinfectados y con suministros", "Pisos limpios y trapeados", "Basura retirada y bolsas reemplazadas"]}},
    {"slug": "warehouses", "icon": "warehouse",
     "en": {"name": "Warehouses", "tile": "Offices, restrooms, break areas and floors in busy industrial spaces.",
            "h1": "Warehouse cleaning in Phoenix & surrounding areas",
            "intro": "Busy warehouses need clean offices, restrooms and break areas for the people who keep things moving. We work around your shifts so your operation never slows down.",
            "items": ["Warehouse offices and shipping desks", "Restrooms and locker rooms", "Break rooms and lunch areas", "Sweeping and floor care in work areas", "Trash and recycling removal", "Schedules that fit around your shifts"]},
     "es": {"name": "Almacenes", "tile": "Oficinas, baños, áreas de descanso y pisos en espacios industriales.",
            "h1": "Limpieza de almacenes en Phoenix y sus alrededores",
            "intro": "Los almacenes con mucho movimiento necesitan oficinas, baños y áreas de descanso limpias para su gente. Trabajamos según sus turnos para que su operación nunca se detenga.",
            "items": ["Oficinas del almacén y escritorios de envíos", "Baños y vestidores", "Comedores y áreas de descanso", "Barrido y cuidado de pisos en áreas de trabajo", "Retiro de basura y reciclaje", "Horarios que se ajustan a sus turnos"]}},
]

# --------------------------------------------------------------------------
# Cities
# --------------------------------------------------------------------------
CITIES = [
    {"slug": "phoenix", "name": "Phoenix",
     "en": "From downtown and midtown to north Phoenix and Deer Valley, we clean offices, clinics and government buildings across the city on day or night schedules.",
     "es": "Desde el centro y midtown hasta el norte de Phoenix y Deer Valley, limpiamos oficinas, clínicas y edificios de gobierno en toda la ciudad, con horarios de día o de noche."},
    {"slug": "glendale", "name": "Glendale",
     "en": "From offices along the Loop 101 corridor to clinics and public buildings across the city, we clean Glendale workplaces on day or night schedules.",
     "es": "Desde oficinas en el corredor de la Loop 101 hasta clínicas y edificios públicos en toda la ciudad, limpiamos lugares de trabajo en Glendale con horarios de día o de noche."},
    {"slug": "peoria", "name": "Peoria",
     "en": "Peoria keeps growing north toward Lake Pleasant, and so do its offices and medical practices. We help them stay clean and ready for clients.",
     "es": "Peoria sigue creciendo hacia el norte, rumbo a Lake Pleasant, y con ella sus oficinas y consultorios. Les ayudamos a estar limpios y listos para sus clientes."},
    {"slug": "surprise", "name": "Surprise",
     "en": "Surprise is one of the fastest-growing cities in the West Valley. We give its offices, clinics and public buildings dependable recurring cleaning.",
     "es": "Surprise es una de las ciudades que más crece en el West Valley. Ofrecemos limpieza recurrente y confiable a sus oficinas, clínicas y edificios públicos."},
    {"slug": "goodyear", "name": "Goodyear",
     "en": "Along the I-10 corridor, Goodyear mixes new offices, medical buildings and large warehouses. We clean all three, on the hours that suit each one.",
     "es": "En el corredor de la I-10, Goodyear combina oficinas nuevas, edificios médicos y grandes almacenes. Limpiamos los tres, en el horario que le conviene a cada uno."},
    {"slug": "avondale", "name": "Avondale",
     "en": "Avondale businesses get a local crew that knows the area and can be there when they need us, from small offices to busy clinics.",
     "es": "Los negocios de Avondale cuentan con un equipo local que conoce la zona y puede llegar cuando lo necesitan, desde oficinas pequeñas hasta clínicas con mucho movimiento."},
    {"slug": "tolleson", "name": "Tolleson",
     "en": "Tolleson is a major distribution hub on I-10. We keep warehouse offices, restrooms and break areas clean around the clock and around your shifts.",
     "es": "Tolleson es un centro de distribución importante sobre la I-10. Mantenemos limpias las oficinas, los baños y las áreas de descanso de los almacenes, a cualquier hora y según sus turnos."},
    {"slug": "litchfield-park", "name": "Litchfield Park",
     "en": "Litchfield Park and the communities around it count on small offices and medical practices. We give them the same care as our largest buildings.",
     "es": "Litchfield Park y las comunidades cercanas cuentan con oficinas pequeñas y consultorios médicos. Les damos el mismo cuidado que a nuestros edificios más grandes."},
    {"slug": "buckeye", "name": "Buckeye",
     "en": "Buckeye is growing fast, with new offices, schools and industrial sites. We help new and established businesses start clean and stay clean.",
     "es": "Buckeye está creciendo rápido, con nuevas oficinas, escuelas y sitios industriales. Ayudamos a negocios nuevos y establecidos a empezar limpios y mantenerse así."},
]


def city_name(c, lang):
    return c.get("es_name", c["name"]) if lang == "es" else c["name"]


# --------------------------------------------------------------------------
# Page frame
# --------------------------------------------------------------------------
def head(lang, title, desc, path, root):
    other = "es/" + path if lang == "en" else path
    canon = SITE_URL + (path if lang == "en" else "es/" + path)
    canon = canon.replace("index.html", "")
    alt_en = (SITE_URL + path).replace("index.html", "")
    alt_es = (SITE_URL + "es/" + path).replace("index.html", "")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(desc)}">
  <link rel="canonical" href="{canon}">
  <link rel="alternate" hreflang="en" href="{alt_en}">
  <link rel="alternate" hreflang="es" href="{alt_es}">
  <link rel="alternate" hreflang="x-default" href="{alt_en}">
  <link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700;900&display=swap" rel="stylesheet">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <meta name="theme-color" content="#16244b">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(desc)}">
  <meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_US'}">
  <link rel="stylesheet" href="{root}styles.css">
</head>
<body>
"""


def lang_href(lang, path, root):
    """Link to the same page in the other language."""
    return root + ("es/" + path if lang == "en" else path)


def header(lang, path, root, home):
    t = T[lang]
    home_href = "" if home else root + ("" if lang == "en" else "es/") + "index.html"
    nav = "".join(f'<a href="{home_href}{h}">{n}</a>' for h, n in t["nav"])
    quote_href = "#quote"
    lh = lang_href(lang, path, root)
    return f"""{ICONS}
<div class="topbar">
  <div class="container topbar-inner">
    <span class="topbar-tag">{t['topbar_tag']}</span>
    <span class="topbar-phones">
      <a href="tel:{PHONE_MAIN[1]}">{ic('phone')}{t['call']} <strong>{PHONE_MAIN[0]}</strong></a>
      <a href="mailto:{EMAIL}" class="hide-sm">{ic('mail')}<strong>{EMAIL}</strong></a>
    </span>
  </div>
</div>

<header class="site-header">
  <div class="container nav">
    <a href="{root}{'' if lang == 'en' else 'es/'}index.html" class="logo" aria-label="M.G Corporate Cleaning Services">
      <span class="logo-mark">MG</span>
      <span class="logo-text">M.G Corporate Cleaning<small>{t['brand_sub']}</small></span>
    </a>
    <div class="nav-right">
      <a href="{lh}" class="lang-switch lang-mobile" hreflang="{'es' if lang == 'en' else 'en'}" aria-label="{t['lang_aria']}">{t['lang_short']}</a>
      <button class="menu-toggle" aria-label="{t['menu']}" aria-expanded="false">☰</button>
    </div>
    <nav class="nav-links" id="nav">
      {nav}
      <a href="{lh}" class="lang-switch lang-desktop" hreflang="{'es' if lang == 'en' else 'en'}" aria-label="{t['lang_aria']}">{t['lang_label']}</a>
      <a href="{quote_href}" class="btn btn-small">{t['quote_btn']}</a>
    </nav>
  </div>
</header>
"""


def quote_card(lang, city=None, facility=None):
    t = T[lang]
    opts = "".join(
        f'<option{" selected" if facility == i else ""}>{escape(o)}</option>' for i, o in enumerate(t["facilities"]))
    city_val = f' value="{escape(city)}"' if city else ""
    return f"""<div class="quote-card" id="quote">
        <h2>{t['form_title']}</h2>
        <p class="quote-card-sub">{t['form_sub']}</p>
        <form id="quote-form" class="form" novalidate>
          <div class="row">
            <label>{t['f_name']}<input name="name" required autocomplete="name"></label>
            <label><span>{t['f_company']} <span class="opt">{t['opt']}</span></span><input name="company" autocomplete="organization"></label>
          </div>
          <div class="row">
            <label>{t['f_phone']}<input type="tel" name="phone" required autocomplete="tel"></label>
            <label><span>{t['f_email']} <span class="opt">{t['opt']}</span></span><input type="email" name="email" autocomplete="email"></label>
          </div>
          <div class="row">
            <label><span>{t['f_facility']} <span class="opt">{t['opt']}</span></span>
              <select name="facility"><option value="">{t['f_choose']}</option>{opts}</select>
            </label>
            <label><span>{t['f_city']} <span class="opt">{t['opt']}</span></span><input name="city" autocomplete="address-level2"{city_val}></label>
          </div>
          <label><span>{t['f_msg']} <span class="opt">{t['opt']}</span></span><textarea name="message" rows="3" placeholder="{t['f_msg_ph']}"></textarea></label>
          <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
          <button class="btn btn-lg btn-block" type="submit">{t['f_submit']}</button>
          <p class="form-note" id="form-note" role="status"></p>
        </form>
      </div>"""


def trust(lang):
    items = "".join(
        f'<div class="trust-item">{ic(i)}<span><strong>{a}</strong>{b}</span></div>' for i, a, b in T[lang]["trust"])
    label = "Why businesses trust MG" if lang == "en" else "Por qué confían en MG"
    return f"""  <section class="trust" aria-label="{label}">
    <div class="container trust-grid">{items}</div>
  </section>
"""


def cta(lang):
    t = T[lang]
    return f"""  <section class="cta-band">
    <div class="container cta-inner">
      <div>
        <h2>{t['cta_h']}</h2>
        <p>{t['cta_p']}</p>
      </div>
      <div class="cta-actions">
        <a href="#quote" class="btn btn-lg btn-white">{t['quote_btn']}</a>
        <a href="tel:{PHONE_MAIN[1]}" class="btn btn-lg btn-outline-white">{t['call']} {PHONE_MAIN[0]}</a>
      </div>
    </div>
  </section>
"""


def ind_href(lang, slug, root):
    return f"{root}{'' if lang == 'en' else 'es/'}industries/{slug}.html"


def area_href(lang, slug, root):
    return f"{root}{'' if lang == 'en' else 'es/'}areas/{slug}.html"


def footer(lang, root):
    t = T[lang]
    inds = "".join(f'<li><a href="{ind_href(lang, i["slug"], root)}">{i[lang]["name"]}</a></li>' for i in INDUSTRIES)
    areas = "".join(f'<li><a href="{area_href(lang, c["slug"], root)}">{city_name(c, lang)}</a></li>' for c in CITIES)
    pre = root + ("" if lang == "en" else "es/")
    return f"""<footer class="site-footer">
  <div class="container foot-grid">
    <div>
      <a href="{pre}index.html" class="logo logo-light">
        <span class="logo-mark">MG</span>
        <span class="logo-text">M.G Corporate Cleaning<small>{t['brand_sub']}</small></span>
      </a>
      <p class="foot-about">{t['foot_about']}</p>
      <h4 class="mt">{t['foot_contact']}</h4>
      <ul class="foot-list">
        <li>{ic('phone')}<span>Luis Armenta, {t['luis_role']}<br><a href="tel:{PHONE_MAIN[1]}">{PHONE_MAIN[0]}</a></span></li>
        <li>{ic('phone')}<span>Juliete Gopar, {t['juliete_role']}<br><a href="tel:{PHONE_OWNER[1]}">{PHONE_OWNER[0]}</a></span></li>
        <li>{ic('mail')}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      </ul>
    </div>
    <div>
      <h4>{t['foot_ind']}</h4>
      <ul class="foot-links">{inds}</ul>
      <h4 class="mt">{t['foot_review']}</h4>
      <ul class="foot-links"><li><a href="{pre}review.html">{t['foot_review']} ★</a></li></ul>
    </div>
    <div>
      <h4>{t['foot_areas']}</h4>
      <ul class="foot-links foot-cols">{areas}</ul>
    </div>
  </div>
  <div class="container foot">
    <span>© <span id="year"></span> M.G Corporate Cleaning Services. {t['rights']}</span>
    <a href="#top">{t['top']}</a>
  </div>
</footer>

<div class="call-bar"><a href="tel:{PHONE_MAIN[1]}" class="call-btn">{t['callbar_call']}</a><a href="#quote" class="quote-btn">{t['callbar_quote']}</a></div>
"""


def scripts(root, reviews=False):
    r = f'<script src="{root}reviews.js"></script>\n' if reviews else ""
    return f"{r}<script src=\"{root}script.js\"></script>\n</body>\n</html>\n"


# --------------------------------------------------------------------------
# Home page
# --------------------------------------------------------------------------
HOME = {
    "en": {
        "title": "M.G Corporate Cleaning Services | Commercial Cleaning in Phoenix & Surrounding Areas",
        "desc": "Commercial cleaning for offices, government offices, medical clinics and warehouses across Phoenix and surrounding areas. Insured, day and night crews, free walkthrough.",
        "eyebrow": "Offices · Clinics · Government · Warehouses",
        "h1": "Commercial cleaning across Phoenix <em>&amp; surrounding areas.</em>",
        "lead": "From government offices to medical clinics and warehouses, our crews keep your building clean, safe and ready for business, on a schedule that never gets in your way.",
        "checks": ["Free on-site walkthrough", "Written quote within 48 hours", "Day or night crews, 3 to 5 visits a week or more", "The same crew in your building every visit"],
        "call_small": "Prefer to talk? Call us",
        "team_eyebrow": "A local team",
        "team_h": "Locally owned cleaning you can count on, week after week",
        "team_p": "M.G Corporate Cleaning Services is a locally owned Arizona company. We look after a short list of buildings on purpose, so every client gets steady crews, real attention to detail and owners who pick up the phone.",
        "team_ticks": ["Same trained crew in your building, so nothing gets missed", "Schedules built around your business hours, day or night", "Checklists tailored to your space and walked through with you", "Quick answers when you need something extra"],
        "team_btn": "Book a Free Walkthrough",
        "ind_eyebrow": "Who We Serve",
        "ind_h": "Cleaning programs for the buildings that keep the Valley running",
        "ind_p": "Each type of building has its own standards. Pick yours to see how we clean it.",
        "learn": "See what's included",
        "svc_eyebrow": "What We Do",
        "svc_h": "Everything your building needs, on one schedule",
        "services": [("spray", "Janitorial & office cleaning", "Dusting, surfaces, desks, glass, common areas, trash and recycling on every visit."),
                     ("restroom", "Restrooms & restocking", "Restrooms sanitized and supplies restocked so they are always ready."),
                     ("floor", "Floor care", "Vacuuming, sweeping and mopping for carpet, tile and hard floors."),
                     ("shield", "Disinfection of high-touch points", "Door handles, switches, counters and shared equipment disinfected."),
                     ("move", "Move-in & move-out cleaning", "Offices and suites cleaned top to bottom before you move in or after you move out."),
                     ("calendar", "Custom schedules", "Daily, 3 to 5 times a week, or the plan that fits your building.")],
        "ask_h": "Also ask us about",
        "ask": [("floor", "Construction cleaning"), ("spray", "Remodel cleanup"), ("move", "Move-in & move-out cleaning")],
        "ask_btn": "Ask for a quote",
        "why_eyebrow": "Why Choose MG",
        "why_h": "Professional standards. Personal service.",
        "why": [("Insured for your protection", "General liability and workers' comp coverage on every job."),
                ("Clear, simple pricing", "One written quote after your walkthrough. No surprises later."),
                ("Crews on your hours", "Day or night service with no disruption to your team."),
                ("Direct line to the owners", "Talk to the people who run MG, not a call center.")],
        "steps": [("Free walkthrough", "We visit your building and learn what you need."),
                  ("Quote in 48 hours", "A clear written price and cleaning plan."),
                  ("Your crew starts", "Service begins on the schedule you choose.")],
        "buy_eyebrow": "For Purchasing Teams",
        "buy_h": "Ready for government and corporate contracts",
        "buy_p": "Buying for a public agency or a large company? Here is what your vendor file usually needs. Just ask and we will send the paperwork.",
        "buy_items": [("doc", "NAICS 561720", "Janitorial Services"),
                      ("badge", "Licensed Arizona LLC", "Registered with the Arizona Corporation Commission"),
                      ("shield", "General liability & workers' comp", "Certificate of insurance on request"),
                      ("users", "Woman-owned business", "Owner-operated, locally run")],
        "buy_coi": "Request a certificate of insurance",
        "buy_cap": "Request our capability statement",
        "coi_subject": "Certificate of insurance request",
        "cap_subject": "Capability statement request",
        "areas_eyebrow": "Areas We Serve",
        "areas_h": "Local crews across Phoenix and surrounding areas",
        "areas_p": "Not sure if you are in range? Just ask.",
        "rev_eyebrow": "Reviews", "rev_h": "What our clients say", "rev_p": "We'd love to hear about your experience.",
        "rev_btn": "★ Leave a Review",
        "faq_eyebrow": "FAQ", "faq_h": "Common questions",
        "faq": [("Do you clean after business hours?", "Yes. We offer both day and night crews, so you can choose what works for your team."),
                ("Are you licensed and insured?", "Yes. M.G Corporate Cleaning Services is a licensed Arizona LLC with general liability and workers' compensation insurance. We are happy to provide a certificate of insurance."),
                ("What types of buildings do you clean?", "Offices of every size, government and state-funded offices, medical clinics and warehouses."),
                ("Do you clean after construction or remodels?", "Yes. Ask us about construction cleaning and remodel cleanup. We remove dust and debris so the space is ready to use, then can keep it clean with regular service."),
                ("Do you do move-in and move-out cleaning?", "Yes. We clean offices and suites from top to bottom before you move in or after you move out, so the space is ready for the next tenant or your first day."),
                ("How fast will I get a quote?", "After your free walkthrough, you will receive a written quote within 48 hours."),
                ("Do you speak Spanish?", "Yes. Our team is bilingual, so you can talk to us in English or Spanish."),
                ("Where do you work?", "We serve Phoenix and surrounding areas, including Glendale, Peoria, Surprise, Goodyear, Avondale, Tolleson, Litchfield Park and Buckeye.")],
    },
    "es": {
        "title": "M.G Corporate Cleaning Services | Limpieza Comercial en Phoenix y sus Alrededores",
        "desc": "Limpieza comercial para oficinas, oficinas de gobierno, clínicas médicas y almacenes en Phoenix y sus alrededores. Asegurados, equipos de día y noche, visita gratuita.",
        "eyebrow": "Oficinas · Clínicas · Gobierno · Almacenes",
        "h1": "Limpieza comercial en Phoenix <em>y sus alrededores.</em>",
        "lead": "Desde oficinas de gobierno hasta clínicas médicas y almacenes, nuestros equipos mantienen su edificio limpio, seguro y listo para trabajar, con un horario que nunca le estorba.",
        "checks": ["Visita gratuita a sus instalaciones", "Cotización por escrito en 48 horas", "Equipos de día o de noche, de 3 a 5 visitas por semana o más", "El mismo equipo en su edificio en cada visita"],
        "call_small": "¿Prefiere hablar? Llámenos",
        "team_eyebrow": "Un equipo local",
        "team_h": "Limpieza de una empresa local en la que puede confiar, semana tras semana",
        "team_p": "M.G Corporate Cleaning Services es una empresa local de Arizona. A propósito atendemos pocos edificios, para que cada cliente tenga equipos constantes, atención al detalle y dueños que contestan el teléfono.",
        "team_ticks": ["El mismo equipo capacitado en su edificio, para que nada se pase por alto", "Horarios según su negocio, de día o de noche", "Listas de tareas hechas para su espacio y revisadas con usted", "Respuestas rápidas cuando necesita algo extra"],
        "team_btn": "Agendar Visita Gratuita",
        "ind_eyebrow": "A Quién Servimos",
        "ind_h": "Programas de limpieza para los edificios que mueven al Valle",
        "ind_p": "Cada tipo de edificio tiene sus propios estándares. Elija el suyo para ver cómo lo limpiamos.",
        "learn": "Ver qué incluye",
        "svc_eyebrow": "Lo Que Hacemos",
        "svc_h": "Todo lo que su edificio necesita, en un solo horario",
        "services": [("spray", "Limpieza de oficinas y conserjería", "Polvo, superficies, escritorios, vidrios, áreas comunes, basura y reciclaje en cada visita."),
                     ("restroom", "Baños y suministros", "Baños desinfectados y suministros repuestos para que siempre estén listos."),
                     ("floor", "Cuidado de pisos", "Aspirado, barrido y trapeado de alfombra, loseta y pisos duros."),
                     ("shield", "Desinfección de puntos de contacto", "Manijas, apagadores, mostradores y equipo compartido desinfectados."),
                     ("move", "Limpieza de mudanza (entrada y salida)", "Oficinas y locales limpios de arriba a abajo antes de mudarse o después de salir."),
                     ("calendar", "Horarios a su medida", "Diario, de 3 a 5 veces por semana, o el plan que le funcione a su edificio.")],
        "ask_h": "Pregúntenos también por",
        "ask": [("floor", "Limpieza de construcción"), ("spray", "Limpieza después de remodelaciones"), ("move", "Limpieza de mudanza")],
        "ask_btn": "Pedir cotización",
        "why_eyebrow": "Por Qué MG",
        "why_h": "Estándares profesionales. Servicio personal.",
        "why": [("Asegurados para su protección", "Seguro de responsabilidad civil y compensación laboral en cada trabajo."),
                ("Precios claros y sencillos", "Una cotización por escrito después de la visita. Sin sorpresas."),
                ("Equipos en su horario", "Servicio de día o de noche sin interrumpir a su equipo."),
                ("Trato directo con los dueños", "Hable con quienes dirigen MG, no con un centro de llamadas.")],
        "steps": [("Visita gratuita", "Visitamos su edificio y conocemos lo que necesita."),
                  ("Cotización en 48 horas", "Un precio claro por escrito y un plan de limpieza."),
                  ("Su equipo empieza", "El servicio comienza en el horario que usted elija.")],
        "buy_eyebrow": "Para Departamentos de Compras",
        "buy_h": "Listos para contratos de gobierno y corporativos",
        "buy_p": "¿Compra para una agencia pública o una empresa grande? Esto es lo que normalmente pide su expediente de proveedores. Pídalo y le enviamos los documentos.",
        "buy_items": [("doc", "NAICS 561720", "Servicios de conserjería"),
                      ("badge", "LLC con licencia en Arizona", "Registrada ante la Arizona Corporation Commission"),
                      ("shield", "Responsabilidad civil y compensación laboral", "Certificado de seguro a solicitud"),
                      ("users", "Empresa propiedad de una mujer", "Administrada por sus dueños, empresa local")],
        "buy_coi": "Solicitar certificado de seguro",
        "buy_cap": "Solicitar nuestra declaración de capacidades",
        "coi_subject": "Solicitud de certificado de seguro",
        "cap_subject": "Solicitud de declaración de capacidades",
        "areas_eyebrow": "Áreas de Servicio",
        "areas_h": "Equipos locales en Phoenix y sus alrededores",
        "areas_p": "¿No sabe si estamos cerca? Pregúntenos.",
        "rev_eyebrow": "Reseñas", "rev_h": "Lo que dicen nuestros clientes", "rev_p": "Nos encantaría conocer su experiencia.",
        "rev_btn": "★ Dejar una Reseña",
        "faq_eyebrow": "Preguntas", "faq_h": "Preguntas frecuentes",
        "faq": [("¿Limpian fuera del horario de trabajo?", "Sí. Tenemos equipos de día y de noche, para que elija lo que mejor le funcione a su equipo."),
                ("¿Tienen licencia y seguro?", "Sí. M.G Corporate Cleaning Services es una LLC con licencia en Arizona, con seguro de responsabilidad civil y de compensación laboral. Con gusto le enviamos un certificado de seguro."),
                ("¿Qué tipos de edificios limpian?", "Oficinas de todos los tamaños, oficinas de gobierno y del estado, clínicas médicas y almacenes."),
                ("¿Limpian después de una construcción o remodelación?", "Sí. Pregúntenos por limpieza de construcción y después de remodelaciones. Quitamos el polvo y los residuos para que el espacio quede listo, y después podemos mantenerlo limpio con servicio regular."),
                ("¿Hacen limpieza de mudanza?", "Sí. Limpiamos oficinas y locales de arriba a abajo antes de que se mude o después de que salga, para que el espacio quede listo para el siguiente inquilino o para su primer día."),
                ("¿Qué tan rápido recibo una cotización?", "Después de la visita gratuita, recibirá una cotización por escrito en 48 horas."),
                ("¿Hablan español?", "Sí. Nuestro equipo es bilingüe, así que puede hablar con nosotros en inglés o en español."),
                ("¿Dónde trabajan?", "Servimos Phoenix y sus alrededores, incluyendo Glendale, Peoria, Surprise, Goodyear, Avondale, Tolleson, Litchfield Park y Buckeye.")],
    },
}


def mailto(subject):
    from urllib.parse import quote
    return f"mailto:{EMAIL}?subject={quote(subject)}"


def show_tab(i, n, lang):
    on = n == 0
    return (f'<button type="button" class="show-tab{" is-active" if on else ""}" role="tab" id="tab-{i["slug"]}" '
            f'aria-controls="panel-{i["slug"]}" aria-selected="{"true" if on else "false"}" tabindex="{0 if on else -1}">'
            f'{ic(i["icon"])}<span>{i[lang]["name"]}</span></button>')


def show_panel(i, n, lang, root, learn):
    c = i[lang]
    ticks = "".join(f"<li>{ic('check')}{x}</li>" for x in c["items"][:3])
    return (f'<div class="show-panel{" is-active" if n == 0 else ""}" role="tabpanel" id="panel-{i["slug"]}" aria-labelledby="tab-{i["slug"]}">'
            f'{scene(i["slug"], "s")}<div class="show-copy"><h3>{c["name"]}</h3><p>{c["intro"]}</p><ul class="ticks">{ticks}</ul>'
            f'<a class="btn" href="{ind_href(lang, i["slug"], root)}">{learn} {ic("arrow")}</a></div></div>')


def build_home(lang):
    h, t = HOME[lang], T[lang]
    path = "index.html"
    root = "" if lang == "en" else "../"
    checks = "".join(f"<li>{ic('check')}{c}</li>" for c in h["checks"])
    ticks = "".join(f"<li>{ic('check')}{c}</li>" for c in h["team_ticks"])
    tabs = "".join(show_tab(i, n, lang) for n, i in enumerate(INDUSTRIES))
    panels = "".join(show_panel(i, n, lang, root, h["learn"]) for n, i in enumerate(INDUSTRIES))
    svcs = "".join(f'<article class="card"><span class="ic-wrap">{ic(i)}</span><h3>{a}</h3><p>{b}</p></article>' for i, a, b in h["services"])
    asks = "".join(f"<li>{ic(i)}{a}</li>" for i, a in h["ask"])
    why = "".join(f'<div class="feature"><h3>{a}</h3><p>{b}</p></div>' for a, b in h["why"])
    steps = "".join(f"<li><span>{n}</span><h3>{a}</h3><p>{b}</p></li>" for n, (a, b) in enumerate(h["steps"], 1))
    buy = "".join(f'<div class="buy-item">{ic(i)}<span><strong>{a}</strong>{b}</span></div>' for i, a, b in h["buy_items"])
    areas = "".join(f'<a href="{area_href(lang, c["slug"], root)}">{ic("pin")}{city_name(c, lang)}</a>' for c in CITIES)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in h["faq"])
    body = f"""{header(lang, path, root, True)}
<main id="top">
  <section class="hero">
    {SKYLINE}
    {hero_scenes()}
    <div class="container hero-inner">
      <div class="hero-copy">
        <p class="eyebrow">{h['eyebrow']}</p>
        <h1>{h['h1']}</h1>
        <p class="lead">{h['lead']}</p>
        <ul class="hero-checks">{checks}</ul>
        <a href="tel:{PHONE_MAIN[1]}" class="hero-call">
          <span class="hero-call-ic">{ic('phone')}</span>
          <span><small>{h['call_small']}</small><strong>{PHONE_MAIN[0]}</strong></span>
        </a>
      </div>
      {quote_card(lang)}
    </div>
  </section>

{trust(lang)}
  <section class="section split-section">
    <div class="container split">
      <div class="split-art" aria-hidden="true">
        {OFFICE_ART}
      </div>
      <div class="split-copy">
        <p class="eyebrow">{h['team_eyebrow']}</p>
        <h2>{h['team_h']}</h2>
        <p>{h['team_p']}</p>
        <ul class="ticks">{ticks}</ul>
        <a href="#quote" class="btn">{h['team_btn']}</a>
      </div>
    </div>
  </section>

  <section id="industries" class="section section-tint">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">{h['ind_eyebrow']}</p>
        <h2>{h['ind_h']}</h2>
        <p>{h['ind_p']}</p>
      </div>
      <div class="showcase">
        <div class="show-tabs" role="tablist" aria-label="{h['ind_eyebrow']}">{tabs}</div>
        <div class="show-stage">{panels}</div>
      </div>
    </div>
  </section>

  <section id="services" class="section">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">{h['svc_eyebrow']}</p>
        <h2>{h['svc_h']}</h2>
      </div>
      <div class="grid grid-3">{svcs}</div>
      <div class="ask-strip">
        <strong>{h['ask_h']}</strong>
        <ul>{asks}</ul>
        <a href="#quote" class="btn btn-small">{h['ask_btn']}</a>
      </div>
    </div>
  </section>

  <section id="why" class="section section-dark">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">{h['why_eyebrow']}</p>
        <h2>{h['why_h']}</h2>
      </div>
      <div class="grid grid-4">{why}</div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section id="buyers" class="section">
    <div class="container buy">
      <div class="buy-copy">
        <p class="eyebrow">{h['buy_eyebrow']}</p>
        <h2>{h['buy_h']}</h2>
        <p>{h['buy_p']}</p>
        <div class="buy-actions">
          <a href="{mailto(h['coi_subject'])}" class="btn">{h['buy_coi']}</a>
          <a href="{mailto(h['cap_subject'])}" class="btn btn-ghost">{h['buy_cap']}</a>
        </div>
      </div>
      <div class="buy-grid">{buy}</div>
    </div>
  </section>

  <section id="areas" class="section section-tint">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">{h['areas_eyebrow']}</p>
        <h2>{h['areas_h']}</h2>
        <p>{h['areas_p']}</p>
      </div>
      <div class="area-links">{areas}</div>
    </div>
  </section>

  <section id="reviews" class="section">
    <div class="container">
      <div class="section-head">
        <p class="eyebrow">{h['rev_eyebrow']}</p>
        <h2>{h['rev_h']}</h2>
        <p id="reviews-sub">{h['rev_p']}</p>
      </div>
      <div class="grid grid-3" id="reviews-grid"></div>
      <p class="center"><a href="review.html" class="btn btn-ghost">{h['rev_btn']}</a></p>
    </div>
  </section>

{cta(lang)}
  <section id="faq" class="section section-tint">
    <div class="container narrow">
      <div class="section-head">
        <p class="eyebrow">{h['faq_eyebrow']}</p>
        <h2>{h['faq_h']}</h2>
      </div>
      {faq}
    </div>
  </section>
</main>

{footer(lang, root)}
{scripts(root, reviews=True)}"""
    return head(lang, h["title"], h["desc"], path, root) + body


# --------------------------------------------------------------------------
# Sub pages (industries and cities)
# --------------------------------------------------------------------------
def crumbs(lang, root, label):
    home = root + ("" if lang == "en" else "es/") + "index.html"
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{T[lang]["home"]}</a> <span>/</span> {label}</nav>'


def sub_page(lang, path, title, desc, crumb, eyebrow, h1, intro, items, related_title, related, city=None, facility=None):
    t = T[lang]
    root = "../" if lang == "en" else "../../"
    inc = "".join(f"<li>{ic('check')}{x}</li>" for x in items)
    why = "".join(f"<li>{ic('check')}{x}</li>" for x in t["sub_why"])
    rel = "".join(f'<a href="{href}">{label}</a>' for href, label in related)
    body = f"""{header(lang, path, root, False)}
<main id="top">
  <section class="hero hero-sub{' scene-on' if facility is not None else ''}">
    {SKYLINE}
    {hero_scenes(facility)}
    <div class="container hero-inner">
      <div class="hero-copy">
        {crumbs(lang, root, crumb)}
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{intro}</p>
        <a href="tel:{PHONE_MAIN[1]}" class="hero-call">
          <span class="hero-call-ic">{ic('phone')}</span>
          <span><small>{HOME[lang]['call_small']}</small><strong>{PHONE_MAIN[0]}</strong></span>
        </a>
      </div>
      {quote_card(lang, city=city, facility=facility)}
    </div>
  </section>

{trust(lang)}
  <section class="section">
    <div class="container two-col">
      <div>
        <h2 class="h2">{t['included']}</h2>
        <ul class="ticks">{inc}</ul>
      </div>
      <div>
        <h2 class="h2">{t['why_title']}</h2>
        <ul class="ticks">{why}</ul>
      </div>
    </div>
  </section>

  <section class="section section-tint">
    <div class="container">
      <h2 class="h2 center-h">{related_title}</h2>
      <div class="area-links">{rel}</div>
    </div>
  </section>

{cta(lang)}
</main>

{footer(lang, root)}
{scripts(root)}"""
    return head(lang, title, desc, path, root) + body


def build_industry(lang, ind):
    c = ind[lang]
    root = "../" if lang == "en" else "../../"
    path = f"industries/{ind['slug']}.html"
    if lang == "en":
        title = f"{c['name']} Cleaning | Phoenix & Surrounding Areas | M.G Corporate Cleaning"
        eyebrow = "Who we serve"
    else:
        title = f"Limpieza de {c['name']} | Phoenix y Alrededores | M.G Corporate Cleaning"
        eyebrow = "A quién servimos"
    desc = c["intro"][:155].rsplit(" ", 1)[0] + "…"
    related = [(ind_href(lang, o["slug"], root), o[lang]["name"]) for o in INDUSTRIES if o is not ind]
    related += [(area_href(lang, x["slug"], root), city_name(x, lang)) for x in CITIES]
    fac = INDUSTRIES.index(ind)
    return path, sub_page(lang, path, title, desc, c["name"], eyebrow, c["h1"], c["intro"], c["items"],
                          T[lang]["more_ind"], related, facility=fac)


def build_city(lang, city):
    root = "../" if lang == "en" else "../../"
    path = f"areas/{city['slug']}.html"
    name = city_name(city, lang)
    if lang == "en":
        where = f"{name}, AZ"
        title = f"Commercial Cleaning in {where} | Office & Janitorial | M.G Corporate Cleaning"
        h1 = f"Commercial cleaning in {where}"
        intro = city["en"] + " Free walkthrough and a written quote within 48 hours."
        eyebrow = "Areas we serve"
        items = ["Office and janitorial cleaning", "Government and state-funded offices", "Medical clinics and practices",
                 "Warehouses and distribution centers", "Move-in and move-out cleaning", "Day, night and weekend schedules"]
        desc = f"Commercial and office cleaning in {where}. Insured, day and night crews, free walkthrough and quote in 48 hours."
    else:
        where = f"{name}, AZ"
        title = f"Limpieza Comercial en {where} | Oficinas y Conserjería | M.G Corporate Cleaning"
        h1 = f"Limpieza comercial en {where}"
        intro = city["es"] + " Visita gratuita y cotización por escrito en 48 horas."
        eyebrow = "Áreas de servicio"
        items = ["Limpieza de oficinas y conserjería", "Oficinas de gobierno y del estado", "Clínicas y consultorios médicos",
                 "Almacenes y centros de distribución", "Limpieza de mudanza (entrada y salida)", "Horarios de día, de noche y fines de semana"]
        desc = f"Limpieza comercial y de oficinas en {where}. Asegurados, equipos de día y noche, visita gratuita y cotización en 48 horas."
    related = [(area_href(lang, o["slug"], root), city_name(o, lang)) for o in CITIES if o is not city]
    related += [(ind_href(lang, i["slug"], root), i[lang]["name"]) for i in INDUSTRIES]
    return path, sub_page(lang, path, title, desc, name, eyebrow, h1, intro, items,
                          T[lang]["more_areas"], related, city=name)


# --------------------------------------------------------------------------
# Review page
# --------------------------------------------------------------------------
REVIEW = {
    "en": {"title": "Leave a Review | M.G Corporate Cleaning Services", "desc": "Tell us about your experience with M.G Corporate Cleaning Services.",
           "eyebrow": "Your Feedback", "h1": "How did we do?",
           "p": "Thank you for choosing M.G Corporate Cleaning Services. A few words about your experience mean a lot to our small business.",
           "rating": "Your rating", "name": "Your name", "company": "Company", "text": "Your review", "text_ph": "What did you like about our service?",
           "perm": "I'm happy for M.G Corporate Cleaning Services to show my review on their website.", "submit": "Submit My Review",
           "back": "Back to site"},
    "es": {"title": "Deje una Reseña | M.G Corporate Cleaning Services", "desc": "Cuéntenos sobre su experiencia con M.G Corporate Cleaning Services.",
           "eyebrow": "Su Opinión", "h1": "¿Cómo lo hicimos?",
           "p": "Gracias por elegir M.G Corporate Cleaning Services. Unas palabras sobre su experiencia significan mucho para nuestro pequeño negocio.",
           "rating": "Su calificación", "name": "Su nombre", "company": "Empresa", "text": "Su reseña", "text_ph": "¿Qué le gustó de nuestro servicio?",
           "perm": "Acepto que M.G Corporate Cleaning Services muestre mi reseña en su sitio web.", "submit": "Enviar Mi Reseña",
           "back": "Volver al sitio"},
}


def build_review(lang):
    r, t = REVIEW[lang], T[lang]
    path = "review.html"
    root = "" if lang == "en" else "../"
    stars = "".join(
        f'<input type="radio" name="rating" id="s{n}" value="{n}"><label for="s{n}" title="{n}">★</label>' for n in range(5, 0, -1))
    lh = lang_href(lang, path, root)
    body = f"""<header class="site-header">
  <div class="container nav">
    <a href="index.html" class="logo" aria-label="M.G Corporate Cleaning Services">
      <span class="logo-mark">MG</span>
      <span class="logo-text">M.G Corporate Cleaning<small>{t['brand_sub']}</small></span>
    </a>
    <div class="nav-right nav-right-show">
      <a href="{lh}" class="lang-switch" aria-label="{t['lang_aria']}">{t['lang_short']}</a>
      <a href="index.html" class="btn btn-small">{r['back']}</a>
    </div>
  </div>
</header>

<main class="section section-tint review-main">
  <div class="container narrow">
    <div class="section-head">
      <p class="eyebrow">{r['eyebrow']}</p>
      <h1 class="page-title">{r['h1']}</h1>
      <p>{r['p']}</p>
    </div>
    <form id="review-form" class="form" novalidate>
      <fieldset class="stars-field">
        <legend>{r['rating']}</legend>
        <div class="stars">{stars}</div>
      </fieldset>
      <label>{r['name']}<input name="name" required autocomplete="name"></label>
      <label><span>{r['company']} <span class="opt">{t['opt']}</span></span><input name="company" autocomplete="organization"></label>
      <label>{r['text']}<textarea name="text" rows="5" required placeholder="{r['text_ph']}"></textarea></label>
      <label class="check"><input type="checkbox" name="permission"> {r['perm']}</label>
      <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
      <button class="btn btn-lg" type="submit">{r['submit']}</button>
      <p class="form-note" id="review-note" role="status"></p>
    </form>
  </div>
</main>

<footer class="site-footer">
  <div class="container foot">
    <span>© <span id="year"></span> M.G Corporate Cleaning Services. {t['rights']}</span>
    <a href="index.html">{r['back']}</a>
  </div>
</footer>

{scripts(root)}"""
    return head(lang, r["title"], r["desc"], path, root).replace("<body>", '<body class="review-page">') + body


# --------------------------------------------------------------------------
def main():
    pages = {}
    for lang in ("en", "es"):
        pre = "" if lang == "en" else "es/"
        pages[pre + "index.html"] = build_home(lang)
        pages[pre + "review.html"] = build_review(lang)
        for ind in INDUSTRIES:
            p, html = build_industry(lang, ind)
            pages[pre + p] = html
        for c in CITIES:
            p, html = build_city(lang, c)
            pages[pre + p] = html
    for p, html in pages.items():
        f = ROOT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html)
    urls = "".join(f"  <url><loc>{SITE_URL}{p.replace('index.html', '')}</loc></url>\n" for p in pages if not p.endswith("review.html"))
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    main()
