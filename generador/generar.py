#!/usr/bin/env python3
"""Genera la web estática de Clínica Antü en ./sitio a partir de contenido.py,
las landings de paginas.json y las fotos de ./fuentes.

Uso: python3 generar.py <carpeta Tratamientos>   (fotogramas de los videos)
"""
import html
import json
import os
import re
import shutil
import sys
from urllib.parse import quote

from PIL import Image, ImageOps

import contenido as C

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(os.path.dirname(AQUI), "docs")
FUENTES = os.path.join(AQUI, "fuentes")
TRAT_DIR = sys.argv[1] if len(sys.argv) > 1 else None
CARPETAS_VIDEO = {
    "01": "01-troneras-cierre-de-espacios", "02": "02-diseno-de-sonrisa", "03": "03-carillas-de-resina",
    "04": "04-ortodoncia-invisible-alineadores", "05": "05-armonizacion-facial-acido-hialuronico",
    "06": "06-medicina-reparativa-biestimuladores", "07": "07-lifting-7-puntos", "08": "08-botox-full-face",
    "09": "09-lipoaspiracion-papada", "10": "10-rinomodelacion-hilos-definitiva", "11": "11-implantes-dentales",
}
LANDINGS = json.load(open(os.path.join(FUENTES, "paginas.json"), encoding="utf-8"))
CAT = {c["slug"]: c for c in C.CATEGORIAS}

e = lambda s: html.escape(s or "", quote=True)


# ---------------------------------------------------------------- fotos
def webp(origen, nombre, anchos, recorte=None):
    """Guarda <nombre>-<ancho>.webp para cada ancho. Devuelve (ancho, alto) del mayor."""
    im = ImageOps.exif_transpose(Image.open(origen)).convert("RGB")
    if recorte:
        w, h = im.size
        rw, rh = recorte
        objetivo = rw / rh
        if w / h > objetivo:
            nw = int(h * objetivo)
            im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / objetivo)
            arriba = int((h - nh) * 0.35)
            im = im.crop((0, arriba, w, arriba + nh))
    os.makedirs(os.path.join(SALIDA, "img"), exist_ok=True)
    tam = None
    for a in anchos:
        a2 = min(a, im.width)
        r = im.resize((a2, round(im.height * a2 / im.width)), Image.LANCZOS)
        r.save(os.path.join(SALIDA, "img", f"{nombre}-{a}.webp"), "WEBP", quality=78, method=6)
        tam = r.size
    return tam


FOTOS = {}

# Texto alternativo de cada foto: lo que se ve, en una frase corta.
# Las miniaturas de las tarjetas van con alt vacío: son adorno, el nombre del tratamiento ya está al lado.
ALT = {
    "doctora-1": "La Dra. Carla Labbé, de delantal blanco, en una sala de la clínica",
    "doctora-3": "La Dra. Carla Labbé de brazos cruzados en la sala de procedimientos",
    "caso1-antes": "Papada de perfil con la zona a tratar marcada, antes de la lipopapada",
    "caso1-despues": "La misma papada de perfil después de la lipopapada",
    "caso2-antes": "Papada de otra paciente con la zona marcada, antes de la lipopapada",
    "caso2-despues": "La papada de la segunda paciente después de la lipopapada",
    "trat-lipopapada": "La Dra. Carla Labbé se toca la papada mientras explica el tratamiento",
    "trat-rinomodelacion-definitiva": "La Dra. Carla Labbé se toca el puente de la nariz mientras explica",
    "trat-lifting-7-hilos": "La Dra. Carla Labbé habla a cámara sobre el lifting con hilos",
    "trat-rinomodelacion-acido-hialuronico": "La Dra. Carla Labbé explica con las manos la rinomodelación",
    "trat-hilos-tensores": "La Dra. Carla Labbé habla a cámara sobre los hilos tensores",
    "trat-botox": "La Dra. Carla Labbé señala con los dedos las arrugas junto a los ojos",
    "trat-labios-y-armonizacion-facial": "La Dra. Carla Labbé habla a cámara sobre labios y armonización",
    "trat-bioestimuladores-de-colageno": "La Dra. Carla Labbé habla a cámara sobre los bioestimuladores",
    "trat-implantes-dentales": "La Dra. Carla Labbé habla a cámara sobre implantes dentales",
    "trat-diseno-de-sonrisa": "La Dra. Carla Labbé habla a cámara sobre el diseño de sonrisa",
    "trat-cierre-de-troneras-y-diastemas": "La Dra. Carla Labbé muestra con los dedos el espacio entre sus dientes",
    "trat-ortodoncia-invisible": "La Dra. Carla Labbé muestra un modelo de dientes con alineador",
    "trat-rehabilitacion-oral": "La Dra. Carla Labbé muestra un modelo dental con las manos",
    "trat-limpieza-y-periodoncia": "La Dra. Carla Labbé habla a cámara sobre la limpieza dental",
    "trat-extraccion-de-muelas-del-juicio": "La Dra. Carla Labbé habla a cámara sobre las muelas del juicio",
    "trat-urgencias-dentales": "La Dra. Carla Labbé habla a cámara sobre urgencias dentales",
}


def preparar_fotos():
    FOTOS["doctora-1"] = webp(os.path.join(FUENTES, "doctora-1.jpg"), "doctora-1", [480, 800], (4, 5))
    FOTOS["doctora-3"] = webp(os.path.join(FUENTES, "doctora-3.jpg"), "doctora-3", [480, 800], (4, 5))
    for c in ("caso1-antes", "caso1-despues", "caso2-antes", "caso2-despues"):
        FOTOS[c] = webp(os.path.join(FUENTES, c + ".jpg"), c, [400], (4, 5))
    for t in C.TRATAMIENTOS:
        if not t.get("foto") or not TRAT_DIR:
            continue
        f = os.path.join(TRAT_DIR, CARPETAS_VIDEO[t["foto"]], "fotogramas-landing", f"f{t['frame']:02d}.jpg")
        FOTOS["trat-" + t["slug"]] = webp(f, "trat-" + t["slug"], [400], (4, 5))


def img(nombre, alt=None, clase="", carga="lazy", sizes="(min-width: 900px) 40vw, 90vw"):
    """alt=None usa el texto de ALT; alt="" marca la foto como adorno."""
    if nombre not in FOTOS:
        return ""
    alt = ALT[nombre] if alt is None else alt
    w, h = FOTOS[nombre]
    anchos = sorted(int(f.rsplit("-", 1)[1][:-5]) for f in os.listdir(os.path.join(SALIDA, "img")) if f.startswith(nombre + "-") and f[len(nombre) + 1:-5].isdigit())
    srcset = ", ".join(f"/img/{nombre}-{a}.webp {min(a, w) if a == anchos[-1] else a}w" for a in anchos)
    prioridad = ' fetchpriority="high"' if carga == "eager" else ""
    return (f'<img class="{clase}" src="/img/{nombre}-{anchos[-1]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}" loading="{carga}" decoding="async"{prioridad}>')


# ---------------------------------------------------------------- piezas
def url_reserva(t):
    return f"{C.RESERVA}?t={quote(t['t'])}&utm_source=clinicaantu.com&utm_medium=web&utm_campaign={quote(t['slug'])}"


