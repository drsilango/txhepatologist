#!/usr/bin/env python3
"""Builds txhepatologist.co.in. Edit the files in content/. GitHub rebuilds the site by itself; to build by hand run: python3 _build/build.py"""
import os,re,sys,json,html,math,random,datetime,urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE)
SITE="https://txhepatologist.co.in"; NAME="Dr. Hemamala Ilango"
WA="https://wa.me/917358528461?text="+urllib.parse.quote("Hello, I would like an appointment with Dr. Hemamala Ilango.\nPatient name:\nAge:\nPlace:\nMain problem:")
def load():
    pages=[]
    for f in sorted(os.listdir(OUT+"/content")):
        if not f.endswith(".html"): continue
        raw=open(OUT+"/content/"+f,encoding="utf-8").read().replace("\r\n","\n")
        m=re.match(r"---\n(.*?)\n---\n(.*)",raw,re.S)
        if not m: sys.exit(f"content/{f}: the block between the two --- lines at the top is missing or damaged")
        d=dict((k.strip(),v.strip()) for k,_,v in (l.partition(":") for l in m[1].splitlines() if l.strip()))
        for k in ("path","title","description"):
            if not d.get(k): sys.exit(f"content/{f}: the '{k}:' line is missing")
        pages.append(dict(path=d["path"],title=d["title"],desc=d["description"],h1=d.get("heading",""),lede=d.get("intro",""),article="heading" in d,body=m[2].strip()))
    return sorted(pages,key=lambda p:p["path"])
PAGES=load()
NAV=[("About","/about/"),("Conditions","/conditions/"),("Tests","/tests/"),("Liver transplant","/liver-transplant/"),("Contact","/contact/")]
GUIDES=[("Fatty liver","/conditions/fatty-liver/"),("Cirrhosis","/conditions/cirrhosis/"),("Hepatitis B and C","/conditions/hepatitis-b-c/"),("Alcohol and the liver","/conditions/alcohol/"),("Jaundice and acute liver failure","/conditions/jaundice/"),("Liver cancer","/conditions/liver-cancer/")]
CLINIC={"@type":"MedicalClinic","name":"The Liver World","url":"https://theliverworld.com/","telephone":"+91-80561-63851","openingHours":"Mo-Sa 17:00-20:00","address":{"@type":"PostalAddress","streetAddress":"Nalavind Medical Centre, 62 E, F, Lalitha Towers, Avinashi Road, Hope College","addressLocality":"Coimbatore","addressRegion":"Tamil Nadu","postalCode":"641004","addressCountry":"IN"}}
DOC=[{"@context":"https://schema.org","@type":"Person","@id":SITE+"/#doctor","name":NAME,"honorificPrefix":"Dr.","jobTitle":"Liver specialist, liver doctor (hepatologist) and liver transplant physician","url":SITE+"/","sameAs":["https://www.royalcarehospital.in/doctor/dr-hemamala/","https://theliverworld.com/about/"],"alumniOf":["Madurai Medical College","Madras Medical College","University of Pittsburgh Medical Center"],"worksFor":[CLINIC,{"@type":"Hospital","name":"Royal Care Super Speciality Hospital","address":{"@type":"PostalAddress","streetAddress":"1/520, Neelambur, Sulur Taluk","addressLocality":"Coimbatore","addressRegion":"Tamil Nadu","postalCode":"641062","addressCountry":"IN"}}],"knowsAbout":["Hepatology","Fatty liver disease","Cirrhosis","Viral hepatitis","Acute liver failure","Acute-on-chronic liver failure","Liver transplantation"]},
{"@context":"https://schema.org",**CLINIC,"medicalSpecialty":"Gastroenterologic","employee":{"@id":SITE+"/#doctor"}}]
def lobules():
    """Liver lobules drawn as hexagons, the way they look under a microscope."""
    random.seed(4); r=46; w=math.sqrt(3)*r; hexes=[];fat=[];nod=[];veins=[]
    for row in range(-1,5):
        for col in range(-1,8):
            cx=col*w+(w/2 if row%2 else 0); cy=row*1.5*r+20
            p=" ".join(f"{cx+r*math.sin(math.pi/3*k):.1f},{cy-r*math.cos(math.pi/3*k):.1f}" for k in range(6))
            hexes.append(f'<polygon points="{p}"/>'); veins.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5"/>')
            for _ in range(9):
                a=random.random()*6.28;d=12+random.random()*23
                fat.append(f'<circle cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" r="{2.5+random.random()*3.5:.1f}"/>')
            nod.append(f'<ellipse cx="{cx+random.uniform(-5,5):.1f}" cy="{cy+random.uniform(-5,5):.1f}" rx="{random.uniform(24,36):.1f}" ry="{random.uniform(22,33):.1f}"/>')
    return f'''<svg viewBox="0 0 480 220" role="img" aria-label="Drawing of liver tissue at the selected stage"><g class="lob" id="lob" fill="#a8574a">{"".join(hexes)}</g><g class="fat" id="fat" fill="#f6dfa0" opacity="0">{"".join(fat)}</g><g class="scar" id="scar" fill="none" stroke="#e9ddd2" stroke-width="1.5" stroke-linejoin="round">{"".join(hexes)}</g><g class="nod" id="nod" opacity="0"><rect width="480" height="220" fill="#e9ddd2"/><g fill="#b07a45">{"".join(nod)}</g></g><g id="vein" fill="#5d2119">{"".join(veins)}</g></svg>'''
