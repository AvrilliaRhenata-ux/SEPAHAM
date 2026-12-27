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

## Isi folder

| Folder | Isi |
|---|---|
| `index.html` | Prototipe yang siap dibuka |
| `ai/` | Daftar 12 kartu dan tempat memasang model pencocok |
| `sumber/` | Kode asal tampilan dan logika |
| `layar/` | Gambar sepuluh halaman |
| `isyarat/` | Enam contoh isyarat dalam bentuk GIF |
| `dokumen/` | Poster dan video simulasi |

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
python3 sumber/bangun.py
```

Perintah itu menulis ulang `index.html` dan hanya membutuhkan Python 3.

## Contoh isyarat BISINDO

Animasinya dibuat dengan Gemini, disunting, lalu dibandingkan secara visual dengan [kamus video Balai Bahasa Provinsi Jawa Timur](https://balaibahasajatim.kemendikdasmen.go.id/video). Gerakan *minum*, *satu*, dan *siang* mirip dengan kamus. Gerakan *pagi*, *malam*, dan *dokter* belum sesuai. Semuanya belum diperiksa teman Tuli, jadi jangan dipakai untuk belajar atau pelayanan.

## Tim

Avrillia Rhenata Wijaya, Andini, Ellysa, dan Raditya. Teknologi Kedokteran, Institut Teknologi Sepuluh Nopember.

Fon: [Andika](https://software.sil.org/andika/) dari SIL, lisensi OFL.