def url_whatsapp(texto):
    return f"https://wa.me/{C.WHATSAPP}?text={quote(texto)}"


ICONO_WA = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="22" height="22"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3c.2-.5.2-1 .2-1.1-.1-.1-.2-.2-.4-.3Z"/></svg>')


def whatsapp_flotante():
    """Botón de WhatsApp de todas las páginas. Va después del botón fijo para subir cuando ese aparece."""
    return (f'<a class="wa-flotante" href="{e(url_whatsapp(C.WHATSAPP_MENSAJE))}" target="_blank" rel="noopener" '
            f'data-evento="whatsapp" aria-label="Escribir por WhatsApp">{ICONO_WA}<span>WhatsApp</span></a>')


def evento_de(href):
    """Nombre del evento de analítica según adónde lleva el enlace (vacío si no se mide)."""
    if href.startswith("tel:"):
        return "llamar"
    if "wa.me/" in href:
        return "whatsapp"
    if href.startswith(C.RESERVA):
        return "agendar"
    return ""


def boton(texto, href, evento=""):
    evento = evento or evento_de(href) or "boton"
    return f'<a class="btn" href="{e(href)}" data-evento="{e(evento)}">{e(texto)}</a>'


def enlace(texto, href):
    evento = evento_de(href)
    ev = f' data-evento="{evento}"' if evento else ""
    return f'<a class="enlace" href="{e(href)}"{ev}>{e(texto)}</a>'


def cta_de(t, texto="Agendar mi evaluación"):
    """Botón principal de un tratamiento: agenda directa (o WhatsApp en corporal)."""
    if t.get("canal") == "whatsapp":
        return boton("Agendar por WhatsApp", url_whatsapp(f"Hola, quiero agendar {t['nombre'].lower()} (vi la web)."), "whatsapp")
    return boton(texto, url_reserva(t), "agendar")


def enlace_de(t, texto):
    """Misma acción que el botón principal, pero rebajada a enlace (para el medio de la página)."""
    if t.get("canal") == "whatsapp":
        return enlace(texto, url_whatsapp(f"Hola, quiero agendar {t['nombre'].lower()} (vi la web)."))
    return enlace(texto, url_reserva(t))


def cierre_simple(boton_html, nota="", titulo="¿Lista para agendar?"):
    """Banda final con el mismo botón principal de arriba de la página."""
    n = f'<p class="nota">{e(nota)}</p>' if nota else ""
    return f'<section class="cierre"><div class="envoltura angosto"><h2>{e(titulo)}</h2><div class="acciones">{boton_html}</div>{n}</div></section>'


def nota_eval(t):
    if t.get("canal") == "whatsapp":
        return "Te respondemos por WhatsApp con horarios y valores."
    return C.EVAL_ESTETICA if t.get("online") else C.EVAL_PRESENCIAL


LOGO = """<svg class="logo" viewBox="0 0 262 56" role="img" aria-labelledby="logo-t"><title id="logo-t">Clínica Antü</title>
<defs><linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9B949"/><stop offset=".5" stop-color="#F1D98E"/><stop offset="1" stop-color="#B8862B"/></linearGradient></defs>
<g fill="none" stroke="url(#oro)" stroke-width="2.2" transform="translate(28 28)">
<circle cx="0" cy="-11" r="11"/><circle cx="9.5" cy="-5.5" r="11"/><circle cx="9.5" cy="5.5" r="11"/>
<circle cx="0" cy="11" r="11"/><circle cx="-9.5" cy="5.5" r="11"/><circle cx="-9.5" cy="-5.5" r="11"/>
<path d="M-4 5 0-6 4 5"/></g><circle cx="28" cy="31" r="1.4" fill="#B8862B"/>
<text x="64" y="27" font-family="Rubik, sans-serif" font-weight="300" font-size="25" letter-spacing="5" fill="#55565A">ANTÜ</text>
<text x="65" y="44" font-family="Rubik, sans-serif" font-weight="400" font-size="8.6" letter-spacing="2.2" fill="#55565A">CLÍNICA DENTAL · ESTÉTICA</text></svg>"""


def cabecera(actual=""):
    items = [("/tratamientos/", "Tratamientos"), ("/armonizacion-orofacial/", "Estética facial"), ("/odontologia/", "Odontología"),
             ("/nosotros/", "Nosotros"), ("/contacto/", "Contacto")]
    nav = "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if u == actual else ""}>{n}</a></li>' for u, n in items)
    # En Bienestar corporal se agenda por WhatsApp (sin evaluación): la cabecera lleva al mismo lugar.
    if actual == "/bienestar-corporal/":
        agendar_cab = f'<a class="btn btn--cab" href="{e(url_whatsapp("Hola, quiero agendar un tratamiento corporal (vi la web)."))}" data-evento="whatsapp">Agendar</a>'
    else:
        agendar_cab = f'<a class="btn btn--cab" href="{C.RESERVA}?utm_source=clinicaantu.com&amp;utm_medium=web&amp;utm_campaign=cabecera" data-evento="agendar">Agendar</a>'
    return f"""<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="cab"><div class="envoltura cab__fila">
<a class="cab__logo" href="/" aria-label="Clínica Antü: ir al inicio">{LOGO}</a>
<nav aria-label="Principal"><details class="menu"><summary>Menú</summary><ul>{nav}</ul></details><ul class="menu__fijo">{nav}</ul></nav>
{agendar_cab}
</div></header>"""


def pie():
    cols = {c["slug"]: [t for t in C.TRATAMIENTOS if t["cat"] == c["slug"]] for c in C.CATEGORIAS}
    listas = "".join(
        f'<div><p class="pie__tit">{e(c["nombre"])}</p><ul>' +
        "".join(f'<li><a href="/{c["slug"]}/{t["slug"]}/">{e(t["nombre"])}</a></li>' for t in cols[c["slug"]]) +
        "</ul></div>" for c in C.CATEGORIAS)
    horario = "".join(f"<li>{d}: {h}</li>" for d, h in C.HORARIO)
    return f"""<footer class="pie"><div class="envoltura pie__grilla">
<div><p class="pie__tit">{e(C.NOMBRE)}</p><address>{e(C.DIRECCION)}<br>
<a href="tel:+56920957570" data-evento="llamar">{C.TELEFONO}</a><br><a href="mailto:{C.CORREO}">{C.CORREO}</a></address>
<ul>{horario}</ul><p>{e(C.SEREMI)}</p></div>{listas}
</div><div class="envoltura pie__legal"><a href="/nosotros/">Nosotros</a> · <a href="/faq/">Preguntas frecuentes</a> ·
<a href="/política-de-privacidad/">Política de privacidad</a> · <a href="/política-de-cookies/">Política de cookies</a> ·
<button type="button" data-cookies>Preferencias de cookies</button> · <a href="{C.INSTAGRAM}" rel="noopener">Instagram</a></div></footer>"""


def faq_html(preguntas, titulo="Preguntas frecuentes"):
    filas = "".join(f"<details><summary>{e(p)}</summary><p>{e(r)}</p></details>" for p, r in preguntas)
    return f'<section class="sec"><div class="envoltura angosto"><h2>{e(titulo)}</h2><div class="faq">{filas}</div></div></section>'


