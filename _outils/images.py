import sys, os, textwrap
sys.path.insert(0, '.')
from PIL import Image, ImageDraw, ImageFont
import build
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BLEU=(74,18,32); SOLEIL=(245,184,0); BLANC=(255,255,255); CLAIR=(240,211,217)
def icone(n):
    im=Image.new('RGB',(n,n),BLEU); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(B,int(n*.72)); d.text((n/2,n*.52),'F',font=f,fill=SOLEIL,anchor='mm'); return im
icone(192).save(OUT+'/icon-192.png'); icone(512).save(OUT+'/icon-512.png'); icone(180).save(OUT+'/apple-touch-icon.png')
icone(48).save(OUT+'/favicon.ico', sizes=[(48,48),(32,32),(16,16)])
def og(titre, sur, chemin):
    im=Image.new('RGB',(1200,630),BLEU); d=ImageDraw.Draw(im)
    d.rectangle([0,0,1200,14],fill=SOLEIL)
    d.rounded_rectangle([70,70,150,150],radius=18,fill=SOLEIL); d.text((110,113),'F',font=ImageFont.truetype(B,64),fill=BLEU,anchor='mm')
    d.text((175,88),'Impôts Sénégal',font=ImageFont.truetype(B,34),fill=BLANC)
    d.text((175,130),'CGI en vigueur · nouveau CGI 2026',font=ImageFont.truetype(R,26),fill=CLAIR)
    taille=58; f=ImageFont.truetype(B,taille); lignes=textwrap.wrap(titre,30)
    while len(lignes)>4: taille-=6; f=ImageFont.truetype(B,taille); lignes=textwrap.wrap(titre,int(30*58/taille))
    y=220
    for l in lignes: d.text((70,y),l,font=f,fill=BLANC); y+=int(taille*1.22)
    d.text((70,560),sur,font=ImageFont.truetype(B,28),fill=SOLEIL)
    d.text((1130,560),'impotssenegal.com',font=ImageFont.truetype(R,26),fill=CLAIR,anchor='ra')
    im.save(chemin, optimize=False)
os.makedirs(OUT+'/og',exist_ok=True)
og('Les impôts au Sénégal, enfin clairs','Nouveau CGI 2026 · fiches · calculateurs',OUT+'/og.png')
for f in build.FICHES:
    og(f['court'] if len(f['h1'])>95 else f['h1'], build.THEME_NOM[f['theme']], OUT+'/og/%s.png'%f['slug'])
print('ok', len(os.listdir(OUT+'/og')))