STAGE='''<section class="stages" aria-labelledby="st"><h2 id="st">How liver disease progresses</h2>'''+lobules()+'''
<div class="picks" role="group" aria-label="Stage of liver disease"><button aria-pressed="true">Healthy</button><button aria-pressed="false">Fatty</button><button aria-pressed="false">Scarred</button><button aria-pressed="false">Cirrhosis</button></div>
<p id="stt" aria-live="polite">Healthy liver tissue is made of neat, six-sided units called lobules, with almost no scar between them.</p></section>
<script>(function(){var T=["Healthy liver tissue is made of neat, six-sided units called lobules, with almost no scar between them.","Fat collects inside the liver cells. There are usually no symptoms, and weight loss and good diabetes control can reverse it.","Scar tissue forms between the lobules. A FibroScan can detect it, and treating the cause can stop it and sometimes reverse it.","Scar surrounds the tissue and turns it into nodules. Treatment aims to prevent complications, and some people need a transplant."];
var S=[["#a8574a",1.5,0,0],["#b9774f",1.5,1,0],["#ad6c4c",9,.35,0],["#ad6c4c",9,0,1]];var B=document.querySelectorAll(".picks button"),g=function(i){return document.getElementById(i)};
B.forEach(function(b,i){b.addEventListener("click",function(){B.forEach(function(x,j){x.setAttribute("aria-pressed",i==j)});g("lob").setAttribute("fill",S[i][0]);g("scar").setAttribute("stroke-width",S[i][1]);g("fat").setAttribute("opacity",S[i][2]);g("nod").setAttribute("opacity",S[i][3]);g("vein").setAttribute("opacity",i==3?0:1);g("stt").textContent=T[i]})})})()</script>'''
def side(path):
    li="".join(f'<li><a href="{h}">{n}</a></li>' for n,h in GUIDES if h!=path)
    return f'<aside class="side"><h2>See the liver doctor</h2><p class="small">Bring blood reports, scans and a list of medicines, including herbal ones.</p><a class="btn" href="{WA}">WhatsApp the clinic</a><p class="small">Or call <a href="tel:+918056163851">80561 63851</a>. Monday to Saturday, 5 to 8 pm, by appointment.</p><ul>{li}</ul></aside>'