def faq_ld(preguntas):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in preguntas]}


DRA_ID = C.SITIO + "/nosotros/#dra-carla-labbe"
CLINICA_LD = {
    "@type": ["MedicalClinic", "Dentist"], "@id": C.SITIO + "/#clinica", "name": C.NOMBRE, "alternateName": C.NOMBRE_CORTO,
    "url": C.SITIO + "/", "telephone": C.TELEFONO, "email": C.CORREO,
    "image": C.SITIO + "/img/doctora-1-800.webp", "logo": C.SITIO + "/logo.svg",
    "address": {"@type": "PostalAddress", "streetAddress": "Los Conquistadores 2251, oficina 21", "postalCode": C.CODIGO_POSTAL,
                "addressLocality": "Providencia", "addressRegion": "Región Metropolitana", "addressCountry": "CL"},
    "geo": {"@type": "GeoCoordinates", "latitude": C.GEO[0], "longitude": C.GEO[1]},
    "hasMap": C.FICHA_GOOGLE,
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:30", "closes": "19:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:30", "closes": "14:00"}],
    "employee": {"@id": DRA_ID},
    "sameAs": C.PERFILES,
}
DRA_LD = {
    "@type": "Person", "@id": DRA_ID, "name": C.DOCTORA["nombre"], "jobTitle": C.DOCTORA["rol"],
    "alumniOf": "Universidad del Desarrollo", "worksFor": {"@id": C.SITIO + "/#clinica"}, "url": C.SITIO + "/nosotros/",
}


def migas_ld(migas):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": C.SITIO + u} for i, (n, u) in enumerate(migas)]}


def migas_html(migas):
    partes = [f'<a href="{u}">{e(n)}</a>' for n, u in migas[:-1]] + [f'<span aria-current="page">{e(migas[-1][0])}</span>']
    return '<nav class="migas envoltura" aria-label="Estás en">' + " / ".join(partes) + "</nav>"


PAGINAS = []


def css_minimo(css):
    """Quita comentarios y espacios: el CSS va dentro de cada página (no frena la carga)."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r"\s*([{}:;,>])\s*", r"\1", css).replace(";}", "}").strip()


# Letra Rubik servida desde la propia web (antes venía de Google Fonts y frenaba el primer dibujo).
CSS_LINEA = css_minimo(open(os.path.join(AQUI, "estilo.css"), encoding="utf-8").read())
CABEZA_COMUN = f"""<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/fuente/rubik-latin.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add('js')</script>
<style>{CSS_LINEA}</style>"""


def pagina(ruta, titulo, descripcion, cuerpo, ld=None, actual="", imagen="doctora-1-800", fijo=""):
    nuevo_titulo, nueva_desc = C.META.get(ruta, (None, None))
    titulo, descripcion = nuevo_titulo or titulo, nueva_desc or descripcion
    ld = ld or []
    grafo = json.dumps({"@context": "https://schema.org", "@graph": [CLINICA_LD, DRA_LD] + ld}, ensure_ascii=False)
    url = C.SITIO + quote(ruta)
    doc = f"""<!doctype html>
