class DCLogic {
constructor(p) { this.props = p || {}; this.state = {}; }
setState(o) { this.state = { ...this.state, ...o }; if (this._antre) return; this._antre = true; queueMicrotask(() => { this._antre = false; this._gambar(); }); }
}
const ambil = (s, p) => p.split('.').reduce((o, k) => (o == null ? o : o[k]), s), LUB = /\{\{\s*([\w$.]+)\s*\}\}/g;
function rakit(teks) { const m = [...teks.matchAll(LUB)]; if (!m.length) return null; if (m.length === 1 && m[0][0] === teks.trim()) return (s) => ambil(s, m[0][1]); return (s) => teks.replace(LUB, (_, p) => ambil(s, p) ?? ''); }
function susun(simpul) {
if (simpul.nodeType === 3) { const f = rakit(simpul.data); return () => { const n = document.createTextNode(f ? '' : simpul.data); let lama; return { n: [n], u: f && ((s) => { const v = String(f(s) ?? ''); if (v !== lama) n.data = lama = v; }) }; }; }
if (simpul.nodeType !== 1) return null;
const nama = simpul.localName, anak = [...simpul.childNodes].map(susun).filter(Boolean);
const bagian = () => anak.map((a) => a());
if (nama === 'sc-if' || nama === 'sc-for') {
const jalur = rakit(simpul.getAttribute(nama === 'sc-if' ? 'value' : 'list')), sebagai = simpul.getAttribute('as');
return () => { const jangkar = document.createComment(''); let isi = [];
return { n: [jangkar], u: (s) => { const v = jalur(s), daftar = nama === 'sc-if' ? (v ? [s] : []) : (v || []).map((x, i) => ({ ...s, [sebagai]: x, $index: i }));
while (isi.length > daftar.length) isi.pop().forEach((b) => b.lepas());
daftar.forEach((d, i) => { if (!isi[i]) { isi[i] = bagian().map(bungkus); isi[i].forEach((b) => b.u && b.u(d)); isi[i].forEach((b) => b.pasang(jangkar)); } else isi[i].forEach((b) => b.u && b.u(d)); }); }, buang: () => { isi.forEach((x) => x.forEach((b) => b.lepas())); isi = []; } }; };
}
const atr = [...simpul.attributes].map((a) => [a.name, a.value, rakit(a.value)]);
return () => { const el = document.createElementNS(simpul.namespaceURI, simpul.localName), ubah = [], tangan = {};
atr.forEach(([k, v, f]) => { if (!f) { el.setAttribute(k, v); return; }
if (/^on/.test(k)) { const ev = k.slice(2) === 'change' ? 'input' : k.slice(2); el.addEventListener(ev, (e) => tangan[k] && tangan[k](e)); ubah.push((s) => { tangan[k] = f(s); }); return; }
let lama; ubah.push((s) => { const x = f(s); if (x === lama) return; lama = x; if (k === 'value') { if (el.value !== String(x ?? '')) el.value = x ?? ''; } else el.setAttribute(k, String(x)); }); });
const b = bagian(); b.forEach((x) => x.n.forEach((y) => el.append(y))); const hidup = b.filter((x) => x.u);
return { n: [el], u: ubah.length || hidup.length ? (s) => { ubah.forEach((f) => f(s)); hidup.forEach((x) => x.u(s)); } : null }; };
}
function bungkus(b) { return { u: b.u, pasang: (j) => b.n.forEach((n) => j.before(n)), lepas: () => { if (b.buang) b.buang(); b.n.forEach((n) => n.remove()); } }; }
