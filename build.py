#!/usr/bin/env python3
"""Builds the Reliku support site in Spanish (root) and English (/en/).

All page text lives here, one dict per language, so both versions stay in
step. Run `python3 build.py` after editing and commit the generated HTML.
Set APP_STORE_URL once the app has its App Store id.
"""
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "joamaferapps@gmail.com"
APP_STORE_URL = None  # e.g. "https://apps.apple.com/app/id0000000000"
UPDATED = {"es": "10 de diciembre de 2026", "en": "December 10, 2026"}

# Page file names per language; the language switch links each page to its twin.
PAGES = {
    "es": {"index": "index.html", "support": "soporte.html", "privacy": "privacidad.html"},
    "en": {"index": "en/index.html", "support": "en/support.html", "privacy": "en/privacy.html"},
}

T = {
    "es": {
        "lang_name": "English", "nav_support": "Soporte", "nav_privacy": "Privacidad",
        "store_soon": "Muy pronto en el App Store",
        "store_cta": "Descargar en el App Store",
        "store_note": "Gratis, con álbumes extra opcionales.",
        "footer_tag": "Cada sudoku desentierra una reliquia.",
        "contact": "Contacto",
        "index_title": "Reliku — Cada sudoku desentierra una reliquia",
        "index_desc": "Sudokus propios y un álbum de cromos con historia verificada. Para iPhone y iPad.",
        "hero_h1": "Cada sudoku desentierra una reliquia",
        "hero_lead": "Resuelve un sudoku y llévate un cromo para tu álbum: un objeto real de la historia, con sus datos comprobados y sus fuentes.",
        "cards": [("base-01", "Piedra Rosetta"), ("exp1-02", "Manuscrito Voynich"), ("base-04", "Copa de Licurgo")],
        "how_h2": "Cómo se juega",
        "how_sub": "Sin prisas, sin anuncios y sin cuentas. Juega sin conexión.",
        "steps": [
            ("Excava", "Cada sudoku es una excavación. Elige la dificultad, de Fácil a Experto, y el álbum que recibirá el cromo."),
            ("Resuelve", "Todos los sudokus son propios y están clasificados con una escalera de 14 técnicas. Si te atascas, la pista te enseña dónde mirar y por qué."),
            ("Colecciona", "Abre el relicario, pega el cromo y lee su ficha. Nunca hay repetidos: cada excavación te acerca a completar el álbum."),
        ],
        "albums_h2": "Tres álbumes",
        "albums_sub": "El Gabinete es gratis. Los otros dos se compran una vez, sin suscripciones. El sudoku y las pistas son siempre gratis.",
        "albums": [
            ("base", "Gabinete", "Gratis · 20 cromos", "Objetos que guardan secretos, de la Piedra Rosetta al Turco."),
            ("exp1", "Códigos y Enigmas", "Álbum extra · 15 cromos", "Cifrados, cuadrados latinos y escrituras por descifrar."),
            ("exp2", "Mitos y Leyendas", "Álbum extra · 15 cromos", "Lo que cuentan los mitos y lo que dicen las pruebas."),
        ],
        "facts_h2": "Historia que puedes comprobar",
        "facts": [
            ("Hechos, no adornos", "Cada ficha separa lo que es un hecho de lo que es hipótesis o leyenda. Las de «Mito vs. realidad» cuentan qué dice el mito y qué dicen las pruebas."),
            ("Con fuentes", "Cada cromo enlaza las fuentes de sus datos para que puedas leer más y comprobarlo por tu cuenta."),
            ("Rarezas", "Común, Rara, Épica y Legendaria. Las raras tardan más en salir, pero completar un álbum siempre lleva tantas excavaciones como cromos tiene."),
            ("Pistas que enseñan", "Cada pista va en tres toques: dónde mirar, qué técnica usar y, por último, aplicarla. Marcar errores no gasta pistas."),
        ],
        "rarities": ["Común", "Rara", "Épica", "Legendaria"],
        # Support
        "support_title": "Soporte — Reliku",
        "support_h1": "Soporte",
        "support_lead": "Respuestas rápidas. Si no encuentras la tuya, escríbenos.",
        "faq": [
            ("He comprado un álbum y no aparece",
             "Abre Ajustes en la app y toca «Restaurar compras». Usa la misma cuenta de Apple con la que compraste. Si la compra está esperando aprobación (por ejemplo, de En familia), el álbum aparecerá en cuanto se apruebe."),
            ("¿Puedo compartir los álbumes con mi familia?",
             "Sí. Los álbumes extra admiten «Compartir en familia»: los miembros de tu grupo familiar pueden restaurarlos desde Ajustes."),
            ("¿Dónde se guarda mi progreso?",
             "En tu dispositivo. Reliku no tiene cuentas ni servidores. Tus cromos viajan con la copia de seguridad del iPhone o iPad (en iCloud o en el ordenador) y al pasar los datos a un dispositivo nuevo. Si borras la app sin copia de seguridad, se pierden los cromos; las compras se recuperan con «Restaurar compras»."),
            ("¿Se repiten los cromos?",
             "Nunca. Cada excavación trae un cromo que aún no tienes del álbum elegido. Cuando un álbum está completo, elige otro en Inicio, en «Para el álbum»."),
            ("¿Qué pasa si abandono una excavación?",
             "Nada. El cromo se sortea al terminar, así que abandonar no cuesta nada. Solo puedes tener una excavación a medias."),
            ("¿Cómo funcionan las pistas?",
             "Cada sudoku trae unas pistas según el nivel: 1 en Fácil, 2 en Medio y 3 en Difícil y Experto. Cada pista va en tres toques: primero señala dónde mirar, luego qué técnica usar y por último la aplica. Marcar los números equivocados no gasta ninguna."),
            ("¿Cómo cambio el idioma?",
             "Reliku está en español e inglés y sigue el idioma de tu dispositivo. Para cambiarlo solo en Reliku, abre Ajustes en la app y toca «Idioma»."),
            ("¿Cómo empiezo de cero?",
             "En Ajustes, «Reiniciar progreso» borra tus cromos y la excavación a medias. No se puede deshacer. Tus compras se mantienen."),
            ("He encontrado un error en una ficha",
             "Gracias por avisar. Escríbenos con el nombre del cromo, el dato y, si puedes, una fuente. Revisamos cada aviso."),
        ],
        "contact_h2": "¿Sigues con dudas?",
        "contact_p": "Escríbenos a",
        "contact_p2": "Contesta una persona, normalmente en uno o dos días.",
        # Privacy
        "privacy_title": "Política de privacidad — Reliku",
        "privacy_h1": "Política de privacidad",
        "privacy_lead": "Sin anuncios. Sin analítica. Sin rastreo.",
        "updated": "Última actualización",
    },
    "en": {
        "lang_name": "Español", "nav_support": "Support", "nav_privacy": "Privacy",
        "store_soon": "Coming soon to the App Store",
        "store_cta": "Download on the App Store",
        "store_note": "Free, with optional extra albums.",
        "footer_tag": "Every sudoku unearths a relic.",
        "contact": "Contact",
        "index_title": "Reliku — Every sudoku unearths a relic",
        "index_desc": "Original sudokus and a card album of fact-checked history. For iPhone and iPad.",
        "hero_h1": "Every sudoku unearths a relic",
        "hero_lead": "Solve a sudoku and take home a card for your album: a real object from history, with its facts checked and its sources linked.",
        "cards": [("base-01", "Rosetta Stone"), ("exp1-02", "Voynich Manuscript"), ("base-04", "Lycurgus Cup")],
        "how_h2": "How it works",
        "how_sub": "No rush, no ads, no accounts. Plays offline.",
        "steps": [
            ("Dig", "Every sudoku is a dig. Pick a difficulty, from Easy to Expert, and the album that will get the card."),
            ("Solve", "Every sudoku is our own, graded with a ladder of 14 techniques. If you get stuck, a hint shows you where to look and why."),
            ("Collect", "Open the reliquary, stick the card in and read about it. There are never duplicates: every dig brings you closer to a full album."),
        ],
        "albums_h2": "Three albums",
        "albums_sub": "The Cabinet is free. The other two are one-time purchases, no subscriptions. Sudoku and hints are always free.",
        "albums": [
            ("base", "Cabinet", "Free · 20 cards", "Objects that keep secrets, from the Rosetta Stone to the Turk."),
            ("exp1", "Codes & Enigmas", "Extra album · 15 cards", "Ciphers, Latin squares and scripts still to be deciphered."),
            ("exp2", "Myths & Legends", "Extra album · 15 cards", "What the myths say, and what the evidence says."),
        ],
        "facts_h2": "History you can check",
        "facts": [
            ("Facts, not flourishes", "Every card separates fact from hypothesis or legend. “Myth vs. reality” cards set the myth beside the evidence."),
            ("With sources", "Every card links the sources of its facts, so you can read more and check for yourself."),
            ("Rarities", "Common, Rare, Epic and Legendary. Rare cards take longer to turn up, but completing an album always takes as many digs as it has cards."),
            ("Hints that teach", "Each hint comes in three taps: where to look, which technique to use, and finally applying it. Showing mistakes uses no hints."),
        ],
        "rarities": ["Common", "Rare", "Epic", "Legendary"],
        "support_title": "Support — Reliku",
        "support_h1": "Support",
        "support_lead": "Quick answers. If yours isn't here, write to us.",
        "faq": [
            ("I bought an album and it isn't showing",
             "Open Settings in the app and tap “Restore purchases”. Use the same Apple Account you bought it with. If the purchase is waiting for approval (for example, through Family Sharing), the album will appear as soon as it's approved."),
            ("Can I share albums with my family?",
             "Yes. The extra albums support Family Sharing: members of your family group can restore them from Settings."),
            ("Where is my progress saved?",
             "On your device. Reliku has no accounts and no servers. Your cards travel with your iPhone or iPad backup (in iCloud or on your computer) and when you move your data to a new device. If you delete the app without a backup, your cards are lost; purchases come back with “Restore purchases”."),
            ("Do cards repeat?",
             "Never. Every dig brings a card you don't have yet from the album you chose. When an album is complete, pick another one on Home, under “For the album”."),
            ("What happens if I abandon a dig?",
             "Nothing. The card is drawn when you finish, so abandoning costs nothing. You can only have one unfinished dig."),
            ("How do hints work?",
             "Each sudoku comes with hints by level: 1 on Easy, 2 on Medium and 3 on Hard and Expert. Each hint comes in three taps: first it shows where to look, then which technique to use, and finally it applies it. Showing wrong numbers uses none."),
            ("How do I change the language?",
             "Reliku is in English and Spanish and follows your device's language. To change it for Reliku only, open Settings in the app and tap “Language”."),
            ("How do I start over?",
             "In Settings, “Reset progress” erases your cards and any unfinished dig. It can't be undone. Your purchases stay."),
            ("I found a mistake on a card",
             "Thank you for telling us. Write with the card's name, the fact and, if you can, a source. We review every report."),
        ],
        "contact_h2": "Still need help?",
        "contact_p": "Write to us at",
        "contact_p2": "A person answers, usually within a day or two.",
        "privacy_title": "Privacy Policy — Reliku",
        "privacy_h1": "Privacy Policy",
        "privacy_lead": "No ads. No analytics. No tracking.",
        "updated": "Last updated",
    },
}