<html lang="es-CL"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descripcion)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_CL">
<meta property="og:site_name" content="Clínica Antü"><meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descripcion)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITIO}/img/{imagen}.webp">
<meta name="theme-color" content="#FBF7F1">
{CABEZA_COMUN}
<script type="application/ld+json">{grafo}</script>
</head><body>
{cabecera(actual)}
<main id="contenido">{cuerpo}</main>
{pie()}{fijo}{whatsapp_flotante()}
<script src="/sitio.js" defer></script>
</body></html>"""
    destino = os.path.join(SALIDA, ruta.strip("/"), "index.html") if ruta != "/" else os.path.join(SALIDA, "index.html")
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "w", encoding="utf-8").write(doc)
    PAGINAS.append(ruta)


def tarjeta_trat(t, carga="lazy"):
    foto = img("trat-" + t["slug"], "", "tarjeta__foto", carga, sizes="(min-width: 900px) 22vw, 90vw") if t.get("foto") else ""
    return (f'<li class="tarjeta">{foto}<div class="tarjeta__cuerpo"><h3><a href="/{t["cat"]}/{t["slug"]}/">{e(t["nombre"])}</a></h3>'
            f'<p>{e(t["resumen"])}</p></div></li>')


def pasos_eval(t):
    dental = t["cat"] == "odontologia"
    quien = "la doctora" if t["cat"] != "bienestar-corporal" else "la kinesióloga"
    items = [("Revisa tu caso", f"{quien.capitalize()} revisa {'tu boca' if dental else 'la zona'} y te escucha. Si no eres candidata, te lo dice."),
             ("Te explica qué haría", "Qué tratamiento te sirve, cómo sería y qué cuidados tendrás."),
             ("Decides con el valor exacto", "Te damos el valor de tu caso y las formas de pago. Sin compromiso.")]
    return "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in items)


# ---------------------------------------------------------------- landing ya escrita
def limpiar(texto):
    # La evaluación se cobra en la reserva: se usa el texto oficial, y no se afirman títulos sin certificado.
    texto = texto.replace(", implantóloga", "")
    texto = re.sub(r"Evaluación presencial \$30\.000, o \$20\.000 si la pagas ahora con el link\.", "Evaluación presencial $30.000, o $20.000 si la pagas al agendar con el link.", texto)
    return texto


def parrafos(texto):
    return "".join(f"<p>{e(limpiar(p))}</p>" for p in (texto or "").split("\n") if p.strip())


def items_html(items, clase="lista"):
    filas = []
    for it in items:
        tit, tx = (it.get("titulo", ""), it.get("texto", "")) if isinstance(it, dict) else ("", it)
        if not (tit or tx):
            continue
        filas.append(f"<li>{'<h3>' + e(tit) + '</h3>' if tit else ''}{'<p>' + e(limpiar(tx)) + '</p>' if tx else ''}</li>")
    return f'<ul class="{clase}">' + "".join(filas) + "</ul>" if filas else ""


AGENDA_CORTA = ("La Dra. Carla Labbé evalúa, trata y controla a cada paciente ella misma. Por eso su agenda es corta. "
                "Los días y horas libres los ves al agendar. La evaluación es la única forma de partir.")
CATS_TRAT = {t["slug"]: t for t in C.TRATAMIENTOS}


def bloque_precio(t, faq):
    """Responde «precio» (lo más buscado) sin publicar la cifra del tratamiento."""
    if t.get("canal") == "whatsapp":
        return "", faq
    base = next((r for p, r in faq if p.startswith("¿Cuánto cuesta")), "")
    faq = [(p, r) for p, r in faq if not p.startswith("¿Cuánto cuesta")]
    depende = f"El valor depende {t['precio']}." if t.get("precio") else base
    return (f'<section class="sec sec--alt"><div class="envoltura angosto"><p class="etiqueta">Valor</p><h2>{e(t["nombre"])}: ¿cuánto cuesta?</h2>'
            f'<p>{e(depende)} No publicamos un precio único porque cada caso es distinto. En tu evaluación la doctora revisa tu caso y te da '
            f'el valor exacto y las formas de pago: débito, crédito o cuotas.</p><p class="nota">{e(nota_eval(t))}</p>'
            f'<div class="acciones">{cta_de(t)}</div></div></section>'), faq


def bloque_relacionados(t):
    rel = [CATS_TRAT[r] for r in t.get("rel", []) if r in CATS_TRAT]
    if not rel:
        return ""
    items = "".join(f'<li><p><a class="enlace" href="/{r["cat"]}/{r["slug"]}/">{e(r["nombre"])}</a>: {e(r["resumen"])}</p></li>' for r in rel)
    quien = (f'<p>Te atiende la {enlace(C.DOCTORA["nombre"], "/nosotros/")}, cirujana dentista de la Universidad del Desarrollo, '
             f'en {e(C.DIRECCION)}.</p>') if t["cat"] != "bienestar-corporal" else ""
    return f'<section class="sec"><div class="envoltura angosto"><p class="etiqueta">También te puede interesar</p><h2>Tratamientos parecidos</h2><ul class="lista">{items}</ul>{quien}</div></section>'


def render_landing(t):
    secs = LANDINGS[t["landing"]]["clase"]["secciones"]
    out, alterna = [], False
    for s in secs:
        if not s.get("visible") or s["tipo"] in ("aviso", "testimonios"):
            continue
        tipo = s["tipo"]
        # Un solo botón principal por página: dorado arriba y abajo; en el medio, enlace con su texto.
        primario = enlace_de(t, s["boton"]["texto"] or "Agendar mi evaluación") if s["boton"]["accion"] == "reserva" else ""
        eti = f'<p class="etiqueta">{e(s["etiqueta"])}</p>' if s.get("etiqueta") else ""
        if tipo == "portada":
            wa = enlace(s["boton2"]["texto"] or "Escríbenos por WhatsApp",
                        url_whatsapp(f"Hola, vi la página de {t['nombre'].lower()} en clinicaantu.com y quiero saber si soy candidata."))
            h1 = t.get("h1") or s["titulo"]
            bajada = f"<p><strong>{e(s['titulo'])}</strong></p>" if t.get("h1") else ""
            out.append(f"""<section class="portada"><div class="envoltura portada__grilla"><div>{eti}<h1>{e(h1)}</h1>{bajada}
{parrafos(s['texto'])}<div class="acciones">{cta_de(t)}{wa}</div><p class="nota">{e(s['nota'])}</p></div>
{img('trat-' + t['slug'], None, 'portada__foto', 'eager')}</div></section>""")
            continue
        if s.get("titulo") == "La doctora atiende pocos días a la semana":
            # Regla 06-12: los horarios de la doctora salen de DentalSoft; nunca días fijos en la web.
            s = dict(s, titulo="La doctora atiende a pocas pacientes", texto=AGENDA_CORTA)
        alterna = not alterna
        clase = "sec sec--alt" if alterna else "sec"
        cab = f"{eti}<h2>{e(s['titulo'])}</h2>" if s.get("titulo") else eti
        cuerpo = ""
        if tipo == "cifras":
            cuerpo = '<ul class="cifras">' + "".join(f"<li><strong>{e(i['titulo'])}</strong><span>{e(i['texto'])}</span></li>" for i in s["items"]) + "</ul>"
            cab = '<h2 class="oculto">En corto</h2>'
        elif tipo == "pasos":
            cuerpo = parrafos(s["texto"]) + items_html(s["items"], "pasos") + (f'<p class="nota">{e(s["nota"])}</p>' if s.get("nota") else "")
        elif tipo == "comparacion":
            cuerpo = (parrafos(s["texto"]) + '<div class="dos">' +
                      f'<div class="col col--antes"><h3>{e(s["columna_a"])}</h3>{items_html(s["items"])}</div>' +
                      f'<div class="col col--despues"><h3>{e(s["columna_b"])}</h3>{items_html(s["items_no"])}</div></div>')
        elif tipo == "para_quien":
            cuerpo = (parrafos(s["texto"]) + '<div class="dos">' +
                      f'<div class="col col--despues"><h3>{e(s["columna_a"])}</h3>{items_html(s["items"])}</div>' +
                      f'<div class="col col--antes"><h3>{e(s["columna_b"])}</h3>{items_html(s["items_no"])}</div></div>')
        elif tipo == "antes_despues":
            if not t.get("casos"):
                alterna = not alterna
                continue
            pares = "".join(
                f'<figure class="caso">{img(f"caso{n}-antes", sizes="(min-width: 700px) 22vw, 45vw")}{img(f"caso{n}-despues", sizes="(min-width: 700px) 22vw, 45vw")}'
                f'<figcaption>Caso {n}: antes y después</figcaption></figure>' for n in (1, 2))
            cuerpo = parrafos(s["texto"]) + f'<div class="casos">{pares}</div>'
        elif tipo == "tarjetas":
            cuerpo = parrafos(s["texto"]) + items_html(s["items"], "grilla3")
        elif tipo == "lista":
            cuerpo = parrafos(s["texto"]) + items_html(s["items"], "grilla2") + (f'<p class="nota">{e(limpiar(s["nota"]))}</p>' if s.get("nota") else "")
        elif tipo == "texto":
            cuerpo = parrafos(s["texto"]) + items_html(s["items"])
        elif tipo == "cierre":
            out.append(f"""<section class="cierre"><div class="envoltura angosto">{eti}<h2>{e(s['titulo'])}</h2>{parrafos(s['texto'])}
<div class="acciones">{cta_de(t)}</div><p class="nota">{e(nota_eval(t))}</p></div></section>""")
            continue
        acciones = f'<div class="acciones">{primario}</div>' if primario else ""
        out.append(f'<section class="{clase}"><div class="envoltura angosto">{cab}{cuerpo}{acciones}</div></section>')
    return "".join(out)


# ---------------------------------------------------------------- páginas
def render_ficha(t):
    wa_txt = f"Hola, vi la página de {t['nombre'].lower()} en clinicaantu.com y tengo una duda."
    secundario = "" if t.get("canal") == "whatsapp" else enlace("Tengo una duda: escribir por WhatsApp", url_whatsapp(wa_txt))
    foto = img("trat-" + t["slug"], None, "portada__foto", "eager") if t.get("foto") else ""
    quien = "con la Dra. Carla Labbé" if t["cat"] != "bienestar-corporal" else "con nuestra kinesióloga"
    datos = '<ul class="cifras">' + "".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in t["datos"]) + "</ul>"
    no_para = [x for x in t["no_para"] if x != "—"]
    pq = (f'<div class="dos"><div class="col col--despues"><h3>Es para ti si…</h3><ul class="lista">{"".join(f"<li><p>{e(x)}</p></li>" for x in t["para"])}</ul></div>'
          + (f'<div class="col col--antes"><h3>Mejor no, si…</h3><ul class="lista">{"".join(f"<li><p>{e(x)}</p></li>" for x in no_para)}</ul></div>' if no_para else "")
          + "</div>")
    eval_titulo = "Tu evaluación" if t.get("canal") != "whatsapp" else "Cómo agendar"
    return f"""<section class="portada"><div class="envoltura portada__grilla"><div><p class="etiqueta">{e(t['nombre'])} {quien}</p>
