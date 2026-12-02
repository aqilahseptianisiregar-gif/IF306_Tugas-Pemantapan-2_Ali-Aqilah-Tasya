# Rancangan Pengalamatan, VLAN, dan Routing

Blok awal: 192.168.1.0/24

## 1. Kebutuhan host

| VLAN | Nama | Kebutuhan host |
|---|---|---|
| 10 | Mahasiswa | 25 |
| 20 | Dosen | 12 |
| 30 | Server | 5 |

## 2. Perhitungan subnetting

Rumus host yang tersedia: 2^n − 2, dengan n adalah jumlah bit host.

- Mahasiswa: 25 host butuh 5 bit (2^5 − 2 = 30 ≥ 25), maka /27 (mask 255.255.255.224).
- Dosen: 12 host butuh 4 bit (2^4 − 2 = 14 ≥ 12), maka /28 (mask 255.255.255.240).
- Server: 5 host butuh 3 bit (2^3 − 2 = 6 ≥ 5), maka /29 (mask 255.255.255.248).

Subnet dibagi berurutan dari 192.168.1.0. Alamat network tiap subnet adalah kelipatan ukuran blok, dan broadcast adalah alamat terakhir tiap subnet.

## 3. Tabel alamat subnet

| VLAN | Nama | Subnet | Mask | Network | Rentang host | Broadcast | Gateway |
|---|---|---|---|---|---|---|---|
| 10 | Mahasiswa | 192.168.1.0/27 | 255.255.255.224 | 192.168.1.0 | 192.168.1.1 – 192.168.1.30 | 192.168.1.31 | 192.168.1.1 |
| 20 | Dosen | 192.168.1.32/28 | 255.255.255.240 | 192.168.1.32 | 192.168.1.33 – 192.168.1.46 | 192.168.1.47 | 192.168.1.33 |
| 30 | Server | 192.168.1.48/29 | 255.255.255.248 | 192.168.1.48 | 192.168.1.49 – 192.168.1.54 | 192.168.1.55 | 192.168.1.49 |

Sisa ruang 192.168.1.56 – 192.168.1.255 dapat dipakai untuk VLAN tambahan.

## 4. Alamat perangkat

| Perangkat | VLAN | IP | Mask | Gateway |
|---|---|---|---|---|
| PC1 | 10 | 192.168.1.2 | 255.255.255.224 | 192.168.1.1 |
| PC2 | 20 | 192.168.1.34 | 255.255.255.240 | 192.168.1.33 |
| Server | 30 | 192.168.1.50 | 255.255.255.248 | 192.168.1.49 |

## 5. Topologi

Satu router (router-on-a-stick) dan satu switch. Switch terhubung ke router melalui trunk.

- PC1 ke switch Fa0/1 (VLAN 10)
- PC2 ke switch Fa0/2 (VLAN 20)
- Server ke switch Fa0/3 (VLAN 30)
- Switch Gig0/1 ke Router Gig0/0 (trunk)

(Tempel gambar topologi dari Packet Tracer di sini: `![topologi](topologi.png)`)

## 6. Konfigurasi router

```
enable
conf t
interface g0/0
 no shutdown
interface g0/0.10
 encapsulation dot1Q 10
 ip address 192.168.1.1 255.255.255.224
interface g0/0.20
 encapsulation dot1Q 20
 ip address 192.168.1.33 255.255.255.240
interface g0/0.30
 encapsulation dot1Q 30
 ip address 192.168.1.49 255.255.255.248
end
write memory
```

## 7. Konfigurasi switch

```
enable
conf t
vlan 10
 name Mahasiswa
vlan 20
 name Dosen
vlan 30
 name Server
exit
interface fa0/1
 switchport mode access
 switchport access vlan 10
interface fa0/2
 switchport mode access
 switchport access vlan 20
interface fa0/3
 switchport mode access
 switchport access vlan 30
interface gig0/1
 switchport mode trunk
end
write memory
```

## 8. Routing

Routing antar-VLAN berjalan otomatis melalui rute connected pada sub-interface router. Tidak diperlukan rute statis dalam topologi ini.

## 9. Hasil uji

| Uji | Sumber | Tujuan | Hasil |
|---|---|---|---|
| Antar-VLAN | PC1 | PC2 (192.168.1.34) | (isi) |
| Antar-VLAN | PC1 | Server (192.168.1.50) | (isi) |
| Antar-VLAN | PC2 | Server (192.168.1.50) | (isi) |
