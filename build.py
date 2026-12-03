import json,re
t=open('src/template.html').read()
I=json.load(open('src/icons.json'))
def ico(n): return f'<svg class="ico" viewBox="0 0 256 256" aria-hidden="true">{I[n]}</svg>'
t=re.sub(r'\{\{I_([a-z-]+)\}\}',lambda m:ico(m.group(1)),t)
t=t.replace('.body-2{','.body-1{font-size:16px;line-height:24px;font-weight:600}\n.body-2{').replace('<span class="body-1" style="font-weight:600">','<span class="body-1">')
EQUIPO='18 ingenieros con máster en inteligencia artificial'
FAQ=[
("¿Qué es el crédito de Fundae?","Es dinero que tu empresa ya ha pagado en sus cotizaciones para formar a su plantilla. Cuando hacéis una formación, se descuenta de los seguros sociales."),
("¿Cuánto crédito tiene mi empresa?","Depende de cuántos trabajadores tenéis y de lo que cotizasteis el año pasado. Las empresas de 1 a 5 trabajadores tienen garantizados al menos 420 € al año. Te lo miramos gratis."),
("¿Se pierde si no lo uso?","Sí. El crédito de este año caduca el 31 de diciembre. Las empresas de menos de 50 trabajadores pueden guardarlo para los dos años siguientes si lo comunican antes de julio."),
("¿La formación sale gratis?","Se paga con el crédito. Según el tamaño de la empresa, puede que tengáis que poner una parte. Te lo decimos antes de empezar."),
("¿Qué aprende mi equipo?","A usar la IA en sus tareas de cada día: correos, presupuestos, informes, Excel y atención al cliente. Con ejemplos de vuestra empresa."),
("¿Quién se ocupa de Fundae?","Te ayudamos con el aviso a Fundae y la documentación. La formación se comunica antes de empezar."),
("¿Y después de la formación?","Si hay algo que conviene automatizar, te damos precio y plazo cerrados. Sin compromiso."),
("¿Qué pasa con nuestros datos?","Firmamos confidencialidad y enseñamos qué datos se pueden usar con la IA y cuáles no."),
]
t=t.replace('{{FAQHTML}}','\n'.join(f'      <details><summary>{q}<i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in FAQ))
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
t=t.replace('{{FAQLD}}',json.dumps(ld,ensure_ascii=False))
t=t.replace('{{EQUIPO}}',EQUIPO)
for k in ['LOGO_C','LOGO_W','FAV']: t=t.replace('{{'+k+'}}',open('src/'+k+'.txt').read())
open('public/index.html','w').write(t)
# legal + 404
css=re.search(r'<style>(.*?)</style>',t,re.S).group(1)
logo=open('src/LOGO_C.txt').read(); fav=open('src/FAV.txt').read()
def page(fn,title,body):
    open('public/'+fn,'w').write(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · Zentra Consulting</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><style>{css}
.doc{{max-width:760px;margin:0 auto;padding:128px 24px 96px}}.doc h1{{margin-bottom:24px}}.doc h2{{margin:32px 0 12px}}.doc p,.doc li{{margin-bottom:12px}}.top{{position:fixed;top:16px;left:24px}}.top svg{{height:24px;width:auto}}</style></head>
<body><a class="top" href="index.html" aria-label="Volver a Zentra Consulting">{logo}</a><main class="doc body-3">{body}<p style="margin-top:48px"><a class="btn button-md" href="index.html">Volver al inicio</a></p></main></body></html>''')
R='Asociación Junior Empresa Astra'; C='G23898026'; D="Carrer de la Ciutat d'Asunción 16, 08030 Barcelona"
page('aviso-legal.html','Aviso legal',f'''<h1 class="heading-3">Aviso legal</h1><p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico, se informa de los datos del titular de este sitio web.</p><ul><li>Titular: {R}</li><li>CIF: {C}</li><li>Domicilio: {D}</li><li>Correo: info@zentraconsulting.es</li><li>Nombre comercial: Zentra Consulting</li></ul><h2 class="heading-6">Uso del sitio</h2><p>El acceso a este sitio es gratuito. Quien lo usa se compromete a hacerlo de forma lícita y a no dañar su funcionamiento.</p><h2 class="heading-6">Propiedad intelectual</h2><p>Los textos, la marca y el diseño de este sitio pertenecen a su titular. No se pueden reproducir sin autorización.</p><h2 class="heading-6">Responsabilidad</h2><p>El titular no responde de los daños derivados de un uso indebido del sitio ni del contenido de los sitios externos enlazados.</p>''')
page('privacidad.html','Política de privacidad',f'''<h1 class="heading-3">Política de privacidad</h1><p>Responsable del tratamiento: {R}, con CIF {C} y domicilio en {D}. Contacto: info@zentraconsulting.es.</p><h2 class="heading-6">Qué datos tratamos y para qué</h2><p>Los datos que envías en el formulario de contacto (nombre, empresa, correo y mensaje) se usan solo para responder a tu consulta y, si lo pides, preparar la auditoría.</p><h2 class="heading-6">Base legal</h2><p>Tu consentimiento, que das al marcar la casilla del formulario.</p><h2 class="heading-6">Cuánto tiempo los guardamos</h2><p>Mientras dure la relación comercial o hasta que pidas su supresión, y después el tiempo que exija la ley.</p><h2 class="heading-6">Con quién los compartimos</h2><p>Con nadie, salvo obligación legal. El formulario lo gestiona el proveedor de alojamiento de la web, Netlify, Inc. (servidores en la UE y EE. UU., con cláusulas contractuales tipo), como encargado del tratamiento.</p><h2 class="heading-6">Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a info@zentraconsulting.es. Si no quedas conforme, puedes reclamar ante la Agencia Española de Protección de Datos.</p>''')
page('cookies.html','Política de cookies','''<h1 class="heading-3">Política de cookies</h1><p>Este sitio no usa cookies de análisis, publicidad ni seguimiento. Las tipografías se sirven desde el propio dominio, sin conectar con terceros.</p><p>Si en el futuro añadimos alguna herramienta que use cookies, actualizaremos esta página y te pediremos permiso antes de activarlas.</p>''')
page('404.html','Página no encontrada','''<h1 class="heading-3">Esta página no existe</h1><p>Puede que el enlace esté mal escrito o que la página se haya movido. Desde el inicio llegas a todo lo demás.</p>''')
print('ok')