<h1>{e(t['h1'])}</h1><p>{e(t['lead'])}</p><div class="acciones">{cta_de(t)}{secundario}</div><p class="nota">{e(nota_eval(t))}</p></div>{foto}</div></section>
<section class="sec sec--alt"><div class="envoltura angosto"><h2 class="oculto">En corto</h2>{datos}</div></section>
<section class="sec"><div class="envoltura angosto"><p class="etiqueta">Antes de agendar</p><h2>¿Es para ti?</h2>{pq}</div></section>
<section class="sec sec--alt"><div class="envoltura angosto"><p class="etiqueta">{eval_titulo}</p><h2>Una cita para saber qué te sirve</h2>
<ol class="pasos">{pasos_eval(t)}</ol><div class="acciones">{cta_de(t)}</div></div></section>"""


def pag_tratamiento(t):
    cat = CAT[t["cat"]]
    ruta = f"/{cat['slug']}/{t['slug']}/"
    migas = [("Inicio", "/"), (cat["nombre"], f"/{cat['slug']}/"), (t["nombre"], ruta)]
    if t.get("landing"):
        seo = LANDINGS[t["landing"]]["clase"]["seo"]
        titulo, desc = seo["titulo"], limpiar(seo["descripcion"])
        cuerpo = render_landing(t)
        faq = [("¿Cuánto cuesta la evaluación?", nota_eval(t))] + t.get("faq_extra", [])
        precio, _ = bloque_precio(t, [])
    else:
        titulo = f"{t['nombre']} en Providencia | Clínica Antü"
        desc = f"{t['resumen']} Agenda tu evaluación en Providencia."
        cuerpo = render_ficha(t)
        precio, faq = bloque_precio(t, t["faq"])
        faq = faq + t.get("faq_extra", [])
    titulo = t.get("titulo_seo") or titulo
    cuerpo += precio + faq_html(faq) + bloque_relacionados(t)
    ld = [migas_ld(migas), faq_ld(faq), {
        "@type": "MedicalWebPage", "name": titulo, "url": C.SITIO + quote(ruta), "about": {"@type": "MedicalProcedure", "name": t["nombre"]},
        "provider": {"@id": C.SITIO + "/#clinica"}}]
    texto_fijo = "Agendar por WhatsApp" if t.get("canal") == "whatsapp" else "Agendar mi evaluación"
    href = url_whatsapp(f"Hola, quiero agendar {t['nombre'].lower()} (vi la web).") if t.get("canal") == "whatsapp" else url_reserva(t)
    fijo = f'<div class="fijo"><a class="btn" href="{e(href)}" data-evento="agendar">{texto_fijo}</a></div>'
    imagen = f"trat-{t['slug']}-400" if t.get("foto") else "doctora-1-800"
    pagina(ruta, titulo, desc, migas_html(migas) + cuerpo, ld, f"/{cat['slug']}/", imagen, fijo)


def pag_categoria(c):
    ts = [t for t in C.TRATAMIENTOS if t["cat"] == c["slug"]]
    ruta = f"/{c['slug']}/"
    migas = [("Inicio", "/"), (c["nombre"], ruta)]
    primario = (boton("Agendar mi evaluación", f"{C.RESERVA}?utm_source=clinicaantu.com&utm_medium=web&utm_campaign={c['slug']}", "agendar")
                if c["slug"] != "bienestar-corporal" else
                boton("Agendar por WhatsApp", url_whatsapp("Hola, quiero agendar un tratamiento corporal (vi la web)."), "whatsapp"))
    nota = {"armonizacion-orofacial": C.EVAL_ESTETICA, "odontologia": C.EVAL_PRESENCIAL + " Lo dental se evalúa solo en la clínica.",
            "bienestar-corporal": "Te respondemos por WhatsApp con horarios y valores."}[c["slug"]]
    cuerpo = f"""{migas_html(migas)}<section class="portada"><div class="envoltura portada__grilla"><div><p class="etiqueta">{e(c['nombre_largo'])}</p>
<h1>{e(c['h1'])}</h1><p>{e(c['intro'])}</p><div class="acciones">{primario}</div><p class="nota">{e(nota)}</p></div>
{img(c['foto'], None, 'portada__foto', 'eager')}</div></section>
<section class="sec sec--alt"><div class="envoltura"><h2>Elige tu tratamiento</h2><ul class="tarjetas">{''.join(tarjeta_trat(t) for t in ts)}</ul></div></section>
{faq_html(C.FAQ_GENERAL[:5])}
{cierre_simple(primario, nota)}"""
    pagina(ruta, c["titulo_seo"], c["descripcion"], cuerpo, [migas_ld(migas), faq_ld(C.FAQ_GENERAL[:5])], ruta, c["foto"] + "-800")


def tabs_tratamientos(id_base="t", nivel="h3", primera="lazy"):
    """Pestañas por categoría (Estética facial / Odontología / Corporal). Sin JS se ven todas."""
    botones = "".join(
        f'<button type="button" role="tab" id="{id_base}-tab-{c["slug"]}" aria-controls="{id_base}-{c["slug"]}" aria-selected="{"true" if i == 0 else "false"}">{e(c["nombre"])}</button>'
        for i, c in enumerate(C.CATEGORIAS))
    paneles = "".join(
        f'<div class="panel" role="tabpanel" id="{id_base}-{c["slug"]}" aria-labelledby="{id_base}-tab-{c["slug"]}">'
        f'<{nivel} class="panel__tit">{e(c["nombre"])}</{nivel}><ul class="tarjetas">{"".join(tarjeta_trat(t, primera if i == 0 and k == 0 else "lazy") for k, t in enumerate(x for x in C.TRATAMIENTOS if x["cat"] == c["slug"]))}</ul>'
        f'<p>{enlace("Ver todo " + c["nombre"].lower(), "/" + c["slug"] + "/")}</p></div>'
        for i, c in enumerate(C.CATEGORIAS))
    return f'<div class="pestanas"><div class="pestanas__lista" role="tablist" aria-label="Tratamientos por área">{botones}</div>{paneles}</div>'


def selector_agenda(campana):
    """Elige el tratamiento y va directo a la reserva de ese tratamiento (una sola acción)."""
    grupos = "".join(
        f'<optgroup label="{e(c["nombre"])}">' + "".join(
            f'<option value="{e(url_reserva(t) if t.get("canal") != "whatsapp" else url_whatsapp("Hola, quiero agendar " + t["nombre"].lower() + " (vi la web)."))}">{e(t["nombre"])}</option>'
            for t in C.TRATAMIENTOS if t["cat"] == c["slug"]) + "</optgroup>" for c in C.CATEGORIAS)
    general = f"{C.RESERVA}?utm_source=clinicaantu.com&utm_medium=web&utm_campaign={campana}"
    return (f'<form class="agenda" action="{general}" method="get" data-agenda><label for="agenda-{campana}">¿Qué te interesa?</label>'
            f'<select id="agenda-{campana}" name="destino"><option value="{general}">Aún no lo sé: quiero que la doctora me oriente</option>{grupos}</select>'
            f'<button class="btn" type="submit" data-evento="agendar">Agendar mi evaluación</button></form>')


def pag_inicio():
    reserva = f"{C.RESERVA}?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=inicio"
    testimonios = "".join(f'<figure class="testimonio"><blockquote><p>«{e(t)}»</p></blockquote><figcaption>{e(n)}</figcaption></figure>' for n, t in C.TESTIMONIOS)
    equipo = "".join(f'<li><h3>{e(n)}</h3><p class="etiqueta">{e(r)}</p><p>{e(x)}</p></li>' for n, r, x in C.EQUIPO)
    casos = "".join(
        f'<figure class="caso">{img(f"caso{n}-antes", sizes="(min-width: 700px) 22vw, 45vw")}{img(f"caso{n}-despues", sizes="(min-width: 700px) 22vw, 45vw")}'
        f'<figcaption>Lipopapada, caso {n}: antes y después</figcaption></figure>' for n in (1, 2))
    cuerpo = f"""<section class="portada portada--inicio"><div class="envoltura portada__grilla"><div>
