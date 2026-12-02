"""
Client TP2 CPL2 Jaringan Komputer.

Contoh pemakaian:
  python client.py time
  python client.py echo "halo dunia"
  python client.py --host 192.168.1.10 --port 5050 time
"""
import argparse
import socket
import sys

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5050
ENCODING = "utf-8"
TIMEOUT_DETIK = 5


def kirim_permintaan(host: str, port: int, perintah: str) -> str:
    with socket.create_connection((host, port), timeout=TIMEOUT_DETIK) as soket:
        soket.sendall((perintah + "\n").encode(ENCODING))
        pembaca = soket.makefile("r", encoding=ENCODING, newline="\n")
        balasan = pembaca.readline()
    if not balasan:
        raise ConnectionError("server menutup koneksi tanpa balasan")
    return balasan.rstrip("\r\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Client echo dan tanggal-waktu (TCP)")
    parser.add_argument("--host", default=DEFAULT_HOST, help="alamat IP server")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="port server")
    sub = parser.add_subparsers(dest="layanan", metavar="{time,echo}")
    sub.add_parser("time", help="minta tanggal dan waktu server")
    p_echo = sub.add_parser("echo", help="kirim teks untuk dikembalikan server")
    p_echo.add_argument("teks", nargs="+", help="teks yang dikirim")
    args = parser.parse_args()

    if args.layanan is None:
        parser.print_help()
        print("\nContoh: python client.py time   atau   python client.py echo halo", file=sys.stderr)
        return 1

    if args.layanan == "time":
        perintah = "TIME"
    else:
        perintah = "ECHO " + " ".join(args.teks)

    try:
        print(kirim_permintaan(args.host, args.port, perintah))
        return 0
    except (ConnectionRefusedError, socket.timeout, ConnectionError, OSError) as e:
        print(f"Gagal terhubung ke {args.host}:{args.port} -> {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