PRIVACY = {
    "es": f"""
<p class="summary">Reliku no muestra anuncios, no usa analítica ni rastreo y no tiene servidores propios. Tu progreso se queda en tu dispositivo. Solo salen datos para comprobar tus compras con RevenueCat y, si llegaste desde un anuncio del App Store, para saber qué campaña te trajo.</p>
<h2>Resumen</h2>
<p>Reliku es un juego de sudoku con un álbum de cromos. No tiene cuentas, ni registro, ni servidores propios. Esta política explica qué datos guarda la app en tu dispositivo y qué datos, muy pocos, salen de él.</p>
<h2>Lo que no recogemos</h2>
<ul>
<li>Tu nombre, correo electrónico o teléfono.</li>
<li>Tu ubicación.</li>
<li>Analítica de uso, rastreo de comportamiento o informes de fallos.</li>
<li>El identificador de publicidad del dispositivo (la app no muestra anuncios ni pide permiso de rastreo).</li>
<li>Contactos, fotos, archivos, mensajes o calendario.</li>
</ul>
<p>No vendemos ni cedemos datos a nadie.</p>
<h2>Lo que se guarda en tu dispositivo</h2>
<p>Tus cromos, el álbum elegido y la excavación a medias se guardan en los archivos de la app, en tu dispositivo. Se incluyen en la copia de seguridad del iPhone o iPad si la tienes activada, que gestiona Apple. Además, la app guarda en el llavero (Keychain) una marca que indica que ya viste la introducción, para no volver a mostrártela si reinstalas la app. Nada de esto se envía a nosotros.</p>
<h2>Compras dentro de la app</h2>
<p>Para comprobar qué álbumes tienes, la app usa RevenueCat, un servicio que gestiona compras dentro de apps. Cuando la app comprueba tus compras, o cuando compras o restauras un álbum, envía a RevenueCat:</p>
<ul>
<li>Un identificador aleatorio creado por la app en tu dispositivo. No es tu nombre, ni tu correo, ni tu cuenta de Apple, ni el identificador de publicidad, y no tenemos forma de relacionarlo contigo.</li>
<li>Los datos de la compra que facilita el App Store: qué producto, cuándo, el precio y la moneda, y el país de tu cuenta del App Store.</li>
<li>Desde qué pantalla abriste la compra (por ejemplo, la página de un álbum), para saber qué parte de la app lleva a ella.</li>
<li>Datos técnicos básicos necesarios para responder, como la versión de la app, la versión de iOS y el idioma del dispositivo.</li>
</ul>
<p>Solo se usan para confirmar la compra y desbloquear el álbum, y para ver totales, como cuántas personas lo han comprado. No se usan para publicidad ni para seguirte en otras apps o webs. RevenueCat trata estos datos según su <a href="https://www.revenuecat.com/privacy">política de privacidad</a>.</p>
<p><strong>Atribución de Apple Ads.</strong> Si instalaste Reliku después de tocar un anuncio en el App Store, Apple puede decirnos qué campaña y qué búsqueda llevaron a la descarga. La app pide a Apple un código de un solo uso mediante el sistema AdServices de Apple y se lo pasa a RevenueCat, que lo usa para obtener esa información de Apple. Solo la usamos para saber qué anuncios llevan a descargas y compras. No usa el identificador de publicidad, no se combina con datos de otras empresas y no sirve para rastrearte, por eso iOS no pide permiso de rastreo. Si no llegaste desde un anuncio, no hay nada que registrar.</p>
<h2>Servicios de Apple</h2>
<p>Las compras, «Compartir en familia» y la petición de valoración de la app los gestiona Apple con sus propios sistemas y según su política de privacidad. No recibimos tu cuenta de Apple ni tus datos de pago.</p>
<h2>Enlaces a fuentes</h2>
<p>Las fichas enlazan fuentes externas (museos, bibliotecas, artículos). Al tocar un enlace se abre esa web en tu navegador, y esa web tiene su propia política de privacidad. La app no envía nada a esas webs por su cuenta.</p>
<h2>Borrar tus datos</h2>
<ul>
<li><strong>Progreso.</strong> En Ajustes, «Reiniciar progreso» borra tus cromos y la excavación a medias. Desinstalar la app también los borra del dispositivo.</li>
<li><strong>Marca de la introducción.</strong> Queda en el llavero del dispositivo al desinstalar la app. Se borra al restablecer el dispositivo.</li>
<li><strong>Compras.</strong> Apple conserva el registro de tus compras por sus obligaciones de facturación, impuestos y reembolsos; nosotros no podemos borrarlo. RevenueCat también conserva un registro de la compra con el identificador aleatorio, que no está vinculado a ti.</li>
</ul>
<p>Si necesitas ayuda con cualquiera de estos pasos, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Sin conexión</h2>
<p>Reliku se juega sin conexión. Con conexión, solo se comunica con el App Store y con RevenueCat para comprobar compras (y, la primera vez, para el código de Apple Ads). Sin conexión, la app recuerda los álbumes que tienes.</p>
<h2>Menores</h2>
<p>Reliku es un juego para todos los públicos y no recoge a sabiendas datos personales de menores.</p>
<h2>Cambios en esta política</h2>
<p>Si cambiamos cómo tratamos los datos, actualizaremos esta página y la fecha de arriba.</p>
<h2>Contacto</h2>
<p>Para cualquier pregunta sobre esta política: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""",
    "en": f"""
<p class="summary">Reliku shows no ads, uses no analytics or tracking and runs no servers of its own. Your progress stays on your device. The only data that leaves it is used to check your purchases with RevenueCat and, if you came from an App Store ad, to see which campaign brought you.</p>
<h2>Overview</h2>
<p>Reliku is a sudoku game with a card album. It has no accounts, no sign-up and no servers of its own. This policy explains what the app keeps on your device and the little data that leaves it.</p>
<h2>What we don't collect</h2>
<ul>
<li>Your name, email address or phone number.</li>
<li>Your location.</li>
<li>Usage analytics, behavioural tracking or crash reports.</li>
<li>Your device's advertising identifier (the app shows no ads and never asks for tracking permission).</li>
<li>Contacts, photos, files, messages or calendar data.</li>
</ul>
<p>We don't sell or share data with anyone.</p>
<h2>What stays on your device</h2>
<p>Your cards, your chosen album and any unfinished dig are saved in the app's files on your device. They're included in your iPhone or iPad backup if you have it on, which Apple manages. The app also keeps a mark in the Keychain saying you've seen the intro, so it isn't shown again if you reinstall. None of this is sent to us.</p>
<h2>In-app purchases</h2>
<p>To check which albums you own, the app uses RevenueCat, a service that manages in-app purchases. When the app checks your purchases, or when you buy or restore an album, it sends RevenueCat:</p>
<ul>
<li>A random ID created by the app on your device. It isn't your name, email, Apple Account or advertising identifier, and we have no way to connect it to you.</li>
<li>The purchase details the App Store provides: which product, when, the price and currency, and the country of your App Store account.</li>
<li>Which screen you started the purchase from (for example, an album's page), so we can see which part of the app leads to it.</li>
<li>Basic technical details needed to answer, such as the app version, the iOS version and the device's language.</li>
</ul>
<p>This is used only to confirm the purchase and unlock the album, and to show us totals such as how many people bought it. It isn't used for advertising or to track you across other apps or websites. RevenueCat handles this data under its <a href="https://www.revenuecat.com/privacy">privacy policy</a>.</p>
<p><strong>Apple Ads attribution.</strong> If you installed Reliku after tapping an ad on the App Store, Apple can tell us which campaign and search led to the install. The app asks Apple for a one-time token through Apple's AdServices framework and passes it to RevenueCat, which uses it to get that information from Apple. We use it only to see which ads lead to downloads and purchases. It doesn't use your advertising identifier, isn't combined with data from other companies and isn't used to track you, which is why iOS doesn't ask for tracking permission. If you didn't come from an ad, there's nothing to record.</p>
<h2>Apple services</h2>
<p>Purchases, Family Sharing and the request to rate the app are handled by Apple, with its own systems and under its own privacy policy. We never receive your Apple Account or payment details.</p>
<h2>Links to sources</h2>
<p>Cards link to outside sources (museums, libraries, articles). Tapping a link opens that website in your browser, under that website's own privacy policy. The app sends nothing to those websites on its own.</p>
<h2>Deleting your data</h2>
<ul>
<li><strong>Progress.</strong> In Settings, “Reset progress” erases your cards and any unfinished dig. Uninstalling the app also removes them from the device.</li>
<li><strong>Intro mark.</strong> It stays in the device's Keychain when you uninstall the app, and is removed when the device is reset.</li>
<li><strong>Purchases.</strong> Apple keeps records of your purchases for its billing, tax and refund obligations; we can't delete them. RevenueCat also keeps a record of the purchase under the random ID, which isn't linked to you.</li>
</ul>
<p>If you'd like help with any of these steps, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Offline</h2>
<p>Reliku plays offline. When online, it only talks to the App Store and to RevenueCat to check purchases (and, the first time, for the Apple Ads token). Offline, the app remembers which albums you own.</p>
<h2>Children</h2>
<p>Reliku is a game for all ages and doesn't knowingly collect personal information from children.</p>
<h2>Changes to this policy</h2>
<p>If we change how we handle data, we'll update this page and the date above.</p>
<h2>Contact</h2>
<p>For any question about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
""",
}