<p class="etiqueta">Clínica dental y estética facial · Providencia</p>
<h1>Te evalúa la misma doctora que te va a tratar.</h1>
<p>Diseño de sonrisa, implantes, lipopapada, rinomodelación y lifting con hilos. En una cita de 30 minutos sabes si el tratamiento es para ti y cuánto cuesta en tu caso.</p>
<div class="acciones">{boton('Agendar mi evaluación', '#agenda', 'agendar')}</div>
<p class="nota">{e(C.EVAL_PRESENCIAL)}</p></div>
{img('doctora-1', None, 'portada__foto', 'eager')}</div></section>

<section class="sec sec--alt"><div class="envoltura"><p class="etiqueta">La clínica en corto</p><h2>Lo que puedes esperar antes de llegar.</h2>
<p>Una clínica chica, a propósito: con tiempo para cada paciente.</p>
<ul class="cifras cifras--grandes"><li><strong>30 min</strong><span>de evaluación, sin apuro</span></li><li><strong>1 doctora</strong><span>te evalúa, te trata y te controla</span></li>
<li><strong>2 salas</strong><span>de procedimientos equipadas</span></li><li><strong>SEREMI</strong><span>autorización sanitaria desde 2021</span></li></ul></div></section>

<section class="sec"><div class="envoltura portada__grilla"><div><p class="etiqueta">Nuestra historia</p><h2>Odontología y estética facial, con la misma doctora.</h2>
<p>La Dra. Carla Labbé se tituló de cirujana dentista en la Universidad del Desarrollo, con distinción, en 2014. Después se formó en ortodoncia, oclusión, laminados y armonización orofacial.</p>
<p>Hoy dirige Antü en Providencia, con autorización sanitaria para box dental y estético desde 2021. La idea es simple: que la misma doctora que te evalúa sea la que te trata y la que te controla, sin pasarte de mano en mano.</p>
<p>{enlace('Conocer la clínica', '/nosotros/')}</p></div>
{img('doctora-3', None, 'portada__foto')}</div></section>

<section class="sec sec--alt" id="tratamientos"><div class="envoltura"><p class="etiqueta">Tratamientos</p><h2>Elige tu área y entra a tu tratamiento.</h2>
<p>Cada tratamiento tiene su página: qué es, para quién es y para quién no, cómo se hace y tu botón para agendar.</p>
{tabs_tratamientos('inicio')}</div></section>

<section class="sec"><div class="envoltura"><p class="etiqueta">Tu evaluación</p><h2>Dos formas de partir, según dónde vives.</h2>
<p>Las dos terminan igual: sabes si el tratamiento es para ti, cómo sería y el valor exacto de tu caso.</p>
<div class="dos caminos"><div class="col"><h3>Evaluación presencial</h3><p class="etiqueta">$30.000 · $20.000 si la pagas al agendar</p>
<ul class="lista"><li><p><strong>Para quién:</strong> todas las pacientes, y la única opción en tratamientos dentales.</p></li><li><p><strong>Dónde:</strong> en la clínica, Providencia.</p></li><li><p><strong>Incluye:</strong> diagnóstico, tu plan, el valor exacto y las formas de pago.</p></li></ul></div>
<div class="col"><h3>Evaluación online</h3><p class="etiqueta">$10.000 por videollamada</p>
<ul class="lista"><li><p><strong>Para quién:</strong> quienes viven en regiones, en lipopapada, rinomodelación, lifting e hilos.</p></li><li><p><strong>Dónde:</strong> desde tu casa.</p></li><li><p><strong>Incluye:</strong> saber si eres candidata antes de viajar.</p></li></ul></div></div>
<div class="acciones">{enlace('Ver horarios y agendar', '#agenda')}</div></div></section>

<section class="sec sec--alt"><div class="envoltura"><p class="etiqueta">El equipo</p><h2>Con nombre, cara y trayectoria.</h2><ul class="grilla3 equipo">{equipo}</ul></div></section>

<section class="sec"><div class="envoltura"><p class="etiqueta">Pacientes</p><h2>No te lo contamos nosotros.</h2><div class="dos">{testimonios}</div>
<h3 class="sec__sub">Casos reales</h3><p>Fotos publicadas con autorización de cada paciente. Cada caso es distinto y el resultado depende de la evaluación.</p><div class="casos">{casos}</div></div></section>

<section class="sec sec--alt" id="agenda"><div class="envoltura angosto"><p class="etiqueta">El siguiente paso</p><h2>Agenda tu evaluación aquí.</h2>
<p>Elige lo que te interesa y verás los días y horas libres de la doctora. Toma un minuto.</p>{selector_agenda('inicio')}
<p class="nota">{e(C.EVAL_ESTETICA)} Lo dental se evalúa solo en la clínica.</p></div></section>

{faq_html(C.FAQ_GENERAL, 'Lo que más nos preguntan.')}
<section class="cierre"><div class="envoltura angosto"><h2>Clínica Antü</h2><p>{e(C.DIRECCION)}. {e(C.COMO_LLEGAR)}</p>
<div class="acciones">{boton('Agendar mi evaluación', '#agenda', 'agendar')}</div></div></section>"""
    titulo = "Clínica Antü | Dentista y estética facial en Providencia"
    desc = "Implantes, diseño de sonrisa, lipopapada, rinomodelación y lifting con hilos en Providencia. Agenda tu evaluación con la Dra. Carla Labbé."
    pagina("/", titulo, desc, cuerpo, [faq_ld(C.FAQ_GENERAL), {"@type": "WebSite", "name": "Clínica Antü", "url": C.SITIO + "/"}])


def pag_tratamientos():
    migas = [("Inicio", "/"), ("Tratamientos", "/tratamientos/")]
    cuerpo = f"""{migas_html(migas)}<section class="portada"><div class="envoltura"><p class="etiqueta">Tratamientos</p>
