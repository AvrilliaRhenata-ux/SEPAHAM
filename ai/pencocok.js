// Pencocokan ucapan dokter dengan kartu, memakai MiniLM di peramban.
//
// Prototipe memanggil window.SEPAHAM_AI(ucapan, kartu) setiap kali dokter selesai bicara atau mengetik.
// Hasilnya daftar { id, skor } dari yang paling cocok. Layar menampilkan paling banyak tiga, dan dokter yang memilih.
// Daftar kosong berarti "Belum ada kartunya".
//
// Model (sekitar 118 MB) diunduh dari Hugging Face saat pertama dibuka, lalu disimpan peramban.
// Ucapan diproses di perangkat ini. Selama model belum siap, atau gagal dimuat, prototipe memakai kata kunci.

const PUSTAKA = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
const MODEL = 'Xenova/paraphrase-multilingual-MiniLM-L12-v2';
const VERSI_MODEL = '2c4055b12046f11709e9df2c122e59ffbdc2f900';
const BATAS = 0.6; // skor tertinggi di bawah ini dianggap tidak ada kartu yang cocok

// Kata santai dibakukan karena model lebih mengenal bahasa Indonesia baku.
const BAKU = {
  udah: 'sudah', nggak: 'tidak', enggak: 'tidak', gak: 'tidak', ga: 'tidak', kayak: 'seperti', gimana: 'bagaimana',
  kerasa: 'terasa', ngerokok: 'merokok', pas: 'saat', gitu: '',
  gini: 'begini', bikin: 'membuat', banget: 'sekali', aja: 'saja'
};

// Sapaan dan tanda baca dibuang karena tidak mengubah maksud pertanyaan.
function rapikan(teks) {
  const kata = teks.toLowerCase().replace(/[^\p{L}\p{N}\s-]/gu, ' ').trim().split(/\s+/);
  while (kata.length > 1 && /^(bu|pak|mas|mbak|dik|ya)$/.test(kata.at(-1))) kata.pop();
  return kata.map((k) => Object.hasOwn(BAKU, k) ? BAKU[k] : k).filter(Boolean).join(' ') || teks;
}

// MiniLM sering menganggap "memperingan" dan "memperberat" mirip, padahal berlawanan.
// Jika kalimat hanya memuat kata dari satu arah, topik arah itu mendapat skor yang lebih tinggi dari keduanya.
const MERINGANKAN = /memperingan|meringankan|reda|mendingan|berkurang|mengurangi|membaik|lebih (baik|enak|nyaman)|enakan/;
const MEMPERBERAT = /memperberat|memberat|parah|memburuk|tambah|makin/;

function luruskanArah(teks, skor) {
  const r = MERINGANKAN.test(teks), b = MEMPERBERAT.test(teks);
  if (r === b) return;
  const tinggi = Math.max(skor.ringan, skor.perberat), rendah = Math.min(skor.ringan, skor.perberat);
  skor.ringan = r ? tinggi : rendah;
  skor.perberat = r ? rendah : tinggi;
}

async function siapkan() {
  const [{ pipeline, env }, topik] = await Promise.all([
    import(PUSTAKA),
    fetch(new URL('variasi.json', import.meta.url)).then((r) => { if (!r.ok) throw new Error('variasi.json: ' + r.status); return r.json(); })
  ]);
  env.allowLocalModels = false;
  const model = await pipeline('feature-extraction', MODEL, { revision: VERSI_MODEL, dtype: 'q8', device: 'wasm' });
  const vektor = async (teks) => (await model(rapikan(teks), { pooling: 'mean', normalize: true })).data;
  for (const t of topik) {
    t.vektor = [];
    for (const kalimat of t.kalimat) t.vektor.push(await vektor(kalimat));
  }

  window.SEPAHAM_AI = async (ucapan, kartu) => {
    const v = await vektor(ucapan), skor = {};
    // Vektor sudah dinormalkan, jadi hasil kali titik sama dengan cosine similarity.
    for (const t of topik) skor[t.topik] = Math.max(...t.vektor.map((w) => w.reduce((n, x, i) => n + x * v[i], 0)));
    luruskanArah(rapikan(ucapan), skor);
    const urut = topik.map((t) => ({ id: t.kartu, skor: skor[t.topik] })).sort((a, b) => b.skor - a.skor);
    // Topik dengan "kartu": null dikenali, tetapi halamannya belum ada di prototipe.
    if (urut[0].skor < BATAS || !urut[0].id) return [];
    const ada = new Set(kartu.map((k) => k.id)), hasil = new Map();
    for (const u of urut) if (ada.has(u.id) && !hasil.has(u.id)) hasil.set(u.id, u);
    return [...hasil.values()].slice(0, 3);
  };
}

siapkan().then(
  () => console.info('SEPAHAM: MiniLM siap.'),
  (e) => console.warn('SEPAHAM: MiniLM gagal dimuat, memakai kata kunci.', e)
);