def render(p):
    path=p["path"]; e=lambda s:html.escape(s,quote=True); url=SITE+path
    nav="".join(f'<a href="{h}"{" aria-current=page" if path.startswith(h) else ""}>{n}</a>' for n,h in NAV)
    body=p["body"]
    if p.get("article"):
        cr='<p class="crumbs"><a href="/conditions/">Conditions</a></p>' if path.startswith("/conditions/") and path!="/conditions/" else ""
        body=f'<section class="head"><div class="wrap">{cr}<h1>{p["h1"]}</h1><p class="lede">{p["lede"]}</p></div></section><section class="band"><div class="wrap article"><div class="prose">{body}</div>{side(path)}</div></section>'
    body=body.replace("{{WA}}",WA).replace("{{STAGE}}",STAGE)
    ld=[]
    if path in("/","/about/","/contact/"): ld+=DOC
    if path.startswith("/conditions/") and path!="/conditions/": ld.append({"@context":"https://schema.org","@type":"MedicalWebPage","name":p["title"],"url":url,"about":{"@type":"MedicalCondition","name":p["h1"]},"audience":{"@type":"Patient"}})
    if path=="/": ld.append({"@context":"https://schema.org","@type":"WebSite","name":NAME,"alternateName":"txhepatologist.co.in","url":SITE+"/"})
    if path not in ("/","/404"):
        trail=[("Home","/")]+([("Conditions","/conditions/")] if path.startswith("/conditions/") and path!="/conditions/" else [])+[(p["h1"] or "Contact",path)]
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+h} for i,(n,h) in enumerate(trail)]})
    lds="".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in ld)
    robots='<meta name="robots" content="noindex">' if path=="/404" else f'<link rel="canonical" href="{url}">'
    glinks="".join(f'<li><a href="{h}">{n}</a></li>' for n,h in GUIDES)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
{robots}
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{NAME}">
<meta property="og:image" content="{SITE}/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14493e">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anek+Latin:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
{lds}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="/">{NAME}<small>Liver specialist, Coimbatore</small></a><nav class="nav" aria-label="Main">{nav}</nav></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap"><div class="cols">
<div><h2>{NAME}</h2><p>Liver specialist (hepatologist) and liver transplant physician<br>MBBS, MD, DM (Medical Gastroenterology), Fellowship in Transplant Hepatology (Pittsburgh)<br>Tamil Nadu Medical Council Reg. No. 58449</p></div>
<div><h2>Patient guides</h2><ul>{glinks}</ul></div>
<div><h2>Appointments</h2><ul><li>Phone <a href="tel:+918056163851">+91 80561 63851</a></li><li>Phone, WhatsApp <a href="{WA}">+91 73585 28461</a></li><li><a href="mailto:mailus@theliverworld.com">mailus@theliverworld.com</a></li><li>The Liver World, Coimbatore<br>Monday to Saturday, 5 to 8 pm</li></ul></div>
</div><p class="legal">This website gives general information and does not replace a consultation. In an emergency, call 108 or go to the nearest hospital. © {datetime.date.today().year} {NAME}</p></div></footer>
<div class="bar"><a href="{WA}">WhatsApp</a><a href="tel:+918056163851">Call</a></div>
</body>
</html>
'''
for p in PAGES:
    f=os.path.join(OUT,"404.html") if p["path"]=="/404" else os.path.join(OUT,p["path"].strip("/"),"index.html")
    os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w",encoding="utf-8").write(render(p))
open(OUT+"/site.css","w").write(open(HERE+"/site.css").read())
open(OUT+"/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="M16 1l13 7.5v15L16 31 3 23.500v-15z" fill="#14493e"/><circle cx="16" cy="16" r="5.500" fill="#e2a722"/></svg>')
open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /content/\nSitemap: {SITE}/sitemap.xml\n")
open(OUT+"/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'<url><loc>{SITE}{p["path"]}</loc></url>\n' for p in PAGES if p["path"]!="/404")+"</urlset>\n")
open(OUT+"/.nojekyll","w").close(); open(OUT+"/CNAME","w").write("txhepatologist.co.in\n")
print(len(PAGES),"pages")