RARITY_VARS = ["common", "rare", "epic", "legendary"]


def rel(frm: str, to: str) -> str:
    """Relative link from page `frm` to path `to` (both relative to ROOT)."""
    depth = frm.count("/")
    return "../" * depth + to


def head(lang, page, title, desc):
    p = PAGES[lang][page]
    other = "en" if lang == "es" else "es"
    alt = "".join(
        f'<link rel="alternate" hreflang="{l}" href="https://joamafer.github.io/reliku-support/{PAGES[l][page]}">'
        for l in ("es", "en"))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://joamafer.github.io/reliku-support/images/app-icon-1024.png">
{alt}
<link rel="icon" href="{rel(p, 'images/app-icon.png')}" type="image/png">
<link rel="stylesheet" href="{rel(p, 'css/site.css')}">
</head>
<body>
<nav><div class="wrap">
<a class="brand" href="{rel(p, PAGES[lang]['index'])}"><img src="{rel(p, 'images/app-icon.png')}" alt="">Reliku</a>
<div class="links">
<a href="{rel(p, PAGES[lang]['support'])}">{T[lang]['nav_support']}</a>
<a href="{rel(p, PAGES[lang]['privacy'])}">{T[lang]['nav_privacy']}</a>
<a class="lang" href="{rel(p, PAGES[other][page])}" hreflang="{other}" lang="{other}">{T[lang]['lang_name']}</a>
</div>
</div></nav>
"""


def foot(lang, page):
    p = PAGES[lang][page]
    t = T[lang]
    return f"""<footer><div class="wrap">
