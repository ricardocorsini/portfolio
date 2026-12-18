"""Typeset two A4 pages per language. Web and print share one content module."""
from html import escape
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont as WebFont
from reportlab.lib.colors import HexColor as color
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from content import FULL_NAME, EMAIL, PHONE, SOCIAL, LINK, LOCALES, PUBLIC_PORTFOLIO, content

DIST = Path(__file__).resolve().parents[1] / "dist"
W, H = A4
M = 39.5
RIGHT = W - M
WIDTH = W - M*2
INK = "#131926"
BODY = "#263144"
GRAY = "#47536A"
BLUE = "#3046C7"
RULE = "#CED5E4"

def register():
    for name, file in (("Text","DMSans_400Regular"), ("Bold","DMSans_700Bold"), ("Display","Inter_700Bold")):
        buf = BytesIO()
        web = WebFont(DIST / "fonts" / (file+".woff"))
        web.flavor = None
        web.save(buf)
        buf.seek(0)
        fonts.registerFont(TTFont(name, buf))
    fonts.registerFontFamily("Text", normal="Text",bold="Bold",italic="Text",boldItalic="Bold")

def anchor(url,label):
    return f'<a href="{escape(url, quote=True)}" color="{BLUE}"><b>{escape(label)}</b></a>'

def linked(key,label):
    return anchor(LINK[key],label)

