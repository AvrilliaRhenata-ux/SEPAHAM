// Tempat model AI (misalnya MiniLM) dipasang.
//
// Prototipe memanggil window.SEPAHAM_AI(ucapan, kartu) setiap kali dokter selesai bicara atau mengetik.
//   ucapan : teks dari dokter, contoh "sakitnya sudah berapa hari"
//   kartu  : 12 kartu, bentuknya [{ id: 'lama', pertanyaan: 'Sejak kapan sakitnya?' }, ...]
// Kembalikan daftar id dari yang paling cocok. Layar menampilkan paling banyak tiga, dan dokter yang memilih.
//   return [{ id: 'lama', skor: 0.82 }, { id: 'pola', skor: 0.61 }];
// Kembalikan [] kalau tidak ada yang cukup cocok. Layar akan menampilkan "Belum ada kartunya".
//
// Selama fungsi ini belum dipasang, atau kalau modelnya gagal dimuat, prototipe memakai kata kunci.
//
// Hapus tanda komentar di bawah, lalu isi dengan kode dari demo MiniLM.
//
// window.SEPAHAM_AI = async (ucapan, kartu) => {
//   const hasil = await cocokkan(ucapan, kartu);
//   return hasil.filter((x) => x.skor >= 0.5).sort((a, b) => b.skor - a.skor);
// };
