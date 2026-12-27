// Aturan kata kunci: kalau ada kata ini, muncul kartu ini. Daftarnya di ai/kartu.json (KATA_KARTU, disisipkan oleh jadi.py).
// "pasti" memastikan kartunya diusulkan, "mungkin" hanya petunjuk lemah.
// "minum obat" berarti dua kata berurutan. "obat + gatal" berarti keduanya ada di kalimat, urutannya bebas.
const KATA_BAKU = { udah: 'sudah', nggak: 'tidak', enggak: 'tidak', gak: 'tidak', ga: 'tidak', tak: 'tidak', ngga: 'tidak', kayak: 'seperti', kaya: 'seperti', gimana: 'bagaimana', dimana: 'di mana', kemana: 'ke mana', gini: 'begini', pas: 'saat', ketika: 'saat', waktu: 'saat', kalo: 'kalau', brp: 'berapa', lagi2: 'terus', aja: 'saja', sama2: 'sama' };
const rapikanKata = (t) => (t.toLowerCase().match(/[a-z0-9]+/g) || []).flatMap((k) => (Object.hasOwn(KATA_BAKU, k) ? KATA_BAKU[k] : k).split(' '));
const samaKata = (t, x) => t === x || (x.length > 3 && t.startsWith(x));
const adaFrasa = (kata, f) => { const p = f.split(' '); return kata.some((_, i) => p.every((x, j) => i + j < kata.length && samaKata(kata[i + j], x))); };
const adaAturan = (kata, a) => a.split(' + ').every((f) => adaFrasa(kata, f));
// Aturan yang lebih rinci (lebih banyak kata) menang atas yang umum.
const cocokKata = (kata) => KATA_KARTU.map((k) => {
const kena = k.pasti.filter((a) => adaAturan(kata, a)), lemah = k.mungkin.filter((a) => adaAturan(kata, a)).length;
return { id: k.id, pasti: kena.length > 0, skor: Math.max(0, ...kena.map((a) => a.split(/ \+ | /).length)) * 10 + kena.length * 2 + lemah };
}).filter((k) => k.skor > 0).sort((a, b) => b.skor - a.skor);
class Component extends DCLogic {
kosongan(awal) {
return { hal: awal, asal: 'mulai', n: 0, bantu: false, balon: false, gawat: false, pilih: -1, aktif: 'tubuh', tanda: null, sejak: 0, sakit: -1, alergi: '', punggung: false, putar: 1,
gr: 'rasa', rasa: -1, pola: -1, picu: -1, rw: 'dahulu', dahulu: [], keluarga: [], sosial: [], ucap: '', pesan: '', diam: false, mendengar: false,
pena: 0, dasar: 0, gores: [], menggores: false, alat: 0, izin: {}, hasilAlat: {}, hasil: '', plan: [0, 1], cek: '', cekUlang: 0, z: [0, 0, 0], tahap: 'taruh', obatUlang: 0, resep: [1, 1, 1], simpan: 0, kata: 0, kataHidup: 5, kataKeluarga: 7, dariAI: null, urut: null, tahan: false, alergiDicek: null, topik: 'ringan', jawab: {} };
}
constructor(p) { super(p); this.state = this.kosongan((p && p.awal) || 'mulai'); if (p && p.contoh) Object.assign(this.state, this.contoh(p.awal)); this.dikte = null; }
contoh(h) { return { pilih: 0, tanda: { x: 150, y: 84, b: false, t: 'Kepala' }, sejak: h === 'alat' ? 0 : 25, sakit: h === 'alat' ? -1 : 4, alergi: h === 'bicara' || h === 'alat' ? '' : 'tidak', rasa: 3, pola: 1, picu: 1, gr: 'rasa', dahulu: ['Darah tinggi'], keluarga: ['Ibu'], sosial: ['Rumah jauh'], dasar: 2, izin: { 1: 'boleh' }, hasilAlat: { 1: 'napas bersih' }, alat: 1, hasil: 'Anda demam. Paru-paru Anda baik.', cek: h === 'catatan' ? 'paham' : '', z: h === 'obat' ? [1, 1, 0] : [0, 0, 0], tahap: h === 'catatan' ? 'paham' : 'taruh', balon: h === 'alat', hal: h === 'alat' ? 'bicara' : h }; }
componentDidMount() {
(async () => { try {
const d = window.claude && window.claude.use ? await window.claude.use('dictation') : this.suaraPeramban(); if (!d) return;
d.onFinal((x) => { this.setState({ ucap: x.text.trim(), diam: true }); this.tanyaAI(x.text.trim()); }); d.onState((x) => { if (x.state === 'idle') this.setState({ mendengar: false }); });
this.dikte = d; this.setState({ mik: true });
} catch (e) { this.dikte = null; } })();
}
async tanyaAI(ucapan) {
const f = window.SEPAHAM_AI; if (!f || !ucapan) return;
try { const h = await f(ucapan, this.kartu.map(([id, pertanyaan]) => ({ id, pertanyaan }))); if (Array.isArray(h) && this.state.ucap.trim() === ucapan) this.setState({ dariAI: { ucapan, id: h.map((x) => x.id || x) } }); } catch (e) { console.warn('AI tidak menjawab, memakai kata kunci.', e); }
}
suaraPeramban() {
const S = window.SpeechRecognition || window.webkitSpeechRecognition; if (!S) return null;
const r = new S(); let final = () => {}, status = () => {}; r.lang = 'id-ID';
r.onresult = (e) => final({ text: e.results[e.results.length - 1][0].transcript }); r.onend = () => status({ state: 'idle' });
return { onFinal: (f) => { final = f; }, onState: (f) => { status = f; }, start: async () => r.start(), stop: () => r.stop() };
}
// Urutan pilihan pada cek rencana. Jawaban benar (1) selalu pindah tempat supaya tidak bisa dihafal.
acakUrut() {
const lama = this.state.urut, semua = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].filter((u) => !lama || u.indexOf(1) !== lama.indexOf(1));
return semua[Math.floor(Math.random() * semua.length)];
}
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
const s = this.state, w = s.n % 2 ? 'g1' : 'g2', H = s.hal;
const KEL = ['Demam', 'Batuk', 'Sakit perut', 'Sakit kepala', 'Muntah atau diare', 'Lainnya'], RASA = ['Seperti ditusuk', 'Melilit', 'Perih', 'Tertekan'], POLA = ['Terus-menerus', 'Hilang timbul', 'Makin parah'], PICU = ['Saat makan', 'Saat bergerak', 'Saat berbaring'];
const DAH = ['Gula', 'Darah tinggi', 'Asma', 'Operasi'], KLG = ['Ayah', 'Ibu', 'Saudara', 'Anak'], SOS = ['Tinggal sendiri', 'Merokok', 'Sulit biaya', 'Rumah jauh'], ALAT = ['Suhu', 'Napas', 'Perut', 'Mulut'], PLAN = ['Minum obat', 'Istirahat', 'Banyak minum', 'Periksa darah', 'Ke rumah sakit'], WKT = ['pagi', 'siang', 'malam'];
// Pertanyaan tambahan. "satu" berarti hanya satu jawaban; selain itu boleh lebih dari satu. Urutannya sama dengan TANYA di app.py.
const TANYA = {
ringan: { judul: 'Apa yang meringankan?', pilihan: ['Istirahat', 'Minum obat', 'Makan', 'Tidak ada'] },
penyerta: { judul: 'Ada keluhan lain?', pilihan: ['Demam', 'Batuk', 'Sakit kepala', 'Mual atau muntah', 'Sesak napas', 'Tidak ada'] },
pernah: { judul: 'Pernah seperti ini?', satu: true, pilihan: ['Pernah', 'Baru kali ini', 'Tidak tahu'] },
obat_lain: { judul: 'Sedang minum obat?', pilihan: ['Dari dokter', 'Beli sendiri', 'Jamu', 'Tidak ada'] },
kerja: { judul: 'Apa pekerjaan Anda?', satu: true, pilihan: ['Sawah atau kebun', 'Pabrik', 'Kantor', 'Berdagang', 'Di rumah', 'Tidak bekerja'] },
hidup: { judul: 'Makan dan tidurnya?', pilihan: ['Makan seperti biasa', 'Makan sedikit', 'Tidur nyenyak', 'Sulit tidur'] },
hamil: { judul: 'Mungkin sedang hamil?', satu: true, pilihan: ['Ya', 'Tidak', 'Tidak tahu'] } };
const jwb = (k) => s.jawab[k] || [], ada = (k) => jwb(k).length > 0, kecil = (k) => jwb(k).map((t) => t.toLowerCase()).join(', ');
const set = (o) => this.setState({ n: s.n + 1, bantu: false, balon: false, ...o }), ke = (h, o) => set({ hal: h, asal: H === 'catatan' ? s.asal : H, ucap: '', ...o });
// Halaman obat ditahan dulu kalau ada hal yang bisa memengaruhi pilihan obat. Dokter tetap boleh lanjut.
const INGAT = [s.alergi !== 'tidak' && ({ ya: 'Pasien punya alergi obat.', tt: 'Pasien tidak tahu punya alergi obat atau tidak.' }[s.alergi] || 'Alergi obat belum ditanyakan.'),
{ Ya: 'Pasien mungkin hamil.', 'Tidak tahu': 'Pasien tidak tahu sedang hamil atau tidak.', 'Tidak mau jawab': 'Pertanyaan hamil tidak dijawab.' }[jwb('hamil')[0]],
ada('obat_lain') && !jwb('obat_lain').includes('Tidak ada') && 'Sedang minum obat: ' + kecil('obat_lain') + '.'].filter(Boolean), tIngat = INGAT.join(' ');
const keObat = () => !tIngat || s.alergiDicek === tIngat ? ke('obat') : set({ tahan: true });
const JATAH = s.resep[0] + s.resep[1] + s.resep[2] > 6 ? 9 : 6;
const KARTU = [
['tubuh', 'Di mana yang sakit?', !!s.tanda, () => ke('bicara', { aktif: 'tubuh' })],
['lama', 'Sejak kapan sakitnya?', s.sejak > 0, () => ke('bicara', { aktif: 'lama' })],
['sakit', 'Seberapa sakit?', s.sakit >= 0, () => ke('bicara', { aktif: 'sakit' })],
['rasa', 'Rasanya seperti apa?', s.rasa >= 0, () => ke('rasa', { gr: 'rasa' })],
['pola', 'Sakitnya terus-menerus?', s.pola >= 0, () => ke('rasa', { gr: 'pola' })],
['picu', 'Kapan bertambah sakit?', s.picu >= 0, () => ke('rasa', { gr: 'picu' })],
['ringan', 'Apa yang meringankan?', ada('ringan'), () => ke('tanya', { topik: 'ringan' })],
['penyerta', 'Ada keluhan lain?', ada('penyerta'), () => ke('tanya', { topik: 'penyerta' })],
['pernah', 'Pernah seperti ini?', ada('pernah'), () => ke('tanya', { topik: 'pernah' })],
['alergi', 'Pernah alergi obat?', !!s.alergi, () => ke('bicara', { aktif: 'alergi' })],
['obat_lain', 'Sedang minum obat?', ada('obat_lain'), () => ke('tanya', { topik: 'obat_lain' })],
['dahulu', 'Punya penyakit lama?', s.dahulu.length > 0, () => ke('riwayat', { rw: 'dahulu' })],
['keluarga', 'Keluarga ada yang sakit sama?', s.keluarga.length > 0, () => ke('riwayat', { rw: 'keluarga' })],
['sosial', 'Bagaimana di rumah?', s.sosial.length > 0, () => ke('riwayat', { rw: 'sosial' })],
['kerja', 'Apa pekerjaan Anda?', ada('kerja'), () => ke('tanya', { topik: 'kerja' })],
['hidup', 'Makan dan tidurnya?', ada('hidup'), () => ke('tanya', { topik: 'hidup' })],
['hamil', 'Mungkin sedang hamil?', ada('hamil'), () => ke('tanya', { topik: 'hamil' })],
['periksa', 'Boleh saya periksa?', Object.keys(s.izin).length > 0, () => ke('periksa')],
['keluhan', 'Apa yang Anda rasakan?', s.pilih >= 0, () => ke('mulai')]];
const kata = rapikanKata(s.ucap), cocok = kata.length ? cocokKata(kata) : [];
// Kartu hamil tidak diusulkan sendiri. Kartunya muncul kalau dokter menanyakannya.
let U = kata.length ? cocok.map((c) => KARTU.find((k) => k[0] === c.id)) : KARTU.filter((k) => !k[2] && k[0] !== 'hamil');
if (!kata.length && !U.length) U = KARTU.slice();
this.kartu = KARTU;
// Kata yang pasti didahulukan, lalu sisanya diisi usulan AI.
if (kata.length && s.dariAI && s.dariAI.ucapan === s.ucap.trim()) U = [...new Set([...cocok.filter((c) => c.pasti).map((c) => c.id), ...s.dariAI.id])].map((id) => KARTU.find((k) => k[0] === id)).filter(Boolean);
U = U.slice(0, 3);
const muka = s.bantu ? 'bingung' : s.sakit < 0 ? 'biasa' : s.sakit < 2 ? 'senyum' : s.sakit < 4 ? 'biasa' : s.sakit < 8 ? 'nyeri1' : 'nyeri2';
const jml = s.z[0] + s.z[1] + s.z[2], salah = s.tahap === 'salah', paham = s.tahap === 'paham';
const J = {
mulai: 'Apa yang Anda rasakan?', bicara: { tubuh: 'Di mana yang sakit?', lama: 'Sejak kapan sakitnya?', sakit: 'Seberapa sakit?', alergi: 'Pernah alergi obat?' }[s.aktif],
rasa: { rasa: 'Rasanya seperti apa?', pola: 'Terus-menerus?', picu: 'Kapan bertambah sakit?' }[s.gr], riwayat: { dahulu: 'Punya penyakit lama?', keluarga: 'Siapa yang sakit sama?', sosial: 'Bagaimana di rumah?' }[s.rw],
tanya: TANYA[s.topik].judul, gambar: 'Gambar bersama', periksa: 'Boleh saya periksa?', jelas: s.cek === 'paham' ? 'Kita sudah sepaham.' : s.cek ? 'Apa rencana setelah ini?' : 'Ini hasilnya.', obat: paham ? 'Kita sudah sepaham.' : 'Kapan minum obatnya?', catatan: '' };
const lagi = s.bantu || (H === 'obat' && salah) || (H === 'jelas' && s.cek === 'salah');
const redup = (akt, ada) => akt ? 1 : ada ? 0.75 : 0.4;
const nama = s.plan.map((i, k) => k ? PLAN[i].toLowerCase() : PLAN[i]).join(' dan ');
// Klip isyarat makan dan tidur, bapak dan ibu, hanya di halaman yang menanyakannya.
const klipHidup = H === 'tanya' && s.topik === 'hidup', klipKeluarga = H === 'riwayat' && s.rw === 'keluarga';
const out = {
judul: lagi ? 'Mari kita lihat lagi.' : J[H], bantu: lagi, balon: s.balon, darurat: s.gawat, adaVideo: H !== 'gambar' && H !== 'catatan' && H !== 'obat' && H !== 'mulai' && !klipHidup && !klipKeluarga, klipHidup, klipKeluarga, adaJudul: H !== 'catatan', adaBantu: H !== 'catatan',
tanya: () => this.setState({ bantu: !s.bantu, balon: false, n: s.n + 1 }), bicara: () => this.setState({ balon: !s.balon, bantu: false }), tutupBalon: () => this.setState({ balon: false }),
gawat: () => this.setState({ gawat: true }), aman: () => this.setState({ gawat: false }), siap: s.pilih >= 0, keBicara: () => ke('bicara'),
ucap: s.ucap, ketik: (e) => { clearTimeout(this.jeda); this.setState({ ucap: e.target.value, diam: false }); this.jeda = setTimeout(() => { this.setState({ diam: true }); this.tanyaAI(this.state.ucap.trim()); }, 700); }, adaMik: !!s.mik, tMik: s.mendengar ? 'Berhenti' : 'Bicara', lebarUcap: s.mik ? 540 : 708, takAda: s.diam && kata.length > 0 && !U.length,
mik: () => { if (!this.dikte) return; if (s.mendengar) { this.dikte.stop(); return; } this.setState({ mendengar: true, ucap: '' }); this.dikte.start({ language: 'id' }).catch(() => this.setState({ mendengar: false, mik: false })); },
tulisBesar: () => ke('gambar', { pesan: s.ucap.trim() }),
oTubuh: s.aktif === 'tubuh' ? 1 : 0.85, oLama: redup(s.aktif === 'lama', s.sejak > 0), oSakit: redup(s.aktif === 'sakit', s.sakit >= 0), vLama: s.aktif === 'alergi' ? 'hidden' : 'visible', alergi: s.aktif === 'alergi',
kTubuh: s.aktif === 'tubuh' && s.bantu ? w : 'diam', kLama: s.aktif === 'lama' ? w : 'diam', kSakit: s.aktif === 'sakit' ? w : 'diam',
depan: !s.punggung, belakang: s.punggung, putar: s.putar, tBalik: s.punggung ? 'Lihat depan' : 'Lihat belakang', kiriLayar: s.punggung ? 'Kiri' : 'Kanan', kananLayar: s.punggung ? 'Kanan' : 'Kiri',
adaTanda: !!s.tanda && s.tanda.b === s.punggung, tandaDepan: !!s.tanda && !s.tanda.b, tandaPos: s.tanda ? 'translate(' + s.tanda.x + ' ' + s.tanda.y + ')' : 'translate(0 0)', tTubuh: s.tanda ? s.tanda.t : '', tKeluhan: s.pilih >= 0 ? KEL[s.pilih] : '',
tLama: s.sejak ? (s.sejak === 27 ? 'Hari ini' : (28 - s.sejak) + ' hari') : '', isi: s.sakit < 0 ? 0 : 0.072 + s.sakit * 0.0856,
balik: () => { this.setState({ putar: 0 }); setTimeout(() => this.setState({ putar: 1, punggung: !this.state.punggung }), 240); },
tunjuk: (e) => { const r = e.currentTarget.getBoundingClientRect(), k = e.detail === 0, x = Math.round(k ? 150 : (e.clientX - r.left) / r.width * 300), y = Math.round(k ? 310 : (e.clientY - r.top) / r.height * 588); set({ aktif: 'tubuh', tanda: null }); setTimeout(() => this.setState({ tanda: { x, y, b: s.punggung, t: this.bagian(x, y) } }), 20); },
oRasa: redup(s.gr === 'rasa', s.rasa >= 0), oPola: redup(s.gr === 'pola', s.pola >= 0), oPicu: redup(s.gr === 'picu', s.picu >= 0),
oDahulu: redup(s.rw === 'dahulu', s.dahulu.length), oKeluarga: redup(s.rw === 'keluarga', s.keluarga.length), oSosial: redup(s.rw === 'sosial', s.sosial.length),
dKosong: () => set({ rw: 'dahulu', dahulu: ['Tidak ada'] }), fKosong: () => set({ rw: 'keluarga', keluarga: ['Tidak ada'] }), oLewat: () => set({ rw: 'sosial', sosial: ['Tidak mau menjawab'] }),
pesan: s.pesan, goresan: s.gores, tTubuhG: s.dasar === 1, tPerutG: s.dasar === 2, tDadaG: s.dasar === 3,
mulaiGores: (e) => { const t = this.titik(e); try { e.currentTarget.setPointerCapture(e.pointerId); } catch (x) {} this.setState({ menggores: true, gores: s.gores.concat({ c: s.pena ? '#A33F08' : '#0B46C4', d: 'M' + t + 'l0.1 0' }) }); },
lanjutGores: (e) => { if (!this.state.menggores) return; const g = this.state.gores.slice(), a = g.length - 1; g[a] = { c: g[a].c, d: g[a].d + 'L' + this.titik(e) }; this.setState({ gores: g }); }, akhirGores: () => this.setState({ menggores: false }),
batalGores: () => this.setState({ gores: s.gores.slice(0, -1) }), hapusGores: () => this.setState({ gores: [], pesan: '' }),
bolehPeriksa: s.izin[s.alat] === 'boleh', hasilAlat: s.hasilAlat[s.alat] || '', isiHasil: (e) => this.setState({ hasilAlat: { ...s.hasilAlat, [s.alat]: e.target.value } }),
hasil: s.hasil, isiDiagnosis: (e) => this.setState({ hasil: e.target.value }), susunRencana: !s.cek, cekRencana: s.cek === 'tanya' || s.cek === 'salah', rencanaPaham: s.cek === 'paham', tRencana: nama, tanyaRencana: () => { if (s.plan.length) set({ cek: 'tanya', urut: this.acakUrut() }); }, keObat: () => s.plan.includes(0) ? keObat() : ke('catatan'),
tahan: s.tahan, tanyaDulu: s.tahan && !s.alergi, sudahDitanya: s.tahan && !!s.alergi, tTahan: tIngat, uTahan: tIngat.length > 105 ? 23 : tIngat.length > 50 ? 27 : 38, hamilLewat: () => set({ jawab: { ...s.jawab, hamil: ['Tidak mau jawab'] } }),
tanyaAlergi: () => ke('bicara', { aktif: 'alergi', tahan: false }), batalObat: () => set({ tahan: false }), tetapObat: () => ke('obat', { tahan: false, alergiDicek: tIngat }),
salah, paham, belumPaham: !paham, vObat: paham ? 'hidden' : 'visible', bisaCek: s.tahap === 'taruh' && jml > 0, bisaKosong: s.tahap === 'taruh' && jml > 0, sisa: Array.from({ length: JATAH }, (_, i) => ({ o: i < JATAH - jml ? 1 : 0.12 })), kolomPil: JATAH, lebarPil: JATAH > 6 ? 31 : 46,
cek: () => { const ok = s.z.every((v, i) => v === s.resep[i]); this.setState({ tahap: ok ? 'paham' : 'salah', obatUlang: s.obatUlang + (ok ? 0 : 1), bantu: false }); }, kosong: () => this.setState({ z: [0, 0, 0], tahap: 'taruh', bantu: false }),
kembali: () => ke(s.asal), baru: () => { this.setState({ ...this.kosongan('mulai') }); }, simpan: () => { if (s.simpan) return; this.setState({ simpan: 1 }); setTimeout(() => this.setState({ simpan: 2 }), 900); },
tSimpan: ['Data hanya ada di tablet ini.', 'Menyimpan...', 'Tersimpan. Ini simulasi, belum tersambung ke rekam medis.'][s.simpan]
};
[0, 1, 2, 3, 4].forEach((i) => { out['isy' + i] = { on: s.kata === i, garis: s.kata === i ? 'underline' : 'none', pilih: () => this.setState({ kata: i }) }; });
[[5, 'kataHidup'], [6, 'kataHidup'], [7, 'kataKeluarga'], [8, 'kataKeluarga']].forEach(([i, k]) => { out['isy' + i] = { on: s[k] === i, garis: s[k] === i ? 'underline' : 'none', pilih: () => this.setState({ [k]: i }) }; });
for (const k of ['mulai', 'bicara', 'rasa', 'riwayat', 'tanya', 'gambar', 'periksa', 'jelas', 'obat', 'catatan']) { out['h_' + k] = H === k; out['ke_' + k] = () => ke(k, k === 'jelas' && s.cek === 'salah' ? { cek: '' } : {}); }
out.ke_obat = keObat;
for (let i = 0; i < 3; i++) out['u' + i] = { ada: !!U[i], t: U[i] ? U[i][1] : '', pilih: U[i] ? U[i][3] : () => {} };
for (let i = 0; i < 6; i++) out['k' + i] = { on: s.pilih === i, kls: s.pilih === i || s.bantu ? w : 'diam', pilih: () => set({ pilih: i }) };
for (const k of ['biasa', 'senyum', 'nyeri1', 'nyeri2', 'bingung']) out['m_' + k] = muka === k;
for (let d = 14; d < 28; d++) { const on = s.sejak > 0 && d >= s.sejak; out['h' + d] = { on, isi: on ? 1 : 0, tunda: on ? (27 - d) * 0.05 : 0, warna: on ? '#FFFFFF' : '#10161D', pilih: () => this.setState({ aktif: 'lama', sejak: d, bantu: false }) }; }
for (const v of [0, 2, 4, 6, 8, 10]) out['s' + v] = { on: s.sakit === v, pilih: () => this.setState({ aktif: 'sakit', sakit: v, bantu: false }) };
for (const k of ['ya', 'tidak', 'tt']) out['a_' + k] = { on: s.alergi === k, bg: s.alergi === k ? '#0B46C4' : '#FFFFFF', fg: s.alergi === k ? '#FFFFFF' : '#0B46C4', pilih: () => this.setState({ alergi: k, bantu: false }) };
const satu = (p, list, kunci) => list.forEach((t, i) => { out[p + i] = { on: s[kunci] === i, kls: s[kunci] === i ? w : 'diam', pilih: () => set({ gr: kunci, [kunci]: i }) }; });
satu('r', RASA, 'rasa'); satu('p', POLA, 'pola'); satu('c', PICU, 'picu');
const banyak = (p, list, kunci) => list.forEach((t, i) => { const a = s[kunci], on = a.includes(t); out[p + i] = { on, kls: on ? w : 'diam', pilih: () => set({ rw: kunci, [kunci]: on ? a.filter((x) => x !== t) : a.filter((x) => !x.startsWith('Tidak')).concat(t) }) }; });
banyak('d', DAH, 'dahulu'); banyak('f', KLG, 'keluarga'); banyak('o', SOS, 'sosial');
// Jawaban yang berlawanan saling menggantikan: "Tidak ada" menghapus yang lain, begitu juga makan biasa/sedikit dan tidur nyenyak/sulit.
for (const [k, q] of Object.entries(TANYA)) { out['q_' + k] = s.topik === k; q.pilihan.forEach((t, i) => { const a = jwb(k), on = a.includes(t);
const sisa = q.satu || t === 'Tidak ada' ? [] : k === 'hidup' ? a.filter((x) => x !== q.pilihan[i ^ 1]) : a.filter((x) => x !== 'Tidak ada');
out[k + i] = { on, kls: on ? w : 'diam', pilih: () => set({ jawab: { ...s.jawab, [k]: on ? a.filter((x) => x !== t) : sisa.concat(t) } }) }; }); }
for (let i = 0; i < 4; i++) { out['t' + i] = { on: s.dasar === i, garis: s.dasar === i ? 'underline' : 'none', pilih: () => this.setState({ dasar: i }) }; out['x' + i] = { on: s.alat === i, garis: s.alat === i ? 'underline' : 'none', pilih: () => this.setState({ alat: i, bantu: false }) }; }
for (let i = 0; i < 2; i++) out['pen' + i] = { on: s.pena === i, y: s.pena === i ? 694 : 714, pilih: () => this.setState({ pena: i }) };
for (const k of ['boleh', 'tunggu']) { const on = s.izin[s.alat] === k; out['iz_' + k] = { on, bg: on ? '#0B46C4' : '#FFFFFF', fg: on ? '#FFFFFF' : '#0B46C4', pilih: () => this.setState({ izin: { ...s.izin, [s.alat]: k }, bantu: false }) }; }
PLAN.forEach((t, i) => { const on = s.plan.includes(i); out['n' + i] = { on, mini: on && s.plan.indexOf(i) < 2, kls: 'diam', pilih: () => this.setState({ plan: on ? s.plan.filter((x) => x !== i) : s.plan.concat(i).sort() }) }; });
const keliru = () => set({ cek: 'salah', cekUlang: s.cekUlang + 1, urut: this.acakUrut() });
const urut = s.urut || [0, 1, 2], LEBAR = [210, 290, 230];
const tempat = (q) => { const i = urut.indexOf(q); return i === 2 ? { x: q === 1 ? 880 : 914, y: 340 } : { x: i ? 386 + LEBAR[urut[0]] : 356, y: q === 2 ? 296 : 250 }; };
out.q0 = { on: false, kls: 'diam', pilih: keliru, ...tempat(0) }; out.q2 = { on: false, kls: 'diam', pilih: keliru, ...tempat(2) }; out.q1 = { pilih: () => set({ cek: 'paham' }), ...tempat(1) };
s.z.forEach((v, i) => { out['z' + i] = { pil: Array.from({ length: v }, (_, k) => ({ k })), contoh: lagi && !paham && v === 0 && s.resep[i] > 0, taruh: () => { if (s.tahap === 'taruh' && jml < JATAH && v < 3) { const z = s.z.slice(); z[i]++; this.setState({ z, bantu: false }); } } }; });
s.resep.forEach((v, i) => { out['resep' + i] = { n: v, ganti: () => { const r = s.resep.slice(); r[i] = (v + 1) % 4; if (!r.some(Boolean)) r[i] = 1; this.setState({ resep: r, z: [0, 0, 0], tahap: 'taruh' }); } }; });
const isi = (a) => a.filter(Boolean).join(', ') || 'Belum ditanya', AL = { ya: 'Ya', tidak: 'Tidak ada', tt: 'Tidak tahu' };
out.baris = [
['Keluhan', isi([s.pilih >= 0 && KEL[s.pilih], s.tanda && s.tanda.t.toLowerCase()])],
['Sekarang', isi([s.sejak && (28 - s.sejak) + ' hari', s.rasa >= 0 && RASA[s.rasa].toLowerCase(), s.sakit >= 0 && 'skala ' + s.sakit, s.pola >= 0 && POLA[s.pola].toLowerCase(), s.picu >= 0 && 'bertambah ' + PICU[s.picu].toLowerCase(), ada('ringan') && (jwb('ringan')[0] === 'Tidak ada' ? 'tidak ada yang meringankan' : 'lebih ringan dengan ' + kecil('ringan')), { Pernah: 'pernah seperti ini', 'Baru kali ini': 'baru kali ini', 'Tidak tahu': 'tidak tahu pernah atau tidak' }[jwb('pernah')[0]]])],
['Keluhan lain', isi([jwb('penyerta').join(', ')])],
['Dahulu', isi([s.dahulu.join(', ')])], ['Alergi obat', AL[s.alergi] || 'Belum ditanya'], ['Obat lain', isi([jwb('obat_lain').join(', ')])],
...(ada('hamil') ? [['Hamil', jwb('hamil')[0]]] : []),
['Keluarga', isi([s.keluarga.join(', ')])], ['Sosial', isi([s.sosial.join(', '), ada('kerja') && 'pekerjaan: ' + kecil('kerja'), kecil('hidup')])],
['Pemeriksaan', ALAT.map((t, i) => s.izin[i] === 'boleh' ? t + ': ' + (s.hasilAlat[i] || 'selesai') : s.izin[i] === 'tunggu' ? t + ': pasien minta menunggu' : '').filter(Boolean).join('. ') || 'Belum dilakukan'],
['Hasil', s.hasil || 'Belum ditulis'], ['Rencana', nama || 'Belum dipilih'], ['Obat', s.plan.includes(0) ? 'Obat Contoh A, ' + s.resep.map((v, i) => WKT[i] + ' ' + v).join(', ') + ', sesudah makan' : 'Tidak ada'],
['Cek rencana', s.cek === 'paham' ? (s.cekUlang ? 'Tepat setelah dijelaskan ulang ' + s.cekUlang + ' kali' : 'Tepat') : 'Belum selesai'], ['Cek obat', paham ? (s.obatUlang ? 'Tepat setelah dijelaskan ulang ' + s.obatUlang + ' kali' : 'Tepat') : 'Belum selesai']
].map(([a, b]) => ({ a, b }));
return out;
}
titik(e) { const r = e.currentTarget.getBoundingClientRect(); return Math.round((e.clientX - r.left) / r.width * 1092) + ' ' + Math.round((e.clientY - r.top) / r.height * 570); }
}
