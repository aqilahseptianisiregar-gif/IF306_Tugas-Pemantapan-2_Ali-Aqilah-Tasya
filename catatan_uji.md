# Catatan Uji Singkat

Lingkungan: Python 3, server dan client dijalankan di satu mesin (127.0.0.1:5050).
Penguji: Muhammad Ali Hizbullah 

| No | Skenario | Masukan | Hasil yang diharapkan | Hasil aktual | Status |
|---|---|---|---|---|---|
| 1 | Minta waktu | `client.py time` | tanggal-waktu server | `2026-11-30 22:57:18` | Lulus |
| 2 | Echo teks biasa | `client.py echo halo dunia` | `halo dunia` | `halo dunia` | Lulus |
| 3 | Echo teks Unicode | `client.py echo selamat pagi 👋` | teks sama | `selamat pagi 👋` | Lulus |
| 4 | Echo tanpa teks | `client.py echo` | argumen wajib, pesan bantuan | pesan `required: teks` dari argparse | Lulus |
| 5 | Perintah tidak dikenal | kirim `HELLO` | `ERROR perintah tidak dikenal`, koneksi tetap ada | sesuai | Lulus |
| 6 | Server mati | `client.py time` tanpa server | pesan gagal terhubung, kode keluar 1 | `Connection refused`, kode keluar 1 | Lulus |
| 7 | Dua client bersamaan | dua `echo` paralel | keduanya dibalas | `klien-A` dan `klien-B` | Lulus |
| 8 | Pesan panjang | echo 2000 karakter | teks utuh kembali | 2000 karakter, identik | Lulus |

