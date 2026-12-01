from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import base64,json,re,hashlib,zipfile,struct
raiz=Path(__file__).parent
class Revisor(HTMLParser):
    def __init__(self):
        super().__init__();self.h1=0;self.recursos=[];self.ids=set();self.enlaces=[]
    def handle_starttag(self,etiqueta,atributos):
        a=dict(atributos)
        if etiqueta=='h1':self.h1+=1
        if 'id' in a:self.ids.add(a['id'])
        for clave in ('src','href','data-ampliar'):
            if clave in a:self.recursos.append(a[clave])
        if etiqueta=='a' and a.get('href','').startswith('https://wa.me/'):
            assert urlsplit(a['href']).path=='/595987612758'
paginas=[]
rutas_paginas = (
    'index.html',
    'aire-acondicionado/index.html',
    'electricidad/index.html',
    'trabajos/index.html',
)
for ruta in rutas_paginas:
    archivo = raiz / ruta
    contenido=archivo.read_text(encoding='utf-8');p=Revisor();p.feed(contenido)
    assert p.h1==1,(archivo,p.h1)
    assert 'lang="es-PY"' in contenido
    assert 'name="description"' in contenido
    for recurso in p.recursos:
        u=urlsplit(recurso)
        if u.scheme or recurso.startswith('#'):continue
        destino=(archivo.parent/unquote(u.path)).resolve()
        assert destino.is_file(),(archivo,recurso)
    paginas.append({'pagina':ruta,'h1':p.h1,'recursos':len(p.recursos)})
# Vista autónoma del inicio, con las imágenes originales incluidas como datos.
html=(raiz/'index.html').read_text(encoding='utf-8')
css=(raiz/'assets/estilos.css').read_text(encoding='utf-8')
js=(raiz/'assets/sitio.js').read_text(encoding='utf-8')
html=html.replace('<link rel="stylesheet" href="assets/estilos.css">','<style>'+css+'</style>')
html=html.replace('<script defer src="assets/sitio.js"></script>','')
for nombre in set(re.findall(r'(?:src|href|data-ampliar)="(assets/[\w.-]+\.(?:jpeg|mp4))"',html)):
    datos=base64.b64encode((raiz/nombre).read_bytes()).decode()
    uri=('data:video/mp4;base64,' if nombre.endswith('.mp4') else 'data:image/jpeg;base64,')+datos
    html=html.replace(f'"{nombre}"',f'"{uri}"')
html=html.replace('<section class="seccion clara"><div class="contenedor"><div class="encabezado-seccion"><div><p class="ceja">Nuestro trabajo, de cerca</p>','<section class="seccion clara" id="trabajos"><div class="contenedor"><div class="encabezado-seccion"><div><p class="ceja">Nuestro trabajo, de cerca</p>',1)
html=html.replace('<section class="seccion"><div class="contenedor electricidad-bloque">','<section class="seccion" id="electricidad"><div class="contenedor electricidad-bloque">')
html=html.replace('href="aire-acondicionado/index.html"','href="#refrigeracion"').replace('href="electricidad/index.html"','href="#electricidad"').replace('href="trabajos/index.html#en-obra"','href="#trabajos"').replace('href="trabajos/index.html"','href="#trabajos"').replace('href="index.html"','href="#contenido"')
html=html.replace('</body>','<script>'+js+'</script></body>')
(raiz/'TESLE_Vista_previa_inicio.html').write_text(html,encoding='utf-8')
# Comprobar estructura de contenedores MP4 sin modificar los videos.
def atomos(datos,inicio,fin):
    posicion=inicio
    while posicion+8<=fin:
        tamaño,tipo=struct.unpack('>I4s',datos[posicion:posicion+8]);cabecera=8
        if tamaño==1:
            tamaño=struct.unpack('>Q',datos[posicion+8:posicion+16])[0];cabecera=16
        elif tamaño==0:tamaño=fin-posicion
        if tamaño<cabecera or posicion+tamaño>fin:break
        yield tipo,posicion+cabecera,posicion+tamaño
        posicion+=tamaño
videos=[]
for archivo in sorted((raiz/'assets').glob('*.mp4')):
    datos=archivo.read_bytes();tipos=[t for t,a,b in atomos(datos,0,len(datos))]
    assert b'ftyp' in tipos and b'moov' in tipos,(archivo,tipos)
    videos.append({'archivo':archivo.name,'bytes':len(datos),'sha256':hashlib.sha256(datos).hexdigest()})
resultado={'correcto':True,'paginas':paginas,'videos':videos,'nota':'Validación estática y del contenedor MP4. La revisión de reproducción y de contenido visual del video se mantiene separada.'}
(raiz/'VERIFICACION.json').write_text(json.dumps(resultado,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'correcto':True,'paginas':len(paginas),'videos':len(videos),'vista_previa':str(raiz/'TESLE_Vista_previa_inicio.html')},ensure_ascii=False))

