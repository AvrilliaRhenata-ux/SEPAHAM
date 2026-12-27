import json,shutil
I,BL,BW,OR,OW,GY='#10161D','#0B46C4','#CFDDFB','#A33F08','#F6CBB0','#DCE2E8'
def P(d,fill='none',st=I,w=5,x=''): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}></path>'
def F(d,c,x=''): return f'<path d="{d}" fill="{c}" {x}></path>'
def C(x,y,r,f='#FFFFFF',st=I,w=5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{st}" stroke-width="{w}"></circle>'
def G(h,x=''): return f'<g {x}>{h}</g>'
T=lambda t,h:f'<g transform="{t}">{h}</g>'
KW='<g id="kw"><ellipse cx="0" cy="-8" rx="4" ry="7"></ellipse><ellipse cx="0" cy="8" rx="4" ry="7"></ellipse><ellipse cx="-8" cy="0" rx="7" ry="4"></ellipse><ellipse cx="8" cy="0" rx="7" ry="4"></ellipse></g>'
DEFS=f'<defs><filter id="tg" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="4" result="n"></feTurbulence><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"></feDisplacementMap></filter>{KW}</defs>'
kaw=lambda pts:f'<g fill="none" stroke="{I}" stroke-width="2.5">'+''.join(f'<use href="#kw" x="{x}" y="{y}"></use>' for x,y in pts)+'</g>'
MUKA={
 'biasa':P('M118 66Q130 60 142 66M158 66Q170 60 182 66M138 124Q150 131 162 124',w=4)+f'<circle cx="132" cy="90" r="4.5" fill="{I}"></circle><circle cx="168" cy="90" r="4.500" fill="{I}"></circle>',
 'senyum':P('M118 64Q130 57 142 64M158 64Q170 57 182 64M124 92Q132 84 140 92M160 92Q168 84 176 92M134 121Q150 138 166 121',w=4),
 'nyeri1':P('M118 62L140 68M182 62L160 68M138 128Q150 122 162 128',w=4)+f'<circle cx="132" cy="91" r="4" fill="{I}"></circle><circle cx="168" cy="91" r="4" fill="{I}"></circle>',
 'nyeri2':P('M116 70L141 60M184 70L159 60M123 88L140 94M177 88L160 94M133 128Q139 119 146 126T159 126T168 121',w=4),
 'batuk':P('M116 62L141 70M184 62L159 70M124 86L138 91L124 96M176 86L162 91L176 96',w=4)+f'<ellipse cx="150" cy="127" rx="10" ry="8" fill="{I}"></ellipse>',
 'bingung':P('M118 62Q130 52 142 62M158 70Q170 66 182 70M140 127H160',w=4)+f'<circle cx="132" cy="90" r="4.500" fill="{I}"></circle><circle cx="168" cy="90" r="4.500" fill="{I}"></circle>'}
KER='M150 10C205 10 228 50 224 100C224 134 240 164 246 192C220 218 80 218 54 192C60 164 76 134 76 100C72 50 95 10 150 10Z'
def kepala(m,raw=None): return F(KER,I)+P('M150 40C183 40 195 66 193 92C191 124 172 144 150 144C128 144 109 124 107 92C105 66 117 40 150 40Z','#FFFFFF',w=2)+P('M84 172C112 192 188 192 216 172M102 152C116 168 146 174 172 166',st='#FFFFFF',w=3)+C(131,90,18,'none',w=4)+C(169,90,18,'none',w=4)+P('M148 88H152M113 86L108 84M187 86L192 84M150 98C145 108 144 113 152 113M122 116Q118 121 121 127M178 116Q182 121 179 127',w=3.5)+(raw or MUKA[m])
def lengan(a,b,c,wash=BW):
    m=tuple(a[i]+(b[i]-a[i])*.8 for i in(0,1)); s=lambda p:f'{p[0]} {p[1]}'
    L=f'M{s(a)}L{s(b)}L{s(c)}'; U=f'M{s(a)}L{m[0]:.0f} {m[1]:.0f}'
    return P(L,w=33)+P(L,st='#FFFFFF',w=23)+P(U,w=47)+P(U,st=wash,w=37)+C(c[0],c[1],15,w=5)
BAJU='M80 196C68 262 58 384 46 516C92 532 208 532 254 516C242 384 232 262 220 196Z'
def daster(): return T('translate(8 7)',F(BAJU,BW))+P(BAJU)+kaw([(104,236),(150,232),(196,236),(92,286),(136,280),(184,284),(222,300),(80,338),(124,334),(170,336),(214,350),(74,392),(118,388),(164,390),(210,400),(236,440),(66,446),(110,444),(156,442),(200,452),(62,494),(104,500),(150,496),(194,502),(234,494)])
KAKI=P('M112 526V566M188 526V566',w=30)+P('M112 526V566M188 526V566',st='#FFFFFF',w=20)+P('M84 580C88 562 124 562 130 580ZM170 580C176 562 212 562 216 580Z',I)
tgn=lambda s:lengan((86,218),(48,292),(44,372)) if s<0 else lengan((214,218),(252,292),(256,372))
# dokter memegang papan
DOK=(T('translate(6 6)',F('M50 250C50 190 66 166 104 158H176C214 166 230 190 230 250Z',OW))+C(196,34,24,I)+P('M50 250C50 190 66 166 104 158H176C214 166 230 190 230 250Z','#FFFFFF')+F('M118 158L140 204L162 158Z',OR)+P('M118 158L140 204L162 158M104 160L122 250M176 160L158 250',w=4)
 +P('M126 128V160Q140 172 154 160V128','#FFFFFF')+P('M96 78C96 34 184 34 184 78C184 120 164 142 140 142C116 142 96 120 96 78Z','#FFFFFF')+F('M90 88C80 20 130 8 160 18C196 24 200 62 190 90C184 70 172 58 156 54C136 66 108 62 98 66Z',I)
 +P('M112 78Q120 73 128 78M152 78Q160 73 168 78M140 88Q136 98 142 100M124 112Q140 126 156 112',w=4)+f'<circle cx="121" cy="88" r="4" fill="{I}"></circle><circle cx="160" cy="88" r="4" fill="{I}"></circle>')
PAPAN=lambda:F('M2 8C70 2 170 7 246 3L252 24L247 70C170 76 70 70 6 74L0 44Z',OR)
def dokter(teks,act,x=884): return f'''
<button onClick="{{{{ {act} }}}}" aria-label="{teks}" style="position: absolute; left: {x}px; top: 604px; width: 272px; height: 216px">
<svg aria-hidden="true" width="272" height="216" viewBox="0 0 272 216" style="position: absolute; left: 0; top: 0"><g filter="url(#tg)"><g class="sapa">{T('translate(34 0) scale(.72)',DOK)}</g>{T('translate(8 116)',PAPAN())}{C(20,154,11,w=4)}{C(250,154,11,w=4)}</g></svg>
<span style="position: absolute; left: 34px; top: 118px; width: 204px; height: 72px; display: flex; align-items: center; justify-content: center; font-size: 27px; font-weight: 700; color: #FFFFFF">{teks}</span></button>'''
SAPU=lambda w,c:f'<svg aria-hidden="true" width="{w}" height="76" viewBox="0 0 260 76" preserveAspectRatio="none" style="position: absolute; left: 0; top: 0"><path d="M4 8C70 2 170 7 253 4L257 24L251 70C170 75 70 69 7 73L2 46Z" fill="{c}"></path></svg>'
def tombol(t,x,y,w,c,act,extra=''): return f'<button onClick="{{{{ {act} }}}}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: 76px; {extra}">{SAPU(w,c)}<span style="position: relative; display: flex; height: 76px; align-items: center; justify-content: center; font-size: 27px; font-weight: 700; color: #FFFFFF">{t}</span></button>'
VIDEO=f'''<div style="position: absolute; left: 922px; top: 28px; width: 210px; height: 280px"><svg aria-hidden="true" width="230" height="300" viewBox="-10 -10 230 300" style="position: absolute; left: -10px; top: -10px"><g filter="url(#tg)">{P('M0 2L210 0L208 281L2 279Z',GY)}{P('M8 9L203 8L201 272L10 271Z',w=2.5)}</g></svg><p style="position: absolute; left: 26px; bottom: 26px; width: 164px; margin: 0; font-size: 22px; line-height: 1.25">Video BISINDO akan direkam bersama teman Tuli</p></div>'''
KUNING='<sc-if value="{{ bantu }}"><svg aria-hidden="true" width="800" height="104" viewBox="0 0 800 104" style="position: absolute; left: 26px; top: 28px"><path class="oles" d="M8 14C200 4 560 12 786 8L794 40L784 96C560 100 220 92 14 98L4 60Z" fill="#FFD84D"></path></svg></sc-if>'
CSS='''body{margin:0}
button{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer;text-align:left}
button:focus-visible,a:focus-visible{outline:4px solid #10161D;outline-offset:3px}
a{color:#0B46C4}a:hover{color:#062C80}
@keyframes gores{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes goyang{0%,100%{transform:rotate(0)}20%{transform:rotate(-2.2deg)}45%{transform:rotate(1.8deg)}70%{transform:rotate(-1deg)}}
@keyframes goyang2{0%,100%{transform:rotate(0)}20%{transform:rotate(-2.2deg)}45%{transform:rotate(1.8deg)}70%{transform:rotate(-1deg)}}
@keyframes muncul{from{transform:scale(.6);opacity:0}70%{transform:scale(1.04)}}
@keyframes oles{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes jatuh{from{transform:translateY(-170px)}70%{transform:translateY(0)}84%{transform:translateY(-18px)}}
@keyframes kedip{0%,100%{opacity:1}50%{opacity:0}}
@keyframes angguk{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.gores{stroke-dasharray:100;animation:gores .55s ease-out}
.g1{animation:goyang .6s ease-in-out;transform-origin:50% 0}.g2{animation:goyang2 .6s ease-in-out;transform-origin:50% 0}
.muncul{animation:muncul .28s ease-out}.oles{animation:oles .4s ease-out}.jatuh{animation:jatuh .55s ease-in}
.sapa{animation:angguk .5s ease-in-out .5s 2}
@@CSS@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}'''
def page(title,body,logic,css=''): return f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&amp;display=swap" rel="stylesheet">
<style>
{CSS.replace('@@CSS',css)}
</style>
</helmet>
<div style="position: relative; width: 1180px; height: 820px; box-sizing: border-box; background: #FFFFFF; color: {I}; font-family: Andika, Verdana, sans-serif; overflow: hidden">
<svg aria-hidden="true" width="0" height="0" style="position: absolute">{DEFS}</svg>
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1180,"height":820}}}}'>
{logic}
</script>
</body>
</html>
'''
H1=lambda t:KUNING+f'<h1 style="position: absolute; left: 48px; top: 34px; margin: 0; font-size: 68px; line-height: 1.2; font-weight: 700; letter-spacing: -0.02em; white-space: nowrap">{t}</h1>'
HELP=tombol('Belum mengerti',48,720,252,BL,'tanya')
LANTAI=f'<svg aria-hidden="true" width="1180" height="70" viewBox="0 0 1180 70" style="position: absolute; left: 0; top: %dpx"><g filter="url(#tg)">{P("M-10 30C300 24 700 36 1190 28",w=4)}</g></svg>'

# ---------- 1 MULAI
body_=P('M80 196C74 226 70 256 66 300H234C230 256 226 226 220 196Z','#FFFFFF')
bust=lambda m,extra,t='translate(23 6) scale(.8)',b=None,pre='':T(t,pre+(b or T('translate(8 7)',F('M80 196C74 226 70 256 66 300H234C230 256 226 226 220 196Z',BW))+body_+kaw([(104,236),(150,232),(196,236)]))+kepala(m)+extra)
termo=P('M14 60C14 48 36 48 36 60V150C50 162 46 190 25 190C4 190 0 162 14 150Z','#FFFFFF')+C(25,170,10,BL,BL,1)+P('M25 164V92',st=BL,w=9,x='class="naik" pathLength="100"')
sinar=lambda d:P(d,st=BL,w=7,x='class="kedip"')
KEL=[('Demam',bust('nyeri2',lengan((228,244),(284,206),(196,50)),'translate(40 6) scale(.8)')+T('translate(10 14)',termo)),
 ('Batuk',bust('batuk',lengan((226,250),(262,262),(174,146)),'translate(40 6) scale(.8)')+sinar('M62 96L26 84M58 116H18M64 136L32 152')),
 ('Sakit perut',bust('nyeri2',lengan((86,218),(48,300),(124,326))+lengan((214,218),(252,300),(178,332))+P('M188 268C150 252 92 268 90 318C88 366 140 384 182 370C222 356 226 300 196 276C178 262 150 260 132 266',st=BL,w=9,x='class="gores" pathLength="100"'),'translate(59 4) scale(.56)',daster())),
 ('Sakit kepala',bust('nyeri2',lengan((74,248),(8,196),(92,72))+lengan((226,248),(292,196),(208,72)),'translate(23 26) scale(.76)')+sinar('M138 22V2M98 32L84 14M178 32L192 14')),
 ('Muntah atau diare',bust('batuk',F('M140 128Q150 134 160 128L166 236H134Z','#8D9BA8')+P('M86 214H214L200 300H100Z','#FFFFFF')+P('M86 214H214',w=8))),
 ('Lainnya',bust('biasa','','translate(-14 6) scale(.8)')+T('translate(186 12)',P('M6 4H92V64H48L28 84V64H6Z','#FFFFFF')+f'<g class="kedip" fill="{BL}"><circle cx="28" cy="34" r="6.500"></circle><circle cx="49" cy="34" r="6.500"></circle><circle cx="70" cy="34" r="6.500"></circle></g>'))]
tiles=''
for i,(n,a) in enumerate(KEL):
    x,y=36+(i%3)*290,136+(i//3)*286
    tiles+=f'''<button onClick="{{{{ k{i}.pilih }}}}" aria-pressed="{{{{ k{i}.on }}}}" style="position: absolute; left: {x}px; top: {y}px; width: 280px; height: 276px"><svg class="{{{{ k{i}.kls }}}}" aria-hidden="true" width="280" height="226" viewBox="0 0 287 226" style="position: absolute; left: 0; top: 0; overflow: hidden"><g filter="url(#tg)">{a}</g></svg><span style="position: absolute; left: 24px; top: 224px; font-size: 29px; white-space: nowrap; font-weight: 700; color: {BL}">{n}</span><svg aria-hidden="true" width="240" height="16" viewBox="0 0 240 16" style="position: absolute; left: 22px; top: 262px"><sc-if value="{{{{ k{i}.on }}}}"><path class="gores" pathLength="100" d="M4 9C60 3 130 13 230 6" fill="none" stroke="{BL}" stroke-width="9" stroke-linecap="round"></path></sc-if></svg></button>'''
mulai=H1('{{ judul }}')+VIDEO+tiles+f'''
<button onClick="{{{{ gawat }}}}" style="position: absolute; left: 922px; top: 338px; width: 214px; height: 214px; color: #FFFFFF"><svg aria-hidden="true" width="214" height="214" viewBox="0 0 214 214" style="position: absolute; left: 0; top: 0"><path d="M6 8C70 2 150 8 208 4L212 90L206 206C140 212 70 206 8 210L2 110Z" fill="#B3151B"></path></svg><span style="position: absolute; left: 22px; top: 14px; font-size: 42px; font-weight: 700">Gawat</span><span style="position: absolute; left: 18px; top: 74px; font-size: 22px; line-height: 1.25">Sulit bernapas<br>Nyeri dada<br>Pingsan<br>Berdarah banyak</span></button>'''+HELP+f'''
<p style="position: absolute; left: 330px; top: 728px; width: 270px; margin: 0; font-size: 19px; line-height: 1.3; color: #40515B">Prototipe. Data fiktif, bukan petunjuk pengobatan.</p>
<sc-if value="{{{{ siap }}}}"><a class="muncul" href="Bicara.dc.html" style="position: absolute; left: 640px; top: 720px; width: 200px; height: 76px; text-decoration: none">{SAPU(200,BL)}<span style="position: relative; display: flex; height: 76px; align-items: center; justify-content: center; font-size: 27px; font-weight: 700; color: #FFFFFF">Lanjut</span></a></sc-if>'''+dokter('Dokter','tanya')+f'''
<sc-if value="{{{{ darurat }}}}"><div class="oles" role="alert" style="position: absolute; inset: 0; background: #B3151B; color: #FFFFFF; padding: 120px 64px; box-sizing: border-box"><p style="margin: 0; font-size: 104px; line-height: 1.08; font-weight: 700; letter-spacing: -0.02em">Tetap di sini.<br>Petugas<br>segera datang.</p><button onClick="{{{{ aman }}}}" style="margin-top: 56px; height: 76px; padding: 0 36px; background: #FFFFFF; color: #B3151B; font-size: 28px; font-weight: 700">Petugas sudah datang</button></div></sc-if>'''
lm='''class Component extends DCLogic {
state = { pilih: -1, n: 0, bantu: false, gawat: false };
renderVals() {
const s = this.state, out = {
judul: s.bantu ? 'Mari kita lihat lagi.' : 'Apa yang Anda rasakan?', bantu: s.bantu, siap: s.pilih >= 0, darurat: s.gawat,
tanya: () => this.setState({ bantu: !s.bantu, n: s.n + 1 }), gawat: () => this.setState({ gawat: true }), aman: () => this.setState({ gawat: false }) };
for (let i = 0; i < 6; i++) out['k' + i] = { on: s.pilih === i, kls: s.pilih === i || s.bantu ? (s.n % 2 ? 'g1' : 'g2') : 'diam', pilih: () => this.setState({ pilih: i, n: s.n + 1, bantu: false }) };
return out;
}
}'''
cssm='.kedip{animation:kedip .7s ease-in-out .3s 3}@keyframes naik{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.naik{stroke-dasharray:100;animation:naik 1.2s ease-out .3s}\n'
open('Mulai.dc.html','w').write(page('Mulai',mulai,lm,cssm))

# ---------- 2 BICARA
S=1.03; BX,BY=286,146
muka=''.join(f'<sc-if value="{{{{ m_{k} }}}}">{v}</sc-if>' for k,v in MUKA.items() if k!='batuk')
bu=G(KAKI+tgn(-1)+tgn(1)+daster(),'filter="url(#tg)"')+f'<g filter="url(#tg)"><sc-if value="{{{{ depan }}}}">{kepala("",raw=muka)}</sc-if><sc-if value="{{{{ belakang }}}}">{F(KER,I)}{P("M84 172C112 192 188 192 216 172M118 40C104 70 104 110 116 140M182 40C196 70 196 110 184 140",st="#FFFFFF",w=3)}</sc-if></g>'
ring='<sc-if value="{{ adaTanda }}"><g transform="{{ tandaPos }}"><path class="gores" pathLength="100" d="M22 -36C-14 -52 -50 -22 -44 12C-38 48 14 54 38 26C58 0 40 -40 4 -44" fill="none" stroke="#0B46C4" stroke-width="9" stroke-linecap="round"></path></g></sc-if>'
days=''
for i in range(14):
    d=14+i; x,y=14+(i%7)*60,84+(i//7)*66
    days+=f'<button onClick="{{{{ h{d}.pilih }}}}" aria-label="Sejak tanggal {d}" aria-pressed="{{{{ h{d}.on }}}}" style="position: absolute; left: {x}px; top: {y}px; width: 60px; height: 66px"><span style="position: absolute; inset: 3px; background: {BL}; transform-origin: 100% 50%; transform: scaleX({{{{ h{d}.isi }}}}); transition: transform .22s ease-out {{{{ h{d}.tunda }}}}s"></span><span style="position: relative; display: flex; height: 66px; align-items: center; justify-content: center; font-size: 29px; font-weight: 700; color: {{{{ h{d}.warna }}}}; transition: color .2s">{d}</span></button>'
hari=''.join(f'<span style="width: 60px; text-align: center">{t}</span>' for t in ['Sen','Sel','Rab','Kam','Jum','Sab','Min'])
kal=f'''<div class="{{{{ kLama }}}}" style="position: absolute; left: 634px; top: 344px; width: 448px; height: 226px; opacity: {{{{ oLama }}}}; transition: opacity .3s; visibility: {{{{ vLama }}}}"><svg aria-hidden="true" width="468" height="246" viewBox="-10 -14 468 246" style="position: absolute; left: -10px; top: -14px"><g filter="url(#tg)">{T('translate(7 7)',F('M0 0H448V222H0Z',BW))}{P('M0 0H448V222H0Z','#FFFFFF')}{F('M0 0H448V46H0Z',I)}{P('M110 -8V16M338 -8V16',w=9)}</g></svg>
<p style="position: absolute; left: 20px; top: 6px; margin: 0; font-size: 24px; font-weight: 700; color: #FFFFFF">Desember</p><div aria-hidden="true" style="position: absolute; left: 14px; top: 50px; display: flex; font-size: 22px">{hari}</div>{days}</div>
<p aria-live="polite" style="position: absolute; left: 634px; top: 590px; margin: 0; font-size: 44px; line-height: 1.1; font-weight: 700; color: {BL}; visibility: {{{{ vLama }}}}">{{{{ tLama }}}}</p>'''
skala=''
for i,v in enumerate([10,8,6,4,2,0]):
    skala+=f'<button onClick="{{{{ s{v}.pilih }}}}" aria-label="Sakit {v} dari 10" aria-pressed="{{{{ s{v}.on }}}}" style="position: absolute; left: 0; top: {i*74}px; width: 168px; height: 74px"><span style="position: absolute; left: 92px; top: 14px; font-size: 36px; line-height: 46px; font-weight: 700; color: {BL}">{v}</span></button>'
gelas=f'''<div class="{{{{ kSakit }}}}" style="position: absolute; left: 48px; top: 190px; width: 168px; height: 460px; opacity: {{{{ oSakit }}}}; transition: opacity .3s"><div style="position: absolute; left: 10px; top: 6px; width: 56px; height: 432px; overflow: hidden"><div style="position: absolute; left: 0; bottom: 0; width: 56px; height: 432px; background: {BL}; transform-origin: 50% 100%; transform: scaleY({{{{ isi }}}}); transition: transform .5s cubic-bezier(.3,1.4,.6,1)"></div></div><svg aria-hidden="true" width="90" height="464" viewBox="-6 -6 90 464" style="position: absolute; left: -6px; top: -6px"><g filter="url(#tg)">{P('M8 2L10 444H66L70 2')}{P(''.join(f'M50 {37+i*74}H66' for i in range(6)),w=4)}</g></svg>{skala}</div>'''
def kartu(k,t,x,y): return f'<button onClick="{{{{ b_{k}.pilih }}}}" style="position: absolute; left: {x}px; top: {y}px; width: 252px; height: 84px; padding: 0 20px; background: {{{{ b_{k}.bg }}}}; color: {{{{ b_{k}.fg }}}}; font-size: 26px; white-space: nowrap; font-weight: 700">{t}</button>'
balon=f'''<sc-if value="{{{{ balon }}}}"><div class="muncul" style="position: absolute; left: 574px; top: 296px; width: 580px; height: 318px; transform-origin: 80% 100%; color: #4A1B02"><svg aria-hidden="true" width="600" height="360" viewBox="-8 -8 600 360" style="position: absolute; left: -8px; top: -8px"><g filter="url(#tg)">{P('M2 4C180 -2 400 6 576 0L580 300C540 306 510 304 478 304L452 342L436 304C280 300 140 308 4 302Z',OW,OR,5)}</g></svg>
<p style="position: absolute; left: 28px; top: 18px; margin: 0; font-size: 30px">"{{{{ dengar }}}}"</p>{kartu('tubuh','Di mana?',26,74)}{kartu('lama','Berapa lama?',298,74)}{kartu('sakit','Seberapa sakit?',26,168)}{kartu('alergi','Alergi obat?',298,168)}
<a href="Pulang.dc.html" style="position: absolute; left: 28px; top: 256px; height: 44px; font-size: 25px; font-weight: 700; color: #7A2E05">Jelaskan obat</a></div></sc-if>'''
def yt(k,t,x,d): return f'<button onClick="{{{{ a_{k}.pilih }}}}" aria-pressed="{{{{ a_{k}.on }}}}" class="muncul" style="position: absolute; left: {x}px; top: 356px; width: 152px; height: 214px"><svg aria-hidden="true" width="152" height="150" viewBox="0 0 152 150" style="position: absolute; left: 0; top: 0"><g filter="url(#tg)"><path d="M10 12L142 8L146 140L6 144Z" fill="{{{{ a_{k}.bg }}}}" stroke="{I}" stroke-width="5" stroke-linejoin="round"></path><path d="{d}" fill="none" stroke="{{{{ a_{k}.fg }}}}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"></path></g></svg><span style="position: absolute; left: 8px; top: 156px; font-size: 26px; white-space: nowrap; font-weight: 700; color: {BL}">{t}</span></button>'
alergi=f'<sc-if value="{{{{ alergi }}}}">{yt("ya","Ya",616,"M42 80L68 106L112 48")}{yt("tidak","Tidak",780,"M48 48L104 104M104 48L48 104")}{yt("tt","Tidak tahu",944,"M50 58C50 28 102 28 102 58C102 78 76 76 76 94M76 116V117")}</sc-if>'
bicara=H1('{{ judul }}')+VIDEO+gelas+LANTAI%700+f'''
<div style="position: absolute; left: {BX}px; top: {BY}px; width: 309px; height: 606px; opacity: {{{{ oTubuh }}}}; transition: opacity .3s"><div class="{{{{ kTubuh }}}}" style="position: absolute; inset: 0"><div style="position: absolute; inset: 0; transform: scaleX({{{{ putar }}}}); transition: transform .25s ease-in-out"><svg role="img" aria-label="Gambar tubuh untuk menunjuk bagian yang sakit" width="309" height="606" viewBox="0 0 300 588" style="overflow: visible">{bu}</svg></div></div>
<button onClick="{{{{ tunjuk }}}}" aria-label="Tunjuk bagian tubuh yang sakit" style="position: absolute; inset: 0; cursor: crosshair"></button><svg aria-hidden="true" width="309" height="606" viewBox="0 0 300 588" style="position: absolute; left: 0; top: 0; overflow: visible; pointer-events: none">{ring}</svg></div>
<p style="position: absolute; left: 232px; top: 648px; margin: 0; font-size: 22px; line-height: 1.15">{{{{ kiriLayar }}}}<br>Anda</p><p style="position: absolute; left: 592px; top: 648px; margin: 0; font-size: 22px; line-height: 1.15">{{{{ kananLayar }}}}<br>Anda</p>
<button onClick="{{{{ balik }}}}" style="position: absolute; left: 600px; top: 726px; height: 64px; font-size: 25px; font-weight: 700; color: {BL}">{{{{ tBalik }}}}</button>
<p aria-live="polite" style="position: absolute; left: 600px; top: 156px; width: 300px; margin: 0; font-size: 44px; line-height: 1.1; font-weight: 700; color: {BL}">{{{{ tTubuh }}}}</p>'''+kal+alergi+balon+HELP+dokter('Dokter bicara','bicara')
lb='''class Component extends DCLogic {
state = { aktif: 'tubuh', n: 0, tanda: null, sejak: 0, sakit: -1, alergi: '', bantu: false, balon: false, punggung: false, putar: 1 };
bagian(x, y) {
const b = this.state.punggung, sisi = (x < 150) !== b ? 'kanan' : 'kiri', t = Math.abs(x - 150) < 26 ? '' : ' ' + sisi;
if (y < 150) return 'Kepala';
if (y < 196) return b ? 'Tengkuk' : 'Leher';
if (y < 400 && (x < 68 || x > 232)) return 'Tangan ' + sisi;
if (y < 262) return (b ? 'Punggung' : 'Dada') + t;
if (y < 372) return (b ? 'Pinggang' : 'Perut') + t;
if (y < 420) return 'Pinggul ' + sisi;
return (y < 480 ? 'Lutut ' : 'Kaki ') + sisi;
}
renderVals() {
const s = this.state, w = s.n % 2 ? 'g1' : 'g2', set = (o) => this.setState({ n: s.n + 1, bantu: false, balon: false, ...o });
const Q = { tubuh: 'Di mana yang sakit?', lama: 'Sejak kapan sakitnya?', sakit: 'Seberapa sakit?', alergi: 'Pernah alergi obat?' };
const D = { tubuh: 'Di mana sakitnya, Bu?', lama: 'Udah berapa lama, Bu?', sakit: 'Sakit banget nggak, Bu?', alergi: 'Pernah alergi obat, Bu?' };
const ada = { tubuh: !!s.tanda, lama: s.sejak > 0, sakit: s.sakit >= 0, alergi: !!s.alergi };
const usul = ['tubuh', 'lama', 'sakit', 'alergi'].find((k) => !ada[k]) || 'alergi';
const o = (k) => s.aktif === k ? 1 : ada[k] ? 0.75 : 0.4;
const m = s.bantu ? 'bingung' : s.sakit < 0 ? 'biasa' : s.sakit < 2 ? 'senyum' : s.sakit < 4 ? 'biasa' : s.sakit < 8 ? 'nyeri1' : 'nyeri2';
const out = {
judul: s.bantu ? 'Mari kita lihat lagi.' : Q[s.aktif], bantu: s.bantu, balon: s.balon, dengar: D[usul],
oTubuh: s.aktif === 'tubuh' ? 1 : 0.85, oLama: o('lama'), oSakit: o('sakit'), vLama: s.aktif === 'alergi' ? 'hidden' : 'visible', alergi: s.aktif === 'alergi',
kTubuh: s.aktif === 'tubuh' && s.bantu ? w : 'diam', kLama: s.aktif === 'lama' ? w : 'diam', kSakit: s.aktif === 'sakit' ? w : 'diam',
depan: !s.punggung, belakang: s.punggung, putar: s.putar, tBalik: s.punggung ? 'Lihat depan' : 'Lihat belakang',
kiriLayar: s.punggung ? 'Kiri' : 'Kanan', kananLayar: s.punggung ? 'Kanan' : 'Kiri',
adaTanda: !!s.tanda && s.tanda.b === s.punggung, tandaPos: s.tanda ? 'translate(' + s.tanda.x + ' ' + s.tanda.y + ')' : '', tTubuh: s.tanda ? s.tanda.t : '',
tLama: s.sejak ? (28 - s.sejak === 1 ? 'Hari ini' : (28 - s.sejak) + ' hari') : '', isi: s.sakit < 0 ? 0 : 0.072 + s.sakit * 0.0856,
tanya: () => this.setState({ bantu: !s.bantu, balon: false, n: s.n + 1 }), bicara: () => this.setState({ balon: !s.balon, bantu: false }),
balik: () => { this.setState({ putar: 0 }); setTimeout(() => this.setState({ putar: 1, punggung: !s.punggung }), 240); },
tunjuk: (e) => {
const r = e.currentTarget.getBoundingClientRect(), k = e.detail === 0;
const x = Math.round(k ? 150 : (e.clientX - r.left) / r.width * 300), y = Math.round(k ? 310 : (e.clientY - r.top) / r.height * 588);
set({ aktif: 'tubuh', tanda: null });
setTimeout(() => this.setState({ tanda: { x, y, b: s.punggung, t: this.bagian(x, y) } }), 20);
}
};
for (const k of ['biasa', 'senyum', 'nyeri1', 'nyeri2', 'bingung']) out['m_' + k] = m === k;
for (const k in Q) out['b_' + k] = { pilih: () => set({ aktif: k }), bg: k === usul ? '#A33F08' : '#FFFFFF', fg: k === usul ? '#FFFFFF' : '#4A1B02' };
for (let d = 14; d < 28; d++) { const on = s.sejak > 0 && d >= s.sejak; out['h' + d] = { on, isi: on ? 1 : 0, tunda: on ? (27 - d) * 0.05 : 0, warna: on ? '#FFFFFF' : '#10161D', pilih: () => this.setState({ aktif: 'lama', sejak: d, bantu: false }) }; }
for (const v of [0, 2, 4, 6, 8, 10]) out['s' + v] = { on: s.sakit === v, pilih: () => this.setState({ aktif: 'sakit', sakit: v, bantu: false }) };
for (const k of ['ya', 'tidak', 'tt']) out['a_' + k] = { on: s.alergi === k, bg: s.alergi === k ? '#0B46C4' : '#FFFFFF', fg: s.alergi === k ? '#FFFFFF' : '#0B46C4', pilih: () => this.setState({ alergi: k, bantu: false }) };
return out;
}
}'''
open('Bicara.dc.html','w').write(page('Bicara',bicara,lb))

# ---------- 3 PULANG
pil=lambda c='#FFFFFF':C(24,24,20,c,w=4)+P('M12 30L36 18',w=4)
PIL=f'<svg aria-hidden="true" width="56" height="56" viewBox="-4 -4 56 56">{pil()}</svg>'
sky=[('#D5E1FB',I,'Pagi',0),('#A9C3F7',I,'Siang',1),('#062C80','#FFFFFF','Malam',2)]
zona=''
for bg,fg,t,i in sky:
    lum=[P('M250 176C250 128 330 128 330 176','#FFFFFF')+P('M290 118V102M244 138L232 126M336 138L348 126',w=6),C(306,64,30,w=5)+P('M306 20V8M306 120V108M262 64H250M362 64H350M275 33L267 25M337 33L345 25M275 95L267 103M337 95L345 103',w=6),P('M300 28A38 38 0 1 0 340 84A34 34 0 0 1 300 28Z','#FFFFFF',I,4)+'<g fill="#FFFFFF"><circle cx="236" cy="40" r="4"></circle><circle cx="352" cy="36" r="4"></circle><circle cx="366" cy="120" r="4"></circle></g>'][i]
    meja=P('M-10 230H404',st=I,w=6)+F('M-10 233H404V320H-10Z','#FFFFFF')+P('M44 246Q48 270 84 270H124Q160 270 164 246Z','#FFFFFF')+P('M36 246H172',w=6)+P('M190 248V274M186 248V257M194 248V257',w=3)
    zona+=f'''<button onClick="{{{{ z{i}.taruh }}}}" aria-label="Taruh satu tablet untuk {t.lower()}" style="position: absolute; left: {i*394}px; top: 316px; width: {394 if i<2 else 392}px; height: 296px; background: {bg}; color: {fg}; overflow: hidden"><svg aria-hidden="true" width="394" height="306" viewBox="0 0 394 306" style="position: absolute; left: 0; top: 0"><g filter="url(#tg)">{lum}{T('translate(32 72) scale(.72)',kepala('',raw=f'<sc-if value="{{{{ paham }}}}">{MUKA["senyum"]}</sc-if><sc-if value="{{{{ belumPaham }}}}">{MUKA["biasa"]}</sc-if>'))}{meja}</g></svg><span style="position: absolute; left: 24px; top: 12px; font-size: 38px; font-weight: 700">{t}</span><span style="position: absolute; left: 212px; top: 237px; display: flex; gap: 2px"><sc-for list="{{{{ z{i}.pil }}}}" as="p" hint-placeholder-count="0"><span class="jatuh" style="display: block; width: 56px; height: 56px">{PIL}</span></sc-for><sc-if value="{{{{ z{i}.contoh }}}}"><span class="muncul" style="display: block; width: 50px; height: 50px; border: 5px dashed {OR}; border-radius: 50%; box-sizing: border-box; background: #FFFFFF"></span></sc-if></span></button>'''
strip=f'''<div style="position: absolute; left: 48px; top: 150px; width: 830px; height: 150px; visibility: {{{{ vObat }}}}"><svg aria-hidden="true" width="330" height="150" viewBox="0 0 330 150" style="position: absolute; left: 0; top: 0"><g filter="url(#tg)">{T('translate(6 6)',F('M4 12L322 6L326 138L2 142Z',GY))}{P('M4 12L322 6L326 138L2 142Z','#FFFFFF')}</g></svg><div style="position: absolute; left: 26px; top: 14px; width: 290px; display: grid; grid-template-columns: repeat({{{{ kolomPil }}}}, minmax(0, 1fr)); row-gap: 4px"><sc-for list="{{{{ sisa }}}}" as="q" hint-placeholder-count="6"><span style="display: block; width: {{{{ lebarPil }}}}px; height: 46px; opacity: {{{{ q.o }}}}; transition: opacity .2s">{PIL.replace('width="56" height="56"','width="100%" height="46"')}</span></sc-for></div><p style="position: absolute; left: 26px; top: 82px; margin: 0; font-size: 27px; font-weight: 700">Obat Contoh A</p>
<p style="position: absolute; left: 372px; top: 22px; margin: 0; font-size: 34px; line-height: 1.3; font-weight: 700">untuk demam<br>sesudah makan</p></div>'''
kasur=P('M6 40V128M210 84V128M6 108H210V84M6 88H210')+P('M14 88C14 62 62 62 64 88Z','#FFFFFF')+T('translate(6 6)',F('M66 86C76 48 150 44 208 84Z',BW))+P('M66 88C76 48 150 44 208 88Z','none')+T('translate(4 44) rotate(-12) scale(.3)',kepala('senyum'))
k30=P('M4 10H124V126H4Z','#FFFFFF')+F('M4 10H124V38H4Z',I)+P('M34 2V18M94 2V18',w=7)
rencana=f'''<sc-if value="{{{{ paham }}}}"><div class="muncul" style="position: absolute; left: 48px; top: 150px; width: 860px; height: 150px; font-size: 30px; line-height: 1.25; font-weight: 700"><svg aria-hidden="true" width="220" height="150" viewBox="0 0 220 150" style="position: absolute; left: 0; top: 0"><g filter="url(#tg)">{kasur}</g></svg><p style="position: absolute; left: 234px; top: 34px; margin: 0">Istirahat<br>di rumah</p><svg aria-hidden="true" width="130" height="136" viewBox="0 0 130 136" style="position: absolute; left: 440px; top: 6px"><g filter="url(#tg)">{k30}</g><path class="gores" pathLength="100" d="M86 50C50 38 26 62 32 92C38 120 88 124 100 94C108 68 84 48 58 52" fill="none" stroke="{BL}" stroke-width="7" stroke-linecap="round"></path></svg><span style="position: absolute; left: 480px; top: 58px; font-size: 44px; line-height: 1">30</span><p style="position: absolute; left: 592px; top: 34px; margin: 0; white-space: nowrap">Kembali Rabu<br>jika masih sakit</p></div></sc-if>'''
pulang=H1('{{ judul }}')+VIDEO+strip+rencana+zona+f'<svg aria-hidden="true" width="1180" height="320" viewBox="0 0 1180 320" style="position: absolute; left: 0; top: 310px; pointer-events: none"><g filter="url(#tg)">{P("M-10 6C300 2 800 10 1190 5M-10 302C300 298 800 306 1190 301M394 6V302M788 6V302",w=5)}</g></svg>'+HELP+f'''<sc-if value="{{{{ bisaCek }}}}">{tombol('Sudah',340,720,180,BL,'cek').replace('<button ','<button class="muncul" ',1)}</sc-if><sc-if value="{{{{ bisaKosong }}}}"><button onClick="{{{{ kosong }}}}" style="position: absolute; left: 552px; top: 726px; height: 64px; font-size: 25px; font-weight: 700; color: {BL}">Ambil semua tablet</button></sc-if><sc-if value="{{{{ salah }}}}"><button class="muncul" onClick="{{{{ kosong }}}}" style="position: absolute; left: 340px; top: 720px; width: 300px; height: 76px">{SAPU(300,OR)}<span style="position: relative; display: flex; height: 76px; align-items: center; justify-content: center; font-size: 26px; font-weight: 700; color: #FFFFFF">Sudah dijelaskan</span></button></sc-if>'''+f'<sc-if value="{{{{ paham }}}}"><a class="muncul" href="Mulai.dc.html" style="position: absolute; left: 340px; top: 720px; width: 200px; height: 76px; text-decoration: none">{SAPU(200,BL)}<span style="position: relative; display: flex; height: 76px; align-items: center; justify-content: center; font-size: 27px; font-weight: 700; color: #FFFFFF">Selesai</span></a></sc-if>'+dokter('Dokter bicara','jelas')
lp='''class Component extends DCLogic {
state = { z: [0, 0, 0], tahap: 'taruh', bantu: false };
renderVals() {
const s = this.state, benar = [1, 1, 1], jml = s.z[0] + s.z[1] + s.z[2], salah = s.tahap === 'salah', paham = s.tahap === 'paham';
const out = {
judul: paham ? 'Kita sudah sepaham.' : salah || s.bantu ? 'Mari kita lihat lagi.' : 'Kapan minum obatnya?', bantu: salah || s.bantu, salah, paham, belumPaham: !paham, vObat: paham ? 'hidden' : 'visible',
bisaCek: s.tahap === 'taruh' && jml > 0, bisaKosong: s.tahap === 'taruh' && jml > 0,
sisa: [0, 1, 2, 3, 4, 5].map((i) => ({ o: i < 6 - jml ? 1 : 0.12 })),
cek: () => this.setState({ tahap: s.z.every((v, i) => v === benar[i]) ? 'paham' : 'salah', bantu: false }),
kosong: () => this.setState({ z: [0, 0, 0], tahap: 'taruh', bantu: false }), tanya: () => this.setState({ bantu: !s.bantu }), jelas: () => this.setState({ bantu: !s.bantu })
};
s.z.forEach((v, i) => { out['z' + i] = { pil: Array.from({ length: v }, (_, k) => ({ k })), contoh: (salah || s.bantu) && !paham && v === 0,
taruh: () => { if (s.tahap === 'taruh' && jml < 6 && v < 3) { const z = s.z.slice(); z[i]++; this.setState({ z, bantu: false }); } } }; });
return out;
}
}'''
open('Pulang.dc.html','w').write(page('Obat dan pulang',pulang,lp))