<h1>Todos los tratamientos de Antü.</h1><p>Elige tu área. Cada tratamiento tiene su página con todo lo que necesitas saber y su botón para agendar.</p>
<div class="acciones">{boton('Agendar mi evaluación', '#agenda', 'agendar')}</div></div></section>
<section class="sec sec--alt"><div class="envoltura">{tabs_tratamientos('trat', 'h2', 'eager')}</div></section>
<section class="sec" id="agenda"><div class="envoltura angosto"><p class="etiqueta">El siguiente paso</p><h2>Agenda tu evaluación aquí.</h2>{selector_agenda('tratamientos')}
<p class="nota">{e(C.EVAL_ESTETICA)} Lo dental se evalúa solo en la clínica.</p></div></section>"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{C.SITIO}/{t['cat']}/{t['slug']}/", "name": t["nombre"]} for i, t in enumerate(C.TRATAMIENTOS)]
    pagina("/tratamientos/", "Tratamientos dentales y de estética facial | Clínica Antü",
           "Todos los tratamientos de Clínica Antü en Providencia: estética facial, odontología y bienestar corporal. Agenda tu evaluación.",
           cuerpo, [migas_ld(migas), {"@type": "ItemList", "itemListElement": items}], "/tratamientos/")


def pag_nosotros():
    cuerpo = f"""{migas_html([('Inicio', '/'), ('Nosotros', '/nosotros/')])}
<section class="portada"><div class="envoltura portada__grilla"><div><p class="etiqueta">Nosotros</p><h1>Una clínica chica, a propósito</h1>
<p>En Antü la misma doctora te evalúa, te trata y te controla. Atendemos con tiempo: evaluaciones de 30 minutos y tratamientos desde una hora.</p>
<p>Odontología general y estética, ortodoncia, implantes y armonización orofacial, en dos salas de procedimientos equipadas.</p>
<div class="acciones">{boton('Agendar mi evaluación', C.RESERVA + '?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=nosotros', 'agendar')}</div></div>
{img('doctora-3', None, 'portada__foto', 'eager')}</div></section>
<section class="sec sec--alt"><div class="envoltura angosto"><p class="etiqueta">Quién te atiende</p><h2>{e(C.DOCTORA['nombre'])}</h2><p>{e(C.DOCTORA['rol'])}.</p>
<ul class="lista">{''.join(f'<li><p>{e(x)}</p></li>' for x in C.DOCTORA['texto'])}</ul>
<p>La acompaña un equipo con ortodoncista y kinesióloga.</p></div></section>
<section class="sec"><div class="envoltura angosto"><p class="etiqueta">Autorización sanitaria</p><h2>Salas certificadas por la SEREMI</h2>
<p>Contamos con autorización de la SEREMI de Salud RM para box dental y estético, toma de radiografías y esterilización.</p>
<p>{e(C.SEREMI)}. Directora técnica: {e(C.DOCTORA['nombre'])}.</p></div></section>
{cierre_simple(boton('Agendar mi evaluación', C.RESERVA + '?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=nosotros', 'agendar'), C.EVAL_ESTETICA)}"""
    pagina("/nosotros/", "Nosotros | Clínica Antü, Providencia", "Conoce a la Dra. Carla Labbé y las salas certificadas por la SEREMI de Clínica Antü en Providencia.",
           cuerpo, [migas_ld([("Inicio", "/"), ("Nosotros", "/nosotros/")])], "/nosotros/", "doctora-3-800")


def pag_contacto():
    horario = "".join(f"<li><p><strong>{d}:</strong> {h}</p></li>" for d, h in C.HORARIO)
    mapa = "https://www.google.com/maps/search/?api=1&query=" + quote("Clínica Antü, " + C.DIRECCION)
    cuerpo = f"""{migas_html([('Inicio', '/'), ('Contacto', '/contacto/')])}
<section class="portada"><div class="envoltura angosto"><p class="etiqueta">Contacto</p><h1>Cómo llegar y cómo agendar</h1>
<p>La forma más rápida es agendar en línea: eliges el tratamiento, el día y la hora en un minuto.</p>
<div class="acciones">{boton('Agendar mi evaluación', C.RESERVA + '?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=contacto', 'agendar')}{enlace('Escribir por WhatsApp', url_whatsapp('Hola, tengo una consulta (vi la web).'))}</div></div></section>
<section class="sec sec--alt"><div class="envoltura angosto dos"><div><h2>Dirección</h2><address><p>{e(C.DIRECCION)}</p></address><p>{e(C.COMO_LLEGAR)}</p>
<p>{enlace('Abrir en Google Maps', mapa)}</p></div><div><h2>Horario</h2><ul class="lista">{horario}</ul>
<p><a class="enlace" href="tel:+56920957570" data-evento="llamar">{C.TELEFONO}</a><br><a class="enlace" href="mailto:{C.CORREO}">{C.CORREO}</a></p></div></div></section>
{cierre_simple(boton('Agendar mi evaluación', C.RESERVA + '?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=contacto', 'agendar'), C.EVAL_ESTETICA)}"""
    pagina("/contacto/", "Contacto y horario | Clínica Antü, Providencia", "Dirección, horario, teléfono y WhatsApp de Clínica Antü en Los Conquistadores 2251, Providencia.",
           cuerpo, [migas_ld([("Inicio", "/"), ("Contacto", "/contacto/")])], "/contacto/")


def pag_faq():
    cuerpo = migas_html([("Inicio", "/"), ("Preguntas frecuentes", "/faq/")]) + \
        f'<section class="portada"><div class="envoltura angosto"><p class="etiqueta">Ayuda</p><h1>Preguntas frecuentes</h1><p>Lo que más nos preguntan antes de agendar.</p>' + \
        f'<div class="acciones">{boton("Agendar mi evaluación", C.RESERVA + "?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=faq", "agendar")}</div></div></section>' + \
        faq_html(C.FAQ_GENERAL, "Antes de tu evaluación") + \
        f'<section class="cierre"><div class="envoltura angosto"><h2>¿Lista para agendar?</h2><div class="acciones">{boton("Agendar mi evaluación", C.RESERVA + "?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=faq", "agendar")}</div></div></section>'
    pagina("/faq/", "Preguntas frecuentes | Clínica Antü", "Valor de la evaluación, formas de pago, FONASA e ISAPRE, estacionamiento y horario de Clínica Antü.",
           cuerpo, [migas_ld([("Inicio", "/"), ("Preguntas frecuentes", "/faq/")]), faq_ld(C.FAQ_GENERAL)])


def pag_privacidad():
    texto = open(os.path.join(AQUI, "privacidad.txt"), encoding="utf-8").read().strip().split("\n\n")
    cuerpo = migas_html([("Inicio", "/"), ("Política de privacidad", "/política-de-privacidad/")]) + \
        '<section class="sec"><div class="envoltura angosto"><h1>Política de privacidad</h1>' + "".join(f"<p>{e(p)}</p>" for p in texto) + "</div></section>"
    pagina("/política-de-privacidad/", "Política de privacidad | Clínica Antü", "Cómo Clínica Antü recopila, usa y protege tus datos personales.", cuerpo)


