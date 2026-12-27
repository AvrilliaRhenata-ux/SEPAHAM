# SEPAHAM

Alat bantu anamnesis bergambar untuk pasien Tuli dan dokter di puskesmas. Satu tablet diletakkan di meja dan dilihat bersama. Dokter bertanya dengan katanya sendiri, layar menampilkan gambar yang sesuai, lalu pasien menjawab dengan menunjuk.

**Status: prototipe tugas kuliah, belum diuji kepada pengguna.** Semua pasien, obat, dan percakapan di dalamnya fiktif. Jangan dipakai untuk pelayanan dan jangan diisi data pasien asli.

![Halaman Mulai](layar/01-mulai.png)

## Mencoba

Buka `index.html` di Chrome atau Edge dengan layar mendatar. Tidak perlu memasang apa pun. Fon, gambar, dan contoh isyarat sudah ada di dalam berkas itu. Dengan cara ini kartu dicari memakai kata kunci. Untuk memakai model AI, ikuti [Memasang di laptop](#memasang-di-laptop).

Tombol **Bicara** memakai fitur suara ke teks milik peramban. Peramban dapat mengirim suara ke layanan pembuatnya, jadi pakai kalimat contoh saja. Kalau tombolnya tidak muncul atau tidak berfungsi, ketik ucapannya.

## Alur

Urutan di bawah ini adalah contoh, bukan urutan wajib. Lewat **Dokter bicara**, dokter bisa membuka halaman yang diperlukan kapan saja, dan tidak semua pertanyaan harus ditanyakan.

1. Pasien menunjuk keluhan.
2. Dokter bicara atau mengetik. Sistem mengusulkan paling banyak tiga kartu, dan dokter memilih yang paling sesuai.
3. Pasien menjawab lewat gambar: letak, lama, tingkat, dan rasa sakit, alergi, serta riwayat. Kalau dokter menanyakannya, ada juga gambar untuk yang meringankan, keluhan lain, pernah sakit seperti ini, obat yang sedang diminum, pekerjaan, makan dan tidur, serta kehamilan.
4. Dokter memeriksa setelah pasien mengizinkan, lalu menjelaskan hasil dan rencananya. Keduanya bisa mencoret gambar yang sama.
5. Cek Paham rencana: pasien memilih rencana yang benar dari tiga pilihan. Letak jawabannya berpindah setiap kali ditanyakan.
6. Kalau rencananya memuat obat, pasien juga menaruh gambar tablet pada pagi, siang, dan malam. Kalau tidak, tombol **Lanjut** langsung membuka catatan.
7. Catatan tersusun untuk dokter. Tombol simpan ke rekam medis hanya simulasi.

**Pengingat sebelum obat.** Sebelum halaman obat terbuka, muncul pengingat kalau alergi obat belum ditanyakan, ada, atau tidak diketahui, kalau pasien mungkin hamil, atau kalau pasien sedang minum obat lain atau jamu. Dokter tetap bisa melanjutkan. Pengingat ini tidak memeriksa apakah obatnya aman. Kartu hamil hanya muncul kalau dokter menanyakannya.

**Jadwal obat.** Jadwal awalnya satu tablet pada pagi, siang, dan malam. Kalau berbeda, dokter mengubahnya di halaman **Catatan** sebelum pasien melakukan cek obat.

**Tombol bantuan.** Tombol **Belum mengerti** menandai bahwa pasien perlu dijelaskan lagi. Tombol **Gawat** di halaman awal menampilkan layar darurat, tetapi tidak menghubungi petugas.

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
│   ├── pencocok.js        mencocokkan ucapan dokter dengan kartu memakai MiniLM
│   ├── variasi.json       variasi kalimat untuk tiap kartu
│   └── kartu.json         daftar 19 kartu dan aturan kata kuncinya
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
├── layar/                 gambar halaman prototipe
└── dokumen/               poster dan video simulasi
```

## Cabang Git

`main` berisi versi yang sudah berjalan. Setiap perubahan dikerjakan di cabang sendiri, dicoba di http://localhost:8000, lalu digabung ke `main`.

```
git checkout main
git pull
git checkout -b nama-perubahan
```

Setelah selesai dan dicoba:

```
git add .
git commit -m "Jelaskan perubahannya"
git push -u origin nama-perubahan
```

Lalu buka repo di GitHub, klik **Compare & pull request**, dan gabungkan ke `main`.

Cabang `ai-minilm` (model AI) dan `perbaiki-cek-paham` (Cek Paham dan pengingat alergi) sudah digabung ke `main`.

## Pencocokan kartu

Kartu dicari dengan model AI [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/Xenova/paraphrase-multilingual-MiniLM-L12-v2), tanpa pelatihan ulang:

1. Suara dokter diubah menjadi teks oleh peramban, atau dokter mengetik.
2. MiniLM membandingkan makna teks itu dengan variasi kalimat di `ai/variasi.json`.
3. Paling banyak tiga kartu diusulkan. Kartu yang cocok dengan aturan "pasti" didahulukan, lalu sisanya diisi hasil MiniLM. Kalau tidak ada aturan yang cocok dan skor tertinggi MiniLM di bawah 0,60, layar menampilkan "Belum ada kartunya".
4. Dokter memilih kartunya.

Model berukuran sekitar 118 MB dan diunduh dari Hugging Face saat pertama dibuka, jadi perlu internet. Setelah itu model disimpan peramban. Ucapan dicocokkan di perangkat sendiri. Selama model belum siap atau gagal dimuat, prototipe memakai kata kunci.

Untuk menambah variasi, ubah `ai/variasi.json`, lalu muat ulang halaman. Topik dengan `"kartu": null` dianggap dikenali tetapi belum punya halaman, sehingga layar menampilkan "Belum ada kartunya".

Uji awal dilakukan saat kartunya masih 12, memakai 45 pertanyaan yang kartunya tersedia. Kartu yang benar masuk tiga usulan pada 31 pertanyaan, dibandingkan 21 dengan kata kunci. Kalimat ujinya disusun dengan bantuan AI, jadi hasilnya belum mewakili ucapan dokter.

Setelah kartunya menjadi 19 dan aturan kata kunci diperluas, uji memakai 66 pertanyaan. Kartu yang benar masuk tiga usulan pada 62 pertanyaan dengan MiniLM dan kata kunci (sebelumnya 51), dan pada 55 dengan kata kunci saja (sebelumnya 31). Dari 20 kalimat yang bukan pertanyaan anamnesis, 10 tetap memunculkan kartu saat memakai MiniLM (sebelumnya 8). Aturan lalu diperbaiki memakai kalimat uji yang sama, jadi versi terakhir perlu diuji dengan kalimat baru dari dokter.

### Aturan kata kunci

Prinsipnya: kalau ada kata ini, muncul kartu ini. Aturannya ada di `ai/kartu.json`:

| Tulisan | Arti |
|---|---|
| `"pasti"` | Kalau cocok, kartunya langsung diusulkan |
| `"mungkin"` | Petunjuk lemah, hanya dipakai kalau MiniLM belum siap atau untuk mengurutkan |
| `"minum obat"` | Kedua kata harus berurutan |
| `"obat + gatal"` | Kedua kata harus ada, urutannya bebas |

Kata yang lebih dari tiga huruf juga cocok dengan akhirannya, misalnya `alergi` cocok dengan "alerginya". Aturan yang lebih rinci menang atas yang umum. Setelah mengubah `ai/kartu.json`, jalankan `python sumber/bangun.py`.

AI tidak dipakai untuk diagnosis, dosis, atau menilai pemahaman pasien.

## Mengubah tampilan

Ubah berkas di `sumber/`, lalu jalankan:

```
python sumber/bangun.py
```

Perintah itu menulis ulang `index.html` dan hanya membutuhkan Python 3.

## Contoh isyarat BISINDO

Animasinya dibuat dengan Gemini, disunting, lalu dibandingkan secara visual dengan [kamus video Balai Bahasa Provinsi Jawa Timur](https://balaibahasajatim.kemendikdasmen.go.id/video). Gerakan *minum*, *satu*, *siang*, *makan*, *tidur*, *ibu*, dan *bapak* mirip dengan kamus. Gerakan *pagi*, *malam*, dan *dokter* belum sesuai. Klip *ibu* dibalik kiri-kanan supaya arahnya sama dengan kamus. Semuanya belum diperiksa teman Tuli, jadi jangan dipakai untuk belajar atau pelayanan.

## Tim

- Avrillia Rhenata Wijaya, NRP 5049241001
- Komang Andini Sri Budiani, NRP 5049241023

Program Studi Teknologi Kedokteran<br>
Institut Teknologi Sepuluh Nopember

Fon: [Andika](https://software.sil.org/andika/) dari SIL, lisensi OFL.
