from html import escape
from pathlib import Path
from content import LINK, NAME, EMAIL, PHONE, SOCIAL, LOCALES, BASE, FULL_NAME, content
from icons import icon

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

def external(href, title, css=""):
    attrs = '' if href.startswith("mailto:") else ' target="_blank" rel="noopener noreferrer"'
    return f'<a href="{escape(href)}" class="{css}"{attrs}>{title}</a>'

def page(data):
    d = data
    english = d["lang"] == "en"
    root = "../" if english else "./"
    nav = "".join(f'<a href="#{key}">{label}</a>' for key,label in d["nav"].items())
    logo = f'<a class="logo dot" href="#home" aria-label="{NAME} · {d["home"]}">RC</a>'
    def lang(code):
        tag, folder, _ = LOCALES[code]
        selected = ' aria-current="true"' if code == d['lang'] else ''
        return f'<a href="{root}{folder}" lang="{tag}" hreflang="{tag}" data-lang="{code}" {selected}>{code.upper()}</a>'

    def section(key, text, extra=""):
        return f'<section id="{key}" class="chapter {extra}" aria-labelledby="{key}-title"><div class="wrap"><h2 class="dot" id="{key}-title">{text}</h2>'

    def timeline(rows):
        return "".join(f"""
                <article class="job">
                  <div class="job-header"><h3>{j['company']}</h3><p class="period">{j['span']}</p></div>
                  <div class="job-body"><h4>{j['role']}</h4>{''.join(f'<p>{t}</p>' for t in j['body'])}</div>
                </article>""" for j in rows)

    def app(p):
        launcher = p['image'].endswith('.svg')
        image = f'<img loading="lazy" decoding="async" width="460" height="460" src="{root}images/{p["image"]}" alt="">'
        demo = ""
        if p['demo']:
            demo = f"""<button type="button" data-demo="{root}images/{p['demo']}" data-title="{p['name']}" aria-haspopup="dialog">
              {icon('expand')}{d['screen']}</button>"""
        return f"""
            <article class="project{' launcher' if launcher else ''}">
              <div class="art">{image}</div>
              <div class="project-text"><h3>{p['name']}</h3>
                <p>{p['summary']}</p>
                <div class="project-links">
                 {external(p['url'],d['app_link'])}
                 {external(p['source'],icon('github') + d['code'])}
                 {demo}
                </div>
              </div>
            </article>"""

    mobile = d["download"].replace(" em PDF", " (PDF)")
    download = f"""<a class="primary" href="{root}cv/{d['file']}" download="{d['file']}">{icon('download')}<span class="wide">{d['download']}</span><span class="small">{mobile}</span></a>"""
    socials = '<div class="social">' + "".join(external(LINK[k], icon(k)+title) for k, title in SOCIAL) + "</div>"
    email = icon("mail")+f'<span class="wide">{EMAIL}</span><span class="small">{d["contact_email"]}</span>'
    studio = external(LINK["open"],'<img loading="lazy" src="'+root+'images/openstruct.svg" width="26" height="26" alt="">OpenStruct', 'studio')
    skills = "".join(f'<div><dt>{title}</dt><dd>{txt}</dd></div>' for title,txt in d["skills"])
    degrees = "".join(f'<li><h3>{degree}</h3><span>{school}</span><span>{date}</span></li>' for degree, school, date in d["education"])
    about = [
        (("Research" if english else "Pesquisa"), d["research"],""),
        (("Recognition" if english else "Reconhecimento"),d['award'],external(LINK["mba"],d['learn'])),
        (("Publication" if english else "Publicação"), d['paper'],external(LINK["paper"],d['read'])),
        (("Teaching" if english else "Docência"), d['teaching'],external(LINK['lattes'],'Lattes')),
    ]
    group = "".join(f'<div><dt>{term}</dt><dd>{desc} {link}</dd></div>' for term,desc,link in about)
    return f"""<!doctype html>
<html lang="{d['html_lang']}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#0d1113">
  <meta name="description" content="{escape(d['bio'])}OpenStruct.">
  <meta name="author" content="{FULL_NAME}">
  <title>{NAME} | {d["title"]}</title>
  <meta property="og:title" content="{NAME} | {d['title']}">
  <meta property="og:description" content="{escape(d['bio'])}OpenStruct.">
  <meta property="og:type" content="profile">
  <meta property="og:url" content="{d['url']}">
  <meta property="og:image" content="{BASE}/images/ricardo-corsini.webp">
  <link rel="canonical" href="{d['url']}">
  <link rel="alternate" hreflang="pt-BR" href="{BASE}/">
  <link rel="alternate" hreflang="en" href="{BASE}/en/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="preload" as="font" href="{root}fonts/Inter_700Bold.woff" type="font/woff" crossorigin>
  <link rel="preload" as="font" href="{root}fonts/DMSans_400Regular.woff" type="font/woff" crossorigin>
  <script src="{root}init.js"></script>
  <link rel="stylesheet" href="{root}style.css">
  <script src="{root}page.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">{d["skip"]}</a>
  <header id="header">
    <div class="wrap bar">
      {logo}
      <nav id="nav" aria-label="{d['menu']}">{nav}</nav>
      <div class="controls">
        <div class="language" role="group" aria-label="{d['language']}">{lang('pt')}<span aria-hidden="true">/</span>{lang('en')}</div>
        <button type="button" id="theme" data-dark="{d['dark']}" data-light="{d['light']}" aria-label="{d['light']}">{icon('sun')}{icon('moon')}</button>
        <button type="button" id="menu" aria-label="{d['menu']}" aria-controls="nav" aria-expanded="false">{icon('menu')}{icon('close')}</button>
      </div>
    </div>
  </header>
  <main id="main">
    <section id="home" aria-labelledby="intro-title">
      <div class="wrap intro">
        <div class="hero">
          <div class="photo"><img src="{root}images/ricardo-corsini.webp" alt="{NAME}" width="1218" height="1406" fetchpriority="high"></div>
          <div class="copy">
            <p class="location">{icon('pin')}{d['city']}</p>
            <h1 class="dot" id="intro-title">{NAME}</h1>
            <p class="position">{d['title']}</p>
            <p class="summary">{d['bio']}{external(LINK['open'],'OpenStruct')}.</p>
            <div class="actions">{download}<a href="#projects" class="jump">{d["view"]}{icon("diagonal")}</a></div>
            {socials}
          </div>
        </div>
        <div class="contact-strip">
          {external(LINK['mail'],email)}
          {external(LINK["whatsapp"],icon("whatsapp")+"WhatsApp")}
          <a href="#experience" class="next">{d["nav"]["experience"]}{icon("down")}</a>
        </div>
      </div>
    </section>
    {section('experience', d['nav']['experience'])}
      <div class="timeline">{timeline(d['jobs'])}</div>
    </div></section>
    {section('projects',d['projects'],'work')}
      <div class="openstruct">{studio}<p>{d['intro']}</p></div>
      <div class="gallery">{''.join(app(a) for a in d['apps'])}</div>
      <dl class="notes">
        <div><dt>{d['benchmark_title']}</dt><dd>{d['benchmark']} {external(LINK['performance'],d['report'])}</dd></div>
        <div><dt>{d['ai_title']}</dt><dd>{d['ai']}</dd></div>
      </dl>
    </div></section>
    {section('skills',d['skill_title'])}
      <dl class="notes">{skills}</dl>
    </div></section>
    {section('engineering',d['engineering_title'])}
      <div class="timeline">{timeline(d['engineering'])}</div>
      <dl class="notes"><div><dt>{d['other']}</dt><dd>{d['previous']}</dd></div></dl>
    </div></section>
    {section('education',d['education_title'])}
      <ul class="degrees">{degrees}</ul>
      <h3 class="academic">{d['academic']}</h3>
      <dl class="notes">{group}</dl>
    </div></section>
    {section('contact',d['contact_title'])}
      <div class="direct">
        <div>
          {external(LINK["mail"],icon("mail")+EMAIL)}
          {external(LINK["whatsapp"],icon("whatsapp")+PHONE)}
        </div>
        {download}
      </div>
      {socials}
    </div></section>
  </main>
  <footer class="wrap">{logo}<a href="#home">{d["top"]}</a></footer>
  <dialog id="preview" aria-labelledby="preview-title">
    <form method="dialog"><strong id="preview-title"></strong><button aria-label="{d['close']}" autofocus>{icon("close")}</button></form>
    <img alt="">
  </dialog>
</body>
</html>"""

def build():
    for lang in LOCALES:
        data = content(lang)
        out = DIST / data['folder']
        out.mkdir(exist_ok=True, parents=True)
        (out/'index.html').write_text(page(data), encoding="utf-8")

if __name__ == "__main__":
    build()
