"""Genera la web estática de TESLE y copia su material original sin modificarlo."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json, shutil

RAIZ=Path(__file__).parent
URL_SITIO="https://asbitpy.github.io/Tesle_web/"
DESCARGAS=Path.home()/"Downloads"
ARCHIVOS={
"logo-original.jpeg":"WhatsApp Image 2026-11-30 at 12.08.41 AM.jpeg",
"instalacion.jpeg":"WhatsApp Image 2026-11-29 at 10.48.13 PM (2).jpeg",
"cassette.jpeg":"WhatsApp Image 2026-11-29 at 10.48.13 PM.jpeg",
"herramientas.jpeg":"WhatsApp Image 2026-11-29 at 11.28.42 PM.jpeg",
"canalizaciones.jpeg":"WhatsApp Image 2026-11-29 at 11.48.56 PM.jpeg",
"tablero-principal.jpeg":"WhatsApp Image 2026-11-29 at 11.48.57 PM.jpeg",
"tablero-domiciliario.jpeg":"WhatsApp Image 2026-11-29 at 11.54.21 PM.jpeg",
"video-1.mp4":"WhatsApp Video 2026-11-30 at 3.49.43 PM.mp4",
"video-2.mp4":"WhatsApp Video 2026-11-30 at 3.50.01 PM.mp4",
"video-3.mp4":"WhatsApp Video 2026-11-30 at 3.50.01 PM (1).mp4",
"video-4.mp4":"WhatsApp Video 2026-11-30 at 3.50.02 PM.mp4",
}
for destino,origen in ARCHIVOS.items():
    carpeta=RAIZ/"assets"
    carpeta.mkdir(parents=True,exist_ok=True)
    if (DESCARGAS/origen).is_file():
        shutil.copy2(DESCARGAS/origen,carpeta/destino)
    elif not (carpeta/destino).is_file():
        raise FileNotFoundError(f"Falta el material original: {origen}")

TRAZOS={
"whatsapp":'<path d="M20.3 3.7A11 11 0 0 0 3 17L1.5 22.5 7.1 21A11 11 0 0 0 20.3 3.7Z"/><path d="M8 7c.6-.3 1.2 1.8 1.2 2.1 0 .4-.7.9-.7 1.2.8 1.7 1.9 2.8 3.6 3.6.3 0 .9-.8 1.3-.8.3 0 2.3.9 2.3 1.4 0 1.5-1.5 2-2.4 1.9-3.3-.5-6.3-3.5-6.9-6.8-.1-1 .3-2.2 1.6-2.6Z"/>',
"telefono":'<path d="M4 3h4l2 5-3 2a16 16 0 0 0 7 7l2-3 5 2v4c0 1-1 2-2 2C10 21 3 14 2 5c0-1 1-2 2-2Z"/>',
"instagram":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8"/>',
"menu":'<path d="M3 6h18M3 12h18M3 18h18"/>',
"ubicacion":'<path d="M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 0 1 14 0Z"/><circle cx="12" cy="10" r="2.5"/>'
}
def icono(nombre):
    return '<svg class="icono" viewBox="0 0 24 24" aria-hidden="true">'+TRAZOS[nombre]+'</svg>'
def whatsapp(texto="Hola, TESLE. Quiero consultar por un servicio a domicilio."):
    return "https://wa.me/595987612758?text="+quote(texto)
def boton_wa(texto="Consultar por WhatsApp",mensaje=None,clase="boton boton-cian"):
    return f'<a class="{clase}" href="{whatsapp(mensaje) if mensaje else whatsapp()}" target="_blank" rel="noopener">{icono("whatsapp")}{texto}</a>'
def logo(base):
    # El viewBox presenta el logo original: no se redibuja ni modifica su archivo.
    return f'<svg viewBox="55 727 610 133" role="img" aria-label="TESLE · Electricidad y Refrigeración"><image href="{base}assets/logo-original.jpeg" width="720" height="1600"/></svg>'
def boton_llamar(clase="boton boton-borde"):
    return f'<a class="{clase}" href="tel:+595987612758">{icono("telefono")}Llamar</a>'

def cabecera(base,actual):
    enlaces=[("aire-acondicionado","Aire acondicionado"),("electricidad","Electricidad"),("trabajos","Trabajos")]
    menu="".join(f'<a href="{base}{ruta}/index.html" '+('aria-current="page"' if actual==ruta else '')+f'>{nombre}</a>' for ruta,nombre in enlaces)
    return f'''<a class="saltar" href="#contenido">Saltar al contenido</a><header class="cabecera"><div class="contenedor nav"><a class="marca" href="{base}index.html" aria-label="TESLE, inicio">{logo(base)}</a><button class="menu-movil" data-menu aria-controls="navegacion" aria-expanded="false">{icono("menu")}<span class="sr">Abrir menú</span></button><nav class="enlaces-nav" id="navegacion" aria-label="Navegación principal">{menu}{boton_llamar()}{boton_wa("WhatsApp",clase="boton boton-borde")}</nav></div></header>'''
SERVICIOS_AIRE=[
"Servicio de refrigerante para aire acondicionado",
"Instalación de aire acondicionado",
"Mantenimiento y reparación de aire acondicionado",
"Instalación de sistemas inverter",
]
SERVICIOS_ELECTRICIDAD=[
"Instalación de tomas monofásicas y trifásicas",
"Reparación de tableros principales y seccionales",
"Bandejas para canalizaciones eléctricas",
"Instalación de iluminación",
"Instalación de tomacorrientes y puntos eléctricos",
"Instalación de fibra óptica",
"Reparación de circuitos eléctricos",
]
def formulario_contacto():
    ciudades="".join(f'<option>{escape(c)}</option>' for c in CIUDADES)
    servicios='<optgroup label="Refrigeración y aire acondicionado">'+"".join(f'<option>{escape(x)}</option>' for x in SERVICIOS_AIRE)+'</optgroup>'
    servicios+='<optgroup label="Electricidad">'+"".join(f'<option>{escape(x)}</option>' for x in SERVICIOS_ELECTRICIDAD)+'</optgroup><option>Otra consulta</option>'
    return f'''<section class="contacto-final oscuro" id="contacto" aria-labelledby="titulo-contacto"><div class="contenedor contacto-grid"><div><p class="ceja">Hablemos de tu próximo servicio</p><h2 id="titulo-contacto">Contanos qué<br>necesitás resolver.</h2><p>Atención a domicilio en todo el Departamento Central.</p><p>Completá los datos y abrí tu consulta en WhatsApp. Podés revisar el mensaje antes de enviarlo.</p>{boton_llamar()}<a class="telefono-contacto" href="tel:+595987612758">0987 612 758</a></div><form class="formulario-whatsapp" data-form-contacto action="https://wa.me/595987612758" method="get" target="_blank" rel="noopener noreferrer" accept-charset="UTF-8"><input type="hidden" name="text" data-texto-whatsapp value="Hola, TESLE. Quiero consultar por un servicio a domicilio."><div class="formulario-fila"><div class="campo"><label for="contacto-nombre">Tu nombre <span>(opcional)</span></label><input id="contacto-nombre" data-nombre type="text" maxlength="80" autocomplete="given-name" placeholder="¿Cómo te llamás?"></div><div class="campo"><label for="contacto-ciudad">Tu ciudad</label><select id="contacto-ciudad" data-ciudad required><option value="">Elegí tu ciudad</option>{ciudades}</select></div></div><div class="campo"><label for="contacto-servicio">Servicio que necesitás</label><select id="contacto-servicio" data-servicio required><option value="">Elegí un servicio</option>{servicios}</select></div><div class="campo"><label for="contacto-mensaje">Contanos un poco más <span>(opcional)</span></label><textarea id="contacto-mensaje" data-mensaje rows="4" maxlength="1500" placeholder="Describí el trabajo o la falla. Si es un aire, podés indicar la marca y el modelo."></textarea></div><button class="boton boton-cian" type="submit">{icono("whatsapp")}Enviar consulta por WhatsApp</button><p class="nota-formulario">El envío se completa desde tu WhatsApp. Este formulario no guarda tus datos.</p><noscript><p>Para incluir todos los detalles, escribinos directamente al <a href="{whatsapp()}">0987 612 758</a>.</p></noscript></form></div></section>'''

def pie(base):
    return f'''{formulario_contacto()}
<footer class="pie"><div class="contenedor"><div class="pie-superior"><a class="marca" href="{base}index.html" aria-label="TESLE, volver al inicio">{logo(base)}</a><div class="pie-enlaces"><a href="tel:+595987612758">{icono("telefono")}0987 612 758</a><a href="https://www.instagram.com/tesle_py/" target="_blank" rel="noopener">{icono("instagram")}@tesle_py</a><a href="https://www.facebook.com/share/1EwdBAQC6B/" target="_blank" rel="noopener">Facebook</a><a href="https://g.page/r/CSt52ycujh4lEBM/review" target="_blank" rel="noopener">Dejá una reseña en Google</a></div></div><div class="pie-inferior"><span>TESLE · Electricidad y Refrigeración</span><span>Web creada por <strong>Lapso</strong></span></div></div></footer>
<a class="flotante flotante-llamar" href="tel:+595987612758" aria-label="Llamar directamente a TESLE">{icono("telefono")}</a>
<a class="flotante" href="{whatsapp()}" target="_blank" rel="noopener" aria-label="Consultar a TESLE por WhatsApp">{icono("whatsapp")}</a>
<dialog class="modal" id="visor-foto" aria-labelledby="titulo-visor"><div class="modal-barra"><h2 id="titulo-visor">Trabajo de TESLE</h2><button class="cerrar-modal" data-cerrar aria-label="Cerrar fotografía">×</button></div><img alt=""><p></p></dialog>'''

FOTOS=[
("instalacion.jpeg","Instalación de aire acondicionado","Equipo split colocado durante una obra.","aire","foto-split"),
("cassette.jpeg","Intervención en equipo cassette","Aire acondicionado de techo durante una intervención técnica.","aire","foto-cassette"),
("tablero-principal.jpeg","Tablero eléctrico","Detalle del tablero y sus conexiones.","electricidad","foto-tablero"),
("tablero-domiciliario.jpeg","Tablero domiciliario","Instalación eléctrica en vivienda.","electricidad","foto-tablero"),
("canalizaciones.jpeg","Canalizaciones eléctricas","Caños y canalizaciones durante el trabajo.","electricidad","foto-tablero"),
("herramientas.jpeg","Herramientas en obra","Parte de las herramientas que utilizamos en nuestros trabajos.","equipo","foto-herramientas"),
]
def foto(base,registro):
    archivo,titulo,detalle,categoria,clase=registro
    return f'''<figure class="trabajo" data-categoria="{categoria}"><button class="ampliar" type="button" data-ampliar="{base}assets/{archivo}" data-titulo="{escape(titulo)}" data-detalle="{escape(detalle)}" aria-label="Ampliar: {escape(titulo)}"><img class="{clase}" src="{base}assets/{archivo}" alt="{escape(detalle)}" width="1086" height="1448" loading="lazy" decoding="async"><span class="etiqueta-foto">Ampliar foto</span></button><figcaption>{titulo}<span>{detalle}</span></figcaption></figure>'''
CIUDADES=["Areguá","Capiatá","Fernando de la Mora","Guarambaré","Itá","Itauguá","J. Augusto Saldívar","Lambaré","Limpio","Luque","Mariano Roque Alonso","Nueva Italia","Ñemby","San Antonio","San Lorenzo","Villa Elisa","Villeta","Ypacaraí","Ypané"]
def catalogo_servicios():
    lista_aire="".join(f"<li>{escape(x)}</li>" for x in SERVICIOS_AIRE)
    lista_electricidad="".join(f"<li>{escape(x)}</li>" for x in SERVICIOS_ELECTRICIDAD)
    return f'''<section class="seccion catalogo" id="servicios" aria-labelledby="titulo-servicios"><div class="contenedor"><div class="encabezado-seccion"><div><p class="ceja">Todos nuestros servicios</p><h2 id="titulo-servicios">Lo que podemos hacer<br>por tu casa o negocio.</h2></div><p>Refrigeración y electricidad a domicilio en el Departamento Central.</p></div><div class="areas-servicios"><article class="area-servicio" id="refrigeracion"><h3>Refrigeración y<br>aire acondicionado.</h3><ul class="lista">{lista_aire}</ul><a class="texto-enlace" href="aire-acondicionado/index.html">Conocé los servicios de aire</a></article><article class="area-servicio" id="electricidad"><h3>Electricidad.</h3><ul class="lista">{lista_electricidad}</ul><a class="texto-enlace" href="electricidad/index.html">Conocé los servicios eléctricos</a></article></div><div class="catalogo-contacto"><p>¿Necesitás coordinar un trabajo?</p><a class="boton" href="#contacto">Contanos qué necesitás</a></div></div></section>'''

def videos_trabajo(base):
    return '<div class="rejilla-videos">'+"".join(f'<figure class="video-trabajo"><video controls playsinline preload="none" data-video aria-label="Video original de trabajo de TESLE {i}"><source src="{base}assets/video-{i}.mp4" type="video/mp4">Tu navegador no permite reproducir este video. <a href="{base}assets/video-{i}.mp4">Abrir video</a></video><figcaption>Trabajo de TESLE · Video {i}</figcaption></figure>' for i in range(1,5))+'</div>'

def trabajos_inicio():
    return f'''<section class="seccion clara trabajos-inicio" id="trabajos"><div class="contenedor"><div class="encabezado-seccion"><div><p class="ceja">Fotos, videos y herramientas en obra</p><h2>Trabajos reales.<br>Así trabaja TESLE.</h2></div><a class="texto-enlace" href="trabajos/index.html">Explorar todos los trabajos</a></div><div class="galeria galeria-inicio">{"".join(foto("",f) for f in FOTOS)}</div><div class="encabezado-videos" id="videos"><div><p class="ceja">También en video</p><h3>El trabajo, en movimiento.</h3></div><p>Tocá reproducir para ver el material original de nuestros trabajos.</p></div>{videos_trabajo("")}</div></section>'''

def inicio():
    return f'''<section class="hero oscuro"><div class="contenedor"><div class="hero-grid"><div class="hero-copy"><p class="ceja">Servicio técnico a domicilio</p><h1>Aire acondicionado.<br>Electricidad.<br>A domicilio.</h1><p class="descripcion">Instalación, mantenimiento y reparación para tu casa o negocio en todo el Departamento Central.</p><div class="acciones">{boton_wa()}{boton_llamar()}<a class="texto-enlace" href="#trabajos">Ver trabajos</a></div></div><figure class="hero-foto"><img src="assets/cassette.jpeg" alt="Equipo de aire acondicionado tipo cassette abierto durante una intervención de TESLE." width="1086" height="1448" fetchpriority="high" decoding="async"><figcaption>Trabajo de TESLE</figcaption></figure></div><p class="linea-servicios">Instalación · Mantenimiento · Reparación</p></div></section>
{catalogo_servicios()}
{trabajos_inicio()}'''

def hero_pagina(base,ceja,titulo,descripcion):
    return f'''<section class="pagina-hero oscuro"><div class="contenedor"><p class="miga"><a href="{base}index.html">Inicio</a> / {ceja}</p><p class="ceja">{ceja}</p><h1>{titulo}</h1><p>{descripcion}</p>{boton_wa()}</div></section>'''
def renglon(titulo,descripcion,consulta):
    return f'<article class="renglon"><h3>{titulo}</h3><p>{descripcion}</p><a class="texto-enlace" href="{whatsapp(consulta)}" target="_blank" rel="noopener">Consultar este servicio</a></article>'
def aire():
    servicios=[
("Instalación de aire acondicionado","Para equipos y ambientes nuevos. Contanos qué aire tenés y dónde necesitás instalarlo.","Hola, TESLE. Quiero consultar por la instalación de un aire acondicionado."),
("Mantenimiento y reparación","Limpieza, revisión y evaluación de fallas del equipo. Contanos qué necesitás para coordinar el servicio.","Hola, TESLE. Necesito mantenimiento o reparación para un aire acondicionado."),
("Servicio de refrigerante","Consultanos por el servicio de refrigerante para tu aire acondicionado y las condiciones del equipo.","Hola, TESLE. Quiero consultar por el servicio de refrigerante de un aire acondicionado."),
("Instalación de sistemas inverter","Consultanos por la instalación de tu equipo inverter y las condiciones del lugar.","Hola, TESLE. Quiero consultar por la instalación de un sistema inverter."),
]
    return hero_pagina("../","Aire acondicionado","Tu aire, en manos<br>de TESLE.","Instalación, mantenimiento y reparación de aire acondicionado para hogares y pequeños negocios de todo el Departamento Central.")+f'''<section class="seccion"><div class="contenedor servicio-detalle"><div><p class="ceja">¿En qué podemos ayudarte?</p><h2>Un servicio para<br>cada necesidad.</h2><div class="renglones">{"".join(renglon(*s) for s in servicios)}</div></div><img class="foto-lateral foto-split" src="../assets/instalacion.jpeg" alt="Aire split instalado sobre una ventana en una habitación en obra." width="1086" height="1448" decoding="async"></div></section>
<section class="seccion clara"><div class="contenedor"><div class="encabezado-seccion"><h2>Contanos qué le pasa<br>a tu equipo.</h2><p>Si conocés la marca y el modelo, incluí esa información en tu mensaje.</p></div><div class="proceso"><article class="paso"><h3>Tu equipo</h3><p>Una foto de la unidad o de su etiqueta ayuda a identificar el aire acondicionado.</p></article><article class="paso"><h3>Lo que notaste</h3><p>Describí la falla o indicá si necesitás una instalación o mantenimiento.</p></article><article class="paso"><h3>Tu ubicación</h3><p>Decinos tu ciudad para consultar disponibilidad y condiciones de la visita.</p></article></div></div></section>
<section class="seccion"><div class="contenedor preguntas"><p class="ceja">Antes de consultar</p><h2>Preguntas frecuentes.</h2><details><summary>¿Atienden casas y pequeños negocios?</summary><p>Sí. TESLE ofrece instalación, mantenimiento y reparación de aire acondicionado para hogares y negocios del Departamento Central.</p></details><details><summary>¿Cuánto cuesta el servicio?</summary><p>Consultanos con los datos de tu equipo y el trabajo que necesitás. El costo y las condiciones se confirman al coordinar el servicio.</p></details><details><summary>¿Qué hago si mi aire no enfría?</summary><p>Contanos qué notaste, la marca del equipo y tu ciudad. Con esa información podemos coordinar una revisión.</p></details></div></section>'''
def electricidad():
    servicios=[
("Tomas e interruptores","Instalación de tomacorrientes y puntos eléctricos, incluyendo tomas monofásicas y trifásicas.","Hola, TESLE. Necesito consultar por tomas o interruptores."),
("Tableros y circuitos","Reparación de tableros principales y seccionales y de circuitos eléctricos.","Hola, TESLE. Quiero consultar por una revisión de mi tablero o circuito eléctrico."),
("Iluminación y canalizaciones","Instalación de iluminación, bandejas y canalizaciones para conductores eléctricos.","Hola, TESLE. Necesito consultar por iluminación o canalizaciones eléctricas."),
("Instalación de fibra óptica","Consultanos por el alcance del trabajo, la ubicación y las condiciones de la instalación.","Hola, TESLE. Quiero consultar por instalación de fibra óptica."),
]
    return hero_pagina("../","Electricidad","Electricidad para tu<br>casa o negocio.","Instalaciones, mantenimiento y reparación de circuitos y tableros eléctricos a domicilio en todo el Departamento Central.")+f'''<section class="seccion"><div class="contenedor servicio-detalle"><div><p class="ceja">Servicios eléctricos</p><h2>De una toma<br>a tu tablero.</h2><div class="renglones">{"".join(renglon(*s) for s in servicios)}</div></div><img class="foto-lateral foto-tablero" src="../assets/tablero-domiciliario.jpeg" alt="Detalle de un tablero eléctrico domiciliario." width="1536" height="2048" decoding="async"></div></section>
<section class="seccion clara"><div class="contenedor"><div class="encabezado-seccion"><h2>Instalaciones y tableros,<br>en imágenes.</h2><a class="texto-enlace" href="../trabajos/index.html">Ver todos los trabajos</a></div><div class="galeria">{"".join(foto("../",f) for f in FOTOS if f[3]=="electricidad")}</div></div></section>'''
def trabajos():
    return hero_pagina("../","Trabajos de TESLE","Nuestro trabajo,<br>de cerca.","Fotografías, videos y herramientas que forman parte de nuestras instalaciones e intervenciones en aire acondicionado y electricidad.")+f'''<section class="seccion" id="trabajos"><div class="contenedor"><div class="filtros" role="group" aria-label="Filtrar fotografías por servicio"><button class="filtro" data-filtro="todos" aria-pressed="true">Todas las fotos</button><button class="filtro" data-filtro="aire" aria-pressed="false">Aire acondicionado</button><button class="filtro" data-filtro="electricidad" aria-pressed="false">Electricidad</button><button class="filtro" data-filtro="equipo" aria-pressed="false">Herramientas</button></div><p class="sr" role="status" data-contador>6 fotografías</p><div class="galeria galeria-completa">{"".join(foto("../",f) for f in FOTOS)}</div></div></section>
<section class="seccion clara" id="en-obra"><div class="contenedor"><div class="encabezado-seccion"><div><p class="ceja">Videos originales</p><h2>En obra.</h2></div><p>Conocé más del trabajo de TESLE. Los videos se reproducen cuando vos lo elegís.</p></div>{videos_trabajo("../")}</div></section>'''

PAGINAS={
"inicio":("TESLE | Aire acondicionado y electricidad en Central","Instalación, mantenimiento y reparación de aire acondicionado y electricidad a domicilio en todo el Departamento Central. Consultá al 0987 612 758.",inicio),
"aire-acondicionado":("Aire acondicionado a domicilio en Central | TESLE","Instalación, mantenimiento y reparación de aire acondicionado para tu casa o negocio en Departamento Central. Consultá disponibilidad con TESLE.",aire),
"electricidad":("Electricista a domicilio en Central | TESLE","Instalaciones eléctricas, tomas, iluminación y reparación de tableros y circuitos para hogares y negocios del Departamento Central.",electricidad),
"trabajos":("Trabajos de aire acondicionado y electricidad | TESLE","Conocé fotografías y videos de trabajos de TESLE: aire acondicionado, tableros eléctricos y canalizaciones en hogares y negocios.",trabajos),
}
ORGANIZACION={"@context":"https://schema.org","@type":"Organization","name":"TESLE","description":"Electricidad y refrigeración a domicilio en Departamento Central, Paraguay.","telephone":"+595987612758","sameAs":["https://www.instagram.com/tesle_py/","https://www.facebook.com/share/1EwdBAQC6B/"]}
for pagina,(titulo,descripcion,contenido) in PAGINAS.items():
    base="" if pagina=="inicio" else "../"
    ruta="" if pagina=="inicio" else f"{pagina}/"
    url=URL_SITIO+ruta
    carpeta=RAIZ if pagina=="inicio" else RAIZ/pagina
    carpeta.mkdir(parents=True,exist_ok=True)
    documento=f'''<!doctype html><html lang="es-PY"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(titulo)}</title><meta name="description" content="{escape(descripcion)}"><meta name="robots" content="index,follow"><meta name="theme-color" content="#080a0b"><link rel="canonical" href="{url}"><meta property="og:title" content="{escape(titulo)}"><meta property="og:description" content="{escape(descripcion)}"><meta property="og:type" content="website"><meta property="og:locale" content="es_PY"><meta property="og:url" content="{url}"><meta property="og:image" content="{URL_SITIO}assets/cassette.jpeg"><meta name="twitter:card" content="summary_large_image"><link rel="stylesheet" href="{base}assets/estilos.css"><script defer src="{base}assets/sitio.js"></script><script type="application/ld+json">{json.dumps(ORGANIZACION,ensure_ascii=False)}</script></head><body>{cabecera(base,pagina)}<main id="contenido">{contenido()}</main>{pie(base)}</body></html>'''
    (carpeta/"index.html").write_text(documento,encoding="utf-8")
(RAIZ/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL_SITIO}sitemap.xml\n",encoding="utf-8")
(RAIZ/"sitemap.xml").write_text('''<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'''+"".join(f"  <url><loc>{URL_SITIO}{'' if pagina == 'inicio' else pagina + '/'}</loc></url>\n" for pagina in PAGINAS)+"</urlset>\n",encoding="utf-8")
(RAIZ/".nojekyll").write_text("",encoding="utf-8")
print(json.dumps({"paginas":len(PAGINAS),"material":len(ARCHIVOS),"salida":str(RAIZ)},ensure_ascii=False))

