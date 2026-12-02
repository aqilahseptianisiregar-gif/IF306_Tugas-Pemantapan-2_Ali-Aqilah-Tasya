# TP2 CPL2 Jaringan Komputer: Client-Server Echo dan Tanggal-Waktu

Tim: Muhammad Ali Hizbullah (250121055), Aqilah Septiani Siregar (250121054), Tasya Aulia Ramadhani (250121057)
Kampus: STMIK Pelita Nusantara

## Isi repositori
- `src/server.py`: server TCP, melayani ECHO dan TIME
- `src/client.py`: client TCP, mengirim perintah dan menampilkan balasan
- `docs/rancangan.md`: paradigma, pilihan transport, dan cara penemuan alamat soket
- `docs/pembagian_kontribusi.md`: pembagian tugas per anggota
- `docs/catatan_ai.md`: catatan penggunaan AI
- `tests/catatan_uji.md`: skenario uji dan hasilnya

## Cara menjalankan (Python 3.8+)
1. Jalankan server: `python src/server.py --port 5050`
2. Di terminal lain, minta waktu: `python src/client.py time`
3. Kirim teks untuk di-echo: `python src/client.py echo halo dunia`
4. Dari mesin lain dalam jaringan yang sama: `python src/client.py --host <IP-server> time`

Protokol: pesan teks satu baris, diakhiri karakter newline, dikirim lewat TCP.