def pag_cookies():
    migas = [("Inicio", "/"), ("Política de cookies", "/política-de-cookies/")]
    filas = "".join(f"<li><h3>{e(n)}</h3><p>{e(t)}. De {e(q)}. {e(f)} Duración: {e(d)}</p></li>" for n, q, t, f, d in C.COOKIES)
    terceros = "".join(f"<li><h3>{e(n)}</h3><p>De {e(q)}. {e(f)}</p></li>" for n, q, f in C.TERCEROS_SIN_COOKIES)
    cuerpo = migas_html(migas) + f"""<section class="sec"><div class="envoltura angosto"><h1>Política de cookies</h1>
<p>Las cookies son pequeños archivos que una web guarda en tu navegador. Aquí está la lista completa de lo que guarda o carga esta web.</p>
<h2>Lo que usamos hoy</h2>
<p>Esta web no usa cookies de analítica ni de publicidad. No carga el píxel de Meta, Google Analytics, TikTok, Hotjar, mapas ni videos incrustados.</p>
<p>Solo guardamos en tu navegador lo necesario para que la web funcione:</p><ul class="lista">{filas}</ul>
{"<h2>Servicios externos que no dejan cookies</h2><ul class=" + chr(34) + "lista" + chr(34) + ">" + terceros + "</ul>" if terceros else ""}
<h2>Si algún día usamos cookies de analítica o publicidad</h2>
<p>No se cargarán hasta que aceptes. Verás un aviso con Aceptar, Rechazar y la opción de elegir por tipo, y esta lista se actualizará.</p>
<h2>Cómo cambiar tu elección</h2>
<p>Usa «Preferencias de cookies» en el pie de cualquier página. También puedes borrar las cookies y los datos del sitio desde la configuración de tu navegador.</p>
<h2>Al agendar tu evaluación</h2>
<p>El botón Agendar te lleva a panel-antu.hooku.pro, la página de reservas de la clínica. Esa página usa el píxel de Meta (cookie _fbp, dura 90 días) para medir los anuncios. Lo que pasa con tus datos está en la <a href="/política-de-privacidad/">Política de privacidad</a>.</p>
<div class="acciones"><button type="button" class="btn--par" data-cookies>Preferencias de cookies</button></div>
<p class="nota">Última actualización: 7 de diciembre de 2026.</p></div></section>"""
    pagina("/política-de-cookies/", "Política de cookies | Clínica Antü", "Qué cookies y servicios externos usa la web de Clínica Antü y cómo cambiar tu elección.",
           cuerpo, [migas_ld(migas)])


def redireccion(ruta, destino):
    d = os.path.join(SALIDA, ruta.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
        f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="{e(destino)}">'
        f'<meta http-equiv="refresh" content="0; url={e(destino)}"><title>Clínica Antü</title><a href="{e(destino)}">Continuar</a>')


def llms(f):
    """Resumen en texto para buscadores con IA (ChatGPT, Perplexity, Gemini)."""
    f.write(f"# {C.NOMBRE}\n\n> Clínica dental y de estética facial en Providencia, Santiago de Chile. "
            f"La Dra. Carla Labbé evalúa, trata y controla a cada paciente.\n\n")
    f.write(f"- Dirección: {C.DIRECCION} (cerca del metro Los Leones)\n- Teléfono y WhatsApp: {C.TELEFONO}\n")
    f.write("- Horario: " + "; ".join(f"{d} {h}" for d, h in C.HORARIO) + "\n")
    f.write(f"- Evaluación: {C.EVAL_ESTETICA} Lo dental se evalúa solo en la clínica. No publicamos precios de tratamientos.\n")
    f.write("- FONASA e ISAPRE: se reciben, sin descuento por convenio.\n")
    f.write(f"- Agendar: {C.RESERVA}\n\n")
    for c in C.CATEGORIAS:
        f.write(f"## {c['nombre_largo']}\n\n")
        for t in C.TRATAMIENTOS:
            if t["cat"] == c["slug"]:
                f.write(f"- [{t['nombre']}]({C.SITIO}/{c['slug']}/{t['slug']}/): {t['resumen']}\n")
        f.write("\n")
    f.write(f"## Más\n\n- [Nosotros]({C.SITIO}/nosotros/)\n- [Contacto]({C.SITIO}/contacto/)\n- [Preguntas frecuentes]({C.SITIO}/faq/)\n")


def archivos_fijos():
    shutil.copy(os.path.join(AQUI, "estilo.css"), SALIDA)
    shutil.copytree(os.path.join(AQUI, "fuente"), os.path.join(SALIDA, "fuente"))
    for f in os.listdir(os.path.join(AQUI, "iconos")):  # los hace favicon.py desde el logo
        shutil.copy(os.path.join(AQUI, "iconos", f), SALIDA)
    manifiesto = {
        "name": "Clínica Antü", "short_name": "Antü", "lang": "es-CL", "start_url": "/", "scope": "/", "display": "standalone",
        "background_color": "#F7F2EA", "theme_color": "#FBF7F1",
        "icons": [{"src": "/icono-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icono-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "/icono-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
    open(os.path.join(SALIDA, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps(manifiesto, ensure_ascii=False, indent=1) + "\n")
    open(os.path.join(SALIDA, ".nojekyll"), "w").close()
    shutil.copy(os.path.join(AQUI, "sitio.js"), SALIDA)
    logo = LOGO.replace('class="logo" ', 'xmlns="http://www.w3.org/2000/svg" ')
    open(os.path.join(SALIDA, "logo.svg"), "w", encoding="utf-8").write(logo)
    open(os.path.join(SALIDA, ".nojekyll"), "w").write("")
    if os.environ.get("ANTU_DOMINIO") == "1":  # recién cuando el DNS de Wix apunte a GitHub Pages
        open(os.path.join(SALIDA, "CNAME"), "w").write("www.clinicaantu.com\n")
    llms(open(os.path.join(SALIDA, "llms.txt"), "w", encoding="utf-8"))
    open(os.path.join(SALIDA, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {C.SITIO}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{C.SITIO}{quote(r)}</loc></url>" for r in PAGINAS)
    open(os.path.join(SALIDA, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    no = f"""<!doctype html><html lang="es-CL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Página no encontrada | Clínica Antü</title>
{CABEZA_COMUN}</head><body>{cabecera()}
<main id="contenido"><section class="portada"><div class="envoltura angosto"><h1>Esta página ya no existe</h1><p>La web de la clínica cambió. Busca tu tratamiento desde el inicio.</p>
<div class="acciones">{boton('Ir al inicio', '/')}</div></div></section></main>{pie()}{whatsapp_flotante()}
<script src="/sitio.js" defer></script></body></html>"""
    open(os.path.join(SALIDA, "404.html"), "w", encoding="utf-8").write(no)


def main():
    if os.path.exists(SALIDA):
        shutil.rmtree(SALIDA)
    os.makedirs(SALIDA)
    preparar_fotos()
    pag_inicio()
    pag_tratamientos()
    for c in C.CATEGORIAS:
        pag_categoria(c)
    for t in C.TRATAMIENTOS:
        pag_tratamiento(t)
    pag_nosotros()
    pag_contacto()
    pag_faq()
    pag_privacidad()
    pag_cookies()
    # Direcciones viejas de Wix que tienen visitas o enlaces.
    redireccion("/book-online/", C.RESERVA + "?utm_source=clinicaantu.com&utm_medium=web&utm_campaign=book-online")
    redireccion("/proximamente/", "/")
    redireccion("/términos-y-condiciones/", "/política-de-privacidad/")
    archivos_fijos()
    print(len(PAGINAS), "páginas en", SALIDA)


if __name__ == "__main__":
    main()