<span>© 2026 joamafer · {t['footer_tag']}</span>
<span class="spacer"></span>
<a href="{rel(p, PAGES[lang]['support'])}">{t['nav_support']}</a>
<a href="{rel(p, PAGES[lang]['privacy'])}">{t['nav_privacy']}</a>
<a href="mailto:{EMAIL}">{t['contact']}</a>
</div></footer>
</body>
</html>
"""


def store_button(lang):
    t = T[lang]
    if APP_STORE_URL:
        return f'<a class="btn" href="{APP_STORE_URL}">{t["store_cta"]}</a><span class="note">{t["store_note"]}</span>'
    return f'<span class="btn" aria-disabled="true">{t["store_soon"]}</span><span class="note">{t["store_note"]}</span>'


def index(lang):
    t, page = T[lang], "index"
    p = PAGES[lang][page]
    cards = "".join(
        f'<div class="card c{i + 1}"><img src="{rel(p, f"images/cards/{cid}.png")}" alt="{name}" width="400" height="400"><span>{name}</span></div>'
        for i, (cid, name) in enumerate(t["cards"]))
    steps = "".join(
        f'<div class="inked"><span class="num">{i + 1}</span><h3>{h}</h3><p>{b}</p></div>'
        for i, (h, b) in enumerate(t["steps"]))
    albums = "".join(
        f'<div class="album {k}"><h3>{n}</h3><span class="tag">{tag}</span><p>{line}</p></div>'
        for k, n, tag, line in t["albums"])
    facts = "".join(
        f'<div class="inked{" narration" if i == 0 else ""}"><h3>{h}</h3><p>{b}</p>'
        + (('<div class="rarity">' + "".join(
            f'<span><i style="background:var(--{v})"></i>{r}</span>' for v, r in zip(RARITY_VARS, t["rarities"]))
            + "</div>") if i == 2 else "")
        + "</div>"
        for i, (h, b) in enumerate(t["facts"]))
    body = f"""<header class="hero"><div class="wrap">
