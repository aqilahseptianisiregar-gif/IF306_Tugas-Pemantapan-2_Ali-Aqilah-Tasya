# Rancangan Program Client-Server

## 1. Paradigma komunikasi
Client-server. Server menunggu permintaan pada port yang sudah dikenal dan melayani setiap client. Client yang berinisiatif mengirim permintaan. Pola ini cocok karena layanan echo dan tanggal-waktu bersifat permintaan-balasan dan server menjadi satu titik yang diketahui semua client.

## 2. Layanan transport: TCP
Dipilih TCP dengan alasan:
- Berorientasi koneksi dan andal: data dijamin sampai dan berurutan. Layanan waktu dan echo tidak boleh kehilangan balasan secara diam-diam.
- Aliran byte: pesan dibatasi karakter newline di level aplikasi, sehingga kita tidak perlu menangani fragmentasi antar datagram seperti pada UDP.
- Kemungkinan pengiriman ulang dan urutan ditangani TCP, sehingga kode program lebih sederhana.

UDP lebih ringan dan cocok untuk permintaan kecil yang toleran terhadap kehilangan. Untuk tugas ini, keandalan lebih penting daripada kecepatan, sehingga TCP lebih sesuai.

## 3. Penemuan alamat soket (discovery)
- Server memakai port tetap (default 5050) sebagai well-known port. Alamat soket server adalah pasangan IP dan port 5050.
- Client menerima alamat IP server melalui argumen `--host` (default 127.0.0.1 untuk uji lokal). Port juga bisa diubah dengan `--port`.
- Tidak memakai DNS atau broadcast, supaya sederhana dan mudah diuji di laboratorium. Mengganti host dengan nama domain tetap bisa dilakukan jika DNS tersedia.

## 4. Protokol aplikasi
| Perintah | Balasan |
|---|---|
| `ECHO <teks>` | `<teks>` persis sama |
| `TIME` | `YYYY-MM-DD HH:MM:SS` waktu server |
| lainnya | `ERROR perintah tidak dikenal` |

Setiap pesan diakhiri `\n`. Satu koneksi bisa dipakai untuk beberapa permintaan berurutan.

## 5. Penanganan kesalahan
- Server tidak berjalan: client menampilkan pesan gagal terhubung dan keluar dengan kode 1.
- Server tidak membalas dalam 5 detik: client mengeluarkan timeout.
- Perintah tidak dikenal: server membalas `ERROR`, koneksi tetap hidup.
- Setiap koneksi ditangani satu thread, sehingga satu client lambat tidak memblokir client lain.
