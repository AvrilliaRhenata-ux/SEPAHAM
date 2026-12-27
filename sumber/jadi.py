import re,json
kata=json.dumps([{k:v for k,v in x.items() if k!='pertanyaan'} for x in json.load(open('../ai/kartu.json',encoding='utf-8'))],ensure_ascii=False,separators=(',',':'))
d=open('SEPAHAM.dc.html',encoding='utf-8').read()
st=re.search(r'<style>(.*?)</style>',d,re.S)[1]; body=d[d.index('</helmet>')+9:d.index('</x-dc>')].strip(); lg=d[d.index("data-props='"):]; lg=lg[lg.index('>\n')+2:lg.index('</script>')]
import base64
f=''.join("@font-face{font-family:Andika;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,base64.b64encode(open(f'fon/andika-{w}.woff2','rb').read()).decode()) for w in(400,700))
open('../index.html','w',encoding='utf-8').write('''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SEPAHAM</title><style>'''+f+st+'''
html,body{height:100%;background:#fff}body{overflow:hidden;touch-action:manipulation}#meja{position:absolute;width:1180px;height:820px;transform-origin:0 0}</style></head><body><main id="meja"></main><template id="tpl">'''+body+'</template><script>\n'+open('mesin.js',encoding='utf-8').read()+'\nconst KATA_KARTU = '+kata+';\n'+lg+'''
const meja = document.getElementById('meja'), akar = [...document.getElementById('tpl').content.childNodes].map(susun).filter(Boolean).map((a) => a());
akar.forEach((b) => b.n.forEach((n) => meja.append(n)));
const app = new Component({}); app._gambar = () => { const v = app.renderVals(); akar.forEach((b) => b.u && b.u(v)); }; app._gambar(); app.componentDidMount();
const pas = () => { const w = document.documentElement.clientWidth, h = window.innerHeight, k = Math.min(w / 1180, h / 820); meja.style.transform = 'translate(' + (w - 1180 * k) / 2 + 'px,' + (h - 820 * k) / 2 + 'px) scale(' + k + ')'; };
addEventListener('resize', pas); pas();
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && app.state.balon) app.setState({ balon: false }); });
</script><script type="module" src="ai/pencocok.js"></script></body></html>''')