<div>
<h1>{t['hero_h1']}</h1>
<p class="lead">{t['hero_lead']}</p>
<div class="cta">{store_button(lang)}</div>
</div>
<div class="stack" aria-hidden="true">{cards}</div>
</div></header>
<section><div class="wrap">
<h2>{t['how_h2']}</h2><p class="sub">{t['how_sub']}</p>
<div class="steps">{steps}</div>
</div></section>
<section><div class="wrap">
<h2>{t['albums_h2']}</h2><p class="sub">{t['albums_sub']}</p>
<div class="albums">{albums}</div>
</div></section>
<section><div class="wrap">
<h2>{t['facts_h2']}</h2>
<div class="facts">{facts}</div>
</div></section>
"""
    return head(lang, page, t["index_title"], t["index_desc"]) + body + foot(lang, page)


def support(lang):
    t, page = T[lang], "support"
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    body = f"""<header class="page-head"><div class="wrap">
<h1>{t['support_h1']}</h1><p>{t['support_lead']}</p>
</div></header>
<main class="doc"><div class="wrap"><div class="inked">
{faq}
<h2>{t['contact_h2']}</h2>
<p>{t['contact_p']} <a href="mailto:{EMAIL}">{EMAIL}</a>. {t['contact_p2']}</p>
</div></div></main>
"""
    return head(lang, page, t["support_title"], t["support_lead"]) + body + foot(lang, page)


def privacy(lang):
    t, page = T[lang], "privacy"
    body = f"""<header class="page-head"><div class="wrap">
<h1>{t['privacy_h1']}</h1><p>{t['privacy_lead']}</p>
</div></header>
<main class="doc"><div class="wrap"><div class="inked">
<p class="meta">{t['updated']}: {UPDATED[lang]}</p>
{PRIVACY[lang]}
</div></div></main>
"""
    return head(lang, page, t["privacy_title"], t["privacy_lead"]) + body + foot(lang, page)


if __name__ == "__main__":
    for lang in ("es", "en"):
        for page, make in (("index", index), ("support", support), ("privacy", privacy)):
            out = ROOT / PAGES[lang][page]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(make(lang), encoding="utf-8")
            print(out.relative_to(ROOT))
