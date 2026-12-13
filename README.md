# quest-deadline-guardian

Penjaga tenggat quest berbasis **GenLayer**: sebuah Intelligent Contract yang memastikan quest benar-benar selesai sebelum tenggat, dengan menilai bukti penyelesaian yang tidak terstruktur memakai validator AI.

## Masalah

Platform quest dan bounty sering kesulitan memverifikasi dua hal sekaligus: apakah pekerjaan benar-benar selesai sesuai syarat, dan apakah selesai sebelum tenggat. Bukti penyelesaian biasanya berupa tautan, tangkapan layar, atau deskripsi bebas yang tidak bisa dinilai kontrak pintar biasa, sehingga keputusan akhir sering bergantung pada satu penilai manusia yang bisa terlambat atau bias.

## Cara kerja di GenLayer

1. Penyelenggara membuat quest berisi syarat penyelesaian, tenggat, dan hadiah yang dikunci di Intelligent Contract.
2. Peserta mengirim bukti penyelesaian (tautan hasil kerja, deskripsi, atau berkas) sebelum tenggat.
3. Saat tenggat tercapai — atau saat bukti diajukan — validator AI GenLayer menilai apakah bukti memenuhi syarat quest dan apakah waktu pengajuan masih dalam batas.
4. Para validator mencapai konsensus melalui Optimistic Democracy GenLayer. Jika lolos, hadiah dilepas ke peserta; jika terlambat atau tidak memenuhi syarat, hadiah dikembalikan ke penyelenggara.
5. Setiap keputusan dicatat on-chain beserta alasan singkatnya, sehingga dapat diaudit semua pihak.

## Fitur utama

- Verifikasi bukti penyelesaian yang tidak terstruktur langsung di dalam kontrak.
- Penegakan tenggat yang otomatis dan tidak bergantung pada penilai tunggal.
- Masa tenggang (grace period) dan aturan keterlambatan yang dapat dikonfigurasi per quest.
- Catatan keputusan transparan: status `ON_TIME`, `LATE`, atau `INCOMPLETE` beserta alasannya.

## Status

Proyek ini adalah rancangan Intelligent Contract GenLayer. Implementasi kontrak dan antarmuka pengguna akan ditambahkan pada tahap berikutnya.
