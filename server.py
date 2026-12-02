"""
Server TP2 CPL2 Jaringan Komputer - layanan echo dan tanggal-waktu.
Protokol: TCP, pesan teks satu baris diakhiri '\n'.

Perintah yang diterima:
  ECHO <teks>  -> server membalas <teks> persis seperti yang diterima
  TIME         -> server membalas tanggal dan waktu saat ini (YYYY-MM-DD HH:MM:SS)
Lainnya        -> ERROR perintah tidak dikenal
"""
import argparse
import socket
import threading
from datetime import datetime

DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 5050
ENCODING = "utf-8"


def proses_perintah(baris: str) -> str:
    if baris == "TIME":
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if baris == "ECHO":
        return ""
    if baris.startswith("ECHO "):
        return baris[5:]
    return "ERROR perintah tidak dikenal"


def tangani_klien(koneksi: socket.socket, alamat) -> None:
    with koneksi:
        pembaca = koneksi.makefile("r", encoding=ENCODING, newline="\n")
        for baris in pembaca:
            permintaan = baris.rstrip("\r\n")
            balasan = proses_perintah(permintaan)
            koneksi.sendall((balasan + "\n").encode(ENCODING))
            print(f"[{alamat[0]}:{alamat[1]}] {permintaan!r} -> {balasan!r}")
    print(f"[{alamat[0]}:{alamat[1]}] koneksi ditutup")


def main() -> None:
    parser = argparse.ArgumentParser(description="Server echo dan tanggal-waktu (TCP)")
    parser.add_argument("--host", default=DEFAULT_HOST, help="alamat IP untuk listen")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="nomor port")
    args = parser.parse_args()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as soket_server:
        soket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        soket_server.bind((args.host, args.port))
        soket_server.listen()
        print(f"Server mendengarkan di {args.host}:{args.port} (Ctrl+C untuk berhenti)")
        try:
            while True:
                koneksi, alamat = soket_server.accept()
                threading.Thread(
                    target=tangani_klien, args=(koneksi, alamat), daemon=True
                ).start()
        except KeyboardInterrupt:
            print("\nServer dihentikan.")


if __name__ == "__main__":
    main()
