# SEPAHAM

Alat bantu anamnesis bergambar untuk pasien Tuli dan dokter di puskesmas. Satu tablet diletakkan di meja dan dilihat bersama. Dokter bertanya dengan katanya sendiri, layar menampilkan gambar yang sesuai, lalu pasien menjawab dengan menunjuk.

**Status: prototipe tugas kuliah, belum diuji kepada pengguna.** Semua pasien, obat, dan percakapan di dalamnya fiktif. Jangan dipakai untuk pelayanan dan jangan diisi data pasien asli.

![Halaman Mulai](layar/01-mulai.png)

## Mencoba

Buka `index.html` di Chrome atau Edge dengan layar mendatar. Tidak perlu memasang apa pun. Fon, gambar, dan contoh isyarat sudah ada di dalam berkas itu.

Tombol **Bicara** memakai fitur suara ke teks milik peramban. Peramban dapat mengirim suara ke layanan pembuatnya, jadi pakai kalimat contoh saja. Kalau tombolnya tidak muncul atau tidak berfungsi, ketik ucapannya.

## Alur

1. Pasien menunjuk keluhan.
2. Dokter bicara atau mengetik. Sistem mengusulkan paling banyak tiga kartu, dan dokter memilih yang paling sesuai.
3. Pasien menjawab lewat gambar: letak, lama, tingkat, dan rasa sakit, alergi, serta riwayat.
4. Dokter memeriksa dan menjelaskan. Keduanya bisa mencoret gambar yang sama.
5. Cek Paham dilakukan dua kali: pasien memilih rencana yang benar, lalu menaruh gambar tablet pada pagi, siang, dan malam.
6. Catatan tersusun untuk dokter. Tombol simpan ke rekam medis hanya simulasi.

## Memasang di laptop

Yang dibutuhkan: [Git](https://git-scm.com/downloads), [Python 3](https://www.python.org/downloads/), dan Chrome atau Edge. Tidak ada pustaka lain yang perlu dipasang.

```
git clone https://github.com/AvrilliaRhenata-ux/SEPAHAM.git
cd SEPAHAM
python -m http.server 8000
```

Lalu buka http://localhost:8000 di peramban. Di Mac atau Linux, tulis `python3`. Tekan Ctrl+C untuk berhenti.

`index.html` juga bisa dibuka dengan klik dua kali, tetapi peramban akan memblokir `ai/pencocok.js`, sehingga yang berjalan hanya kata kunci.

Tanpa Git: klik **Code > Download ZIP** di halaman repo, ekstrak, buka terminal di folder itu, lalu jalankan perintah ketiga.

## Susunan folder

```
SEPAHAM/
├── index.html             prototipe yang siap dibuka (hasil rakitan, jangan diubah langsung)
├── README.md
├── ai/
│   ├── pencocok.js        tempat memasang model AI
│   └── kartu.json         daftar 12 kartu: id, pertanyaan, kata kunci
├── sumber/                kode asal index.html
│   ├── bangun.py          merakit ulang index.html
│   ├── logika.js          alur, kartu, dan jawaban
│   ├── app.py             susunan halaman
│   ├── g_lama.py          gambar tokoh dan ikon
│   ├── jadi.py            menggabungkan semuanya menjadi satu berkas
│   ├── mesin.js           menampilkan halaman
│   ├── fon/               fon Andika
│   └── isyarat/           GIF isyarat yang tampil di prototipe
├── isyarat/               GIF isyarat ukuran penuh
├── layar/                 gambar sepuluh halaman
└── dokumen/               poster dan video simulasi
```

## Cabang Git

| Cabang | Untuk |
|---|---|
| `main` | Versi yang sudah berjalan |
| `ai-minilm` | Pemasangan model AI. Dibuat oleh yang mengerjakan, lalu digabung ke `main` setelah dicoba |

Mulai mengerjakan AI:

```
git checkout -b ai-minilm
```

Setelah mengubah `ai/pencocok.js` dan mencobanya di http://localhost:8000:

```
git add ai
git commit -m "Pasang MiniLM"
git push -u origin ai-minilm
```

Lalu buka repo di GitHub, klik **Compare & pull request**, dan gabungkan ke `main`.

## Pencocokan kartu

Saat ini kartu dicari dengan kata kunci. Model AI seperti MiniLM dapat dipasang di `ai/pencocok.js`:

1. Suara dokter diubah menjadi teks.
2. Teks dibandingkan dengan makna 12 kartu di `ai/kartu.json`.
3. Tiga kartu dengan skor tertinggi diusulkan.
4. Dokter memilih kartunya.

Kalau model belum dipasang atau gagal dimuat, prototipe kembali memakai kata kunci. AI tidak dipakai untuk diagnosis, dosis, atau menilai pemahaman pasien.

## Mengubah tampilan

Ubah berkas di `sumber/`, lalu jalankan:

```
python sumber/bangun.py
```

Perintah itu menulis ulang `index.html` dan hanya membutuhkan Python 3.

## Contoh isyarat BISINDO

Animasinya dibuat dengan Gemini, disunting, lalu dibandingkan secara visual dengan [kamus video Balai Bahasa Provinsi Jawa Timur](https://balaibahasajatim.kemendikdasmen.go.id/video). Gerakan *minum*, *satu*, dan *siang* mirip dengan kamus. Gerakan *pagi*, *malam*, dan *dokter* belum sesuai. Semuanya belum diperiksa teman Tuli, jadi jangan dipakai untuk belajar atau pelayanan.

## Tim

Avrillia Rhenata Wijaya, Andini, Ellysa, dan Raditya. Teknologi Kedokteran, Institut Teknologi Sepuluh Nopember.

Fon: [Andika](https://software.sil.org/andika/) dari SIL, lisensi OFL.