class Sheet:
    def __init__(self,canvas,data,n):
        self.c,self.d,self.n = canvas,data,n
        self.items = []
        self.top = 149 if n == 1 else 68
        self.bottom = H - 58

    def text(self,label,x,y,size=11,font="Text",ink=INK,right=False,url=None,tracking=0):
        w = fonts.stringWidth(label,font,size)+(len(label)-1)*tracking
        if right:
            x -= w
        self.c.setFillColor(color(ink))
        code = self.c.beginText(x,H-y)
        code.setFont(font,size)
        code.setCharSpace(tracking)
        code.textOut(label)
        code.setCharSpace(0)
        self.c.drawText(code)
        if url:
            self.c.linkURL(url,(x-1.4,H-y-3,x+w+1.4,H-y+size),relative=0,thickness=0)
        return x+w

    def rule(self,y):
        self.c.setStrokeColor(color(RULE))
        self.c.setLineWidth(.65)
        self.c.line(M,H-y,RIGHT,H-y)

    def header(self):
        d,c = self.d,self.c
        if self.n==1:
            photo = ImageReader(str(DIST / 'images/ricardo-corsini.webp'))
            w = 80
            h = w * photo.getSize()[1] / photo.getSize()[0]
            x = RIGHT-w
            y = H-32-h
            c.saveState()
            clip = c.beginPath()
            clip.roundRect(x,y,w,h,9)
            c.clipPath(clip,stroke=0)
            c.drawImage(photo,x,y,w,h,mask='auto')
            c.restoreState()
            edge = self.text(FULL_NAME,M-1,52,26,'Display',tracking=-.9)
            c.setFillColor(color(BLUE))
            c.rect(edge+3.5,H-52,4,4,stroke=0,fill=1)
            self.text(d["title"],M,76,15.2,"Bold",BLUE,tracking=-.3)
            stop = self.text(d["city"],M,99,10.5,"Text",GRAY)
            for label,key in [(EMAIL,'mail'),(PHONE,'whatsapp')]:
                self.text("·",stop+5.5,99,10.5,'Text',GRAY)
                stop = self.text(label,stop+14,99,10.5,"Bold",BLUE,url=LINK[key])
            assert stop < x - 3
            start = M
            links = [(LINK[k],title) for k,title in SOCIAL]+[(LINK["open"],"OpenStruct")]
            if PUBLIC_PORTFOLIO:
                links.append((d["url"],d["portfolio"]))
            else:
                links.append((LINK["whatsapp"],"WhatsApp"))
            for url,label in links:
                start = self.text(label,start,119,10.35,'Bold',BLUE,url=url)+16
            assert start < x+13
            self.rule(137)
        else:
            self.text(FULL_NAME,M,45,15,'Display',tracking=-.45)
            self.text(d['title'],RIGHT,45,11,'Bold',BLUE,right=True)
            self.rule(57)

    def footer(self):
        self.rule(H-43)
        self.text(EMAIL,M,H-26.5,9.2,'Text',GRAY,url=LINK["mail"])
        if PUBLIC_PORTFOLIO:
            self.text(self.d['portfolio'],M+134,H-26.5,9.2,'Bold',BLUE,url=self.d["url"])
        else:
            self.text("LinkedIn",M+134,H-26.5,9.2,'Bold',BLUE,url=LINK["linkedin"])
        self.text(f"{self.n} / 2",RIGHT,H-26.5,9.6,'Bold',GRAY,right=True)

    def block(self,height,draw,gap=0):
        self.items.append((height,draw,gap if self.items else 0))

    def heading(self, label, url=None):
        def draw(y):
            x = self.text(label,M,y+13.2,16.5,"Display",INK,tracking=-.6)
            self.c.setFillColor(color(BLUE))
            self.c.rect(x+2.7,H-y-13.2,2.65,2.65,fill=1,stroke=0)
            if url:
                self.text('OpenStruct',RIGHT,y+12.7,11.7,'Bold',BLUE,right=True,url=url)
        self.block(18,draw,2.55)

    def para(self,txt,gap=.68,sz=10.55,leading=14.45):
        style = ParagraphStyle('body',fontName="Text",fontSize=sz,leading=leading,
                               textColor=color(BODY),spaceBefore=0,spaceAfter=0,
                               splitLongWords=0, allowWidows=False)
        p = Paragraph(txt,style=style)
        _,height = p.wrap(WIDTH,H)
        self.block(height,lambda y:p.drawOn(self.c,M,H-y-height),gap)

    def job(self,job,sz=10.55,leading=14.45):
        def draw(y):
            y += 10.6
            end = self.text(job["company"],M,y,12.3,"Bold",INK,tracking=-.08)
            self.text("·",end+5,y,11.4,"Bold",GRAY)
            stop = self.text(job["role"],end+13,y,11.15,"Bold",BLUE,tracking=-.03)
            assert stop < RIGHT-fonts.stringWidth(job["span"],"Text",10)-5, job
            self.text(job["span"],RIGHT,y,10,"Text",GRAY,right=True)
        self.block(13.4,draw,1.45)
        self.para(" ".join(job['body']),.44,sz,leading)

    def one(self):
        d = self.d
        self.para(d["profile"],sz=11.1,leading=15.35)
        self.heading(d["experience"])
        for job in d["jobs"]:
            self.job(job)
        self.heading(d["projects"],LINK["open"])
        self.para(d["intro"],gap=1)
        for app in d["apps"]:
            name = anchor(app["url"],app["name"])
            code = anchor(app["source"],d['code'])
            self.para(f'{name}  ·  {app["short"]}  {code}',gap=.61,sz=10.3,leading=14)
        self.para(f"<b>{d['benchmark_title']}.</b> {d['benchmark']} {linked('performance',d['report'])}",gap=1.18)
        self.para(f"<b>{d['ai_title']}.</b> {d['ai']}",gap=.78)

    def two(self):
        d = self.d
        self.heading(d['skill_title'])
        for name,detail in d['skills']:
            self.para(f"<b>{name}</b>  ·  {detail}",.75,10.4,14.1)
        self.heading(d['engineering_title'])
        for job in d['engineering']:
            self.job(job,10.4,14.1)
        self.para(f"<b>{d['other']}.</b> {d['previous']}",.78,10.4,14.1)
        self.heading(d['education_title'])
        for degree,school,year in d['education']:
            self.para(f"<b>{degree}</b>  ·  {school}  ·  {year}",.68,10.4,14.1)
        self.heading(d["academic"])
        self.para(d['research'],.87,10.4,14.1)
        self.para(f"{d['award']} {linked('mba',d['learn'])}",.65,10.4,14.1)
        self.para(f"{d['paper']} {linked('paper',d['read'])}",.65,10.4,14.1)
        self.para(d['teaching'],.65,10.4,14.1)

    def render(self):
        self.header()
        if self.n == 1:
            self.one()
        else:
            self.two()
        rest = self.bottom-self.top-sum(h for h,_,_ in self.items)
        unit = rest / sum(g for _,_,g in self.items)
        print(self.d["file"],self.n,"spacing",round(unit,2))
        if unit < 3.25:
            raise ValueError("Check the length of the résumé content before publishing")
        y = self.top
        for h,draw,gap in self.items:
            y += gap*unit
            draw(y)
            y += h
        self.footer()
        self.c.showPage()

def build():
    register()
    for lang in LOCALES:
        d = content(lang)
        dest = DIST/'cv'/d['file']
        dest.parent.mkdir(exist_ok=True)
        cv = Canvas(str(dest),pagesize=A4,pageCompression=1,lang=d['html_lang'])
        cv.setAuthor(FULL_NAME)
        cv.setTitle(f"{FULL_NAME} | {d['title']}")
        cv.setSubject(d["profile"])
        cv.setCreator("Ricardo Corsini")
        for n in (1,2):
            Sheet(cv,d,n).render()
        cv.save()

if __name__=="__main__":
    build()
