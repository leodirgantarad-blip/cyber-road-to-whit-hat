```
╔══════════════════════════════════════════════════════╗
║   ██████╗██╗   ██╗██████╗ ███████╗██████╗           ║
║  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗          ║
║  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝          ║
║  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗          ║
║  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║          ║
║   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝          ║
║        >> ROAD TO WHITE HAT <<   v1.0.0              ║
╚══════════════════════════════════════════════════════╝
```

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Textual](https://img.shields.io/badge/Textual-0.50%2B-purple)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20Termux-orange)

>> Game terminal edukasi ethical hacking - 100% offline, 100% simulasi <<

---

## [*] TENTANG GAME

**CYBER :: ROAD TO WHITE HAT** adalah game terminal yang mengajak pemain belajar dasar
keamanan siber dengan cara bermain. Kamu berperan sebagai freelancer keamanan yang
menerima misi dari sejumlah klien NPC. Setiap misi berisi puzzle yang meniru tugas
nyata seperti membaca log, memecahkan cipher, menganalisis paket, dan memahami
kerentanan web, tetapi semuanya dijalankan sebagai simulasi lokal.

Game ini tidak melakukan koneksi jaringan apa pun. Tidak ada request HTTP, tidak ada
socket, tidak ada subprocess. Semua puzzle berupa logika murni yang bisa dijalankan
di laptop, server kecil, atau HP Android lewat Termux.

Tujuan utama game:

- Mengenalkan konsep dasar enkripsi, encoding, hashing, dan RSA.
- Melatih membaca log autentikasi dan mengenali pola serangan brute force.
- Memahami mengapa plaintext, input yang tidak disanitasi, dan escaping yang hilang itu berbahaya.
- Menanamkan etika: semua ilmu di sini dipakai untuk pertahanan dan tujuan legal.

---

## [*] FITUR UTAMA

- [+] TUI penuh dengan Textual dan Rich: boot screen, menu utama, hub, misi, shop, about, dan settings.
- [+] 5 klien NPC dengan avatar ASCII dan 4 ekspresi: neutral, talk, angry, happy.
- [+] 10 misi dalam 5 tier, masing-masing dua misi, mulai dari Caesar cipher sampai forensic log.
- [+] Efek typewriter pada dialog klien, spinner saat memproses jawaban, dan progress bar pada boot.
- [+] Matrix rain singkat saat boot, dibuat dengan timer Textual agar tidak memblokir UI.
- [+] Sistem kredit dan shop dengan 4 tool virtual: PasswordCracker, NetSniffer, OSINT-Suite, CryptoBreaker.
- [+] Kenaikan tier otomatis berdasarkan total kredit yang pernah didapat.
- [+] Save dan load otomatis di `~/.cyber_road/save.json` dengan penulisan atomik.
- [+] Dukungan 8 bahasa: Indonesia, English, Русский, 日本語, Español, Deutsch, Français, Português.
- [+] Menu About berisi kredit lengkap: nama, Telegram, WhatsApp, GitHub, versi, dan lisensi.
- [+] 100% offline. Tidak ada `requests`, `socket`, `urllib`, atau `subprocess`.
- [+] Dependency minimal: hanya `textual` dan `rich`. Tidak butuh pygame, numpy, atau modul C.

---

## [*] INSTALASI TERMUX

Langkah berikut sudah diuji pola instalasinya di Termux pada Android. Ketik setiap
perintah satu per satu.

```
[>] 1. Perbarui paket Termux
pkg update -y && pkg upgrade -y

[>] 2. Pasang Python, git, dan unzip
pkg install -y python git unzip

[>] 3. Ambil proyek (atau ekstrak file ZIP-nya)
git clone https://github.com/leodrigantarad-blip/cyber-road-to-white-hat.git
cd cyber-road-to-white-hat

[>] 4. Buat virtual environment dan pasang dependency
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

[>] 5. Jalankan game
python run.py
```

Alternatif setelah dependency terpasang:

```
python -m cyber_road
cyber-road          # jika pyproject sudah dipasang dengan pip install .
```

Catatan Termux:

- [?] Gunakan terminal dengan ukuran minimal 80 kolom x 24 baris agar panel tidak terpotong.
- [?] Jika tampilan kotak-kotak rusak, pastikan locale terminal memakai UTF-8.
- [?] Untuk Termux, jalankan `termux-setup-storage` jika ingin menyimpan save di folder publik.

---

## [*] CARA BERMAIN

Alur dasar game:

```
  BOOT  ──>  MAIN MENU  ──>  HUB  ──┬──>  MISSION  ──>  SOLVE  ──>  REWARD
                                    │
                                    └──>  SHOP  ──>  BUY TOOL
```

1. Pilih NEW GAME untuk memulai dari awal, atau CONTINUE untuk melanjutkan save.
2. Di HUB, pilih klien dan misi yang sudah terbuka sesuai tier-mu.
3. Baca dialog klien dan data misi yang ditampilkan.
4. Ketik jawabanmu lalu tekan ENTER atau tombol SUBMIT.
5. Gunakan HINT jika buntu. Hint tidak mengurangi kredit.
6. Jawaban benar memberi reward dan bisa menaikkan tier.
7. Gunakan kredit di SHOP untuk membeli tool. Beberapa misi mewajibkan tool tertentu.

### Tabel kontrol keyboard

```
┌──────────────┬────────────────────────────────────────────┐
│ Tombol       │ Fungsi                                     │
├──────────────┼────────────────────────────────────────────┤
│ TAB          │ Pindah fokus antar tombol dan input        │
│ ENTER        │ Pilih tombol aktif atau kirim jawaban      │
│ ESCAPE       │ Kembali ke layar sebelumnya                │
│ Panah atas/  │ Pindah item dalam daftar yang sedang fokus │
│ bawah        │                                            │
│ Ctrl+C       │ Keluar paksa dari game                     │
└──────────────┴────────────────────────────────────────────┘
```

### Simbol di antarmuka

```
[ > ]  NEW GAME       [C]  Kredit kamu
[ * ]  CONTINUE       [T2] Tier aktif
[ # ]  SETTINGS       [#]  Terkunci (tier atau tool belum tersedia)
[ ? ]  ABOUT          [+]  Sukses
[ x ]  QUIT           [-]  Gagal
[<]    KEMBALI        [?]  Hint
[>]    LANJUT         >_   Misi
@      Klien          $    Shop
```

---

## [*] ROADMAP MISI

Setiap tier berisi dua misi. Tier naik seiring total kredit yang kamu kumpulkan.

```
┌──────┬───────────────┬───────────────────┬─────────────────────────────┐
│ TIER │ NAMA TIER     │ MISI              │ TOOL DIBUTUHKAN             │
├──────┼───────────────┼───────────────────┼─────────────────────────────┤
│ T1   │ NEWBIE        │ m001 Caesar       │ -                           │
│      │               │ m002 Base64       │ -                           │
├──────┼───────────────┼───────────────────┼─────────────────────────────┤
│ T2   │ SCRIPT KIDDIE │ m003 Password Log │ -                           │
│      │               │ m004 Hash Crack   │ -                           │
├──────┼───────────────┼───────────────────┼─────────────────────────────┤
│ T3   │ BUG HUNTER    │ m005 OSINT        │ OSINT-Suite                 │
│      │               │ m006 PCAP         │ NetSniffer                  │
├──────┼───────────────┼───────────────────┼─────────────────────────────┤
│ T4   │ PENTESTER     │ m007 SQLi Sim     │ -                           │
│      │               │ m008 XSS Sim      │ -                           │
├──────┼───────────────┼───────────────────┼─────────────────────────────┤
│ T5   │ WHITE HAT     │ m009 RSA Mini     │ CryptoBreaker               │
│      │               │ m010 Forensic Log │ -                           │
└──────┴───────────────┴───────────────────┴─────────────────────────────┘
```

### Tool virtual di shop

```
┌────────────────┬───────┬──────────────────────────────────────────────┐
│ Tool           │ Harga │ Fungsi di dalam game                         │
├────────────────┼───────┼──────────────────────────────────────────────┤
│ PasswordCracker│ 200cr │ Simulasi penguji wordlist untuk password     │
│ OSINT-Suite    │ 300cr │ Simulasi pengumpul data dari sumber publik   │
│ NetSniffer     │ 400cr │ Simulasi pembaca paket teks biasa            │
│ CryptoBreaker  │ 600cr │ Simulasi toolkit untuk puzzle RSA kecil      │
└────────────────┴───────┴──────────────────────────────────────────────┘
```

### Nama tier

```
[T1] NEWBIE  >  [T2] SCRIPT KIDDIE  >  [T3] BUG HUNTER  >  [T4] PENTESTER  >  [T5] WHITE HAT
```

---

## [*] STRUKTUR PROYEK

```
cyber-road-to-white-hat/
├── README.md
├── LICENSE
├── CREDITS.md
├── requirements.txt
├── pyproject.toml
├── run.py
├── cyber_road/
│   ├── __init__.py
│   ├── __main__.py        entry point CLI
│   ├── app.py             kelas App Textual utama
│   ├── config.py          konstanta global
│   ├── save_manager.py    save dan load JSON
│   ├── i18n.py            sistem terjemahan
│   ├── animations.py      helper spinner, bar, typewriter, rain
│   ├── core/              logika inti: player, mission, client, tool
│   ├── ui/                layar dan widget Textual serta Rich
│   ├── missions/          loader dan missions.json
│   ├── clients/           loader dan clients.json
│   └── locales/           file terjemahan (id, en, dan lainnya)
└── .github/workflows/build-apk.yml
```

---

## [*] KONTRIBUSI

Kontribusi sangat diterima, terutama untuk:

- Menambah misi baru di tier yang sudah ada atau tier baru.
- Menerjemahkan teks ke bahasa lain dengan mengganti isi file di `cyber_road/locales/`.
- Memperbaiki layout di terminal kecil atau di Termux.
- Menambah test untuk logika misi dan save.

Langkah kontribusi:

```
[>] 1. Fork repository
[>] 2. Buat branch baru:  git checkout -b fitur/nama-fitur
[>] 3. Commit perubahanmu dengan pesan yang jelas
[>] 4. Buka Pull Request ke branch main
```

Aturan visual proyek: jangan pakai emoji di file apa pun. Gunakan simbol ASCII,
box-drawing, atau blok seperti yang sudah ada.

### Contoh JSON misi

Misi disimpan di `cyber_road/missions/missions.json`. Berikut contoh satu entri:

```json
{
  "id": "m011",
  "tier": 3,
  "client_id": "nadia",
  "type": "puzzle_caesar",
  "title_key": "mission.m011.title",
  "brief_key": "mission.m011.brief",
  "data": { "cipher": "IFMMP", "shift": 1 },
  "solution": "HELLO",
  "reward": 120,
  "requires_tool": null,
  "hint_key": "mission.m011.hint"
}
```

Setiap `title_key`, `brief_key`, dan `hint_key` wajib punya padanan di semua file
`locales/*.json`. Jika tidak ada di bahasa aktif, game otomatis memakai bahasa Inggris.

Field `requires_tool` bernilai `null` atau salah satu id tool: `password_cracker`,
`net_sniffer`, `osint_suite`, atau `crypto_breaker`.

Jenis puzzle yang dikenali: `puzzle_caesar`, `puzzle_base64`, `puzzle_password`,
`puzzle_hash`, `puzzle_osint`, `puzzle_pcap`, `puzzle_sqli`, `puzzle_xss`,
`puzzle_rsa`, dan `puzzle_forensic`. Tipe ini bersifat deskriptif, sedangkan pengecekan
jawaban dilakukan dengan membandingkan `solution`.

### Cara menguji data misi

```
python -c "from cyber_road.missions.loader import load_missions; m=load_missions(); print('missions:', len(m)); assert len(m)==10"
python -c "from cyber_road.clients import load_clients; c=load_clients(); print('clients:', len(c)); assert len(c)==5"
python -m json.tool cyber_road/missions/missions.json > /dev/null && echo "json ok"
```

---

## [*] BUILD APK VIA GITHUB ACTIONS

Repository ini punya workflow `.github/workflows/build-apk.yml` yang membangun APK
debug memakai buildozer.

- Trigger otomatis: setiap push ke branch `main`.
- Trigger manual: buka tab Actions, pilih "Build APK", lalu tekan "Run workflow".
- Hasil APK tersedia sebagai artifact bernama `cyber-road-to-white-hat-apk`.

Catatan: build APK memakai Python 3.10, buildozer, dan Android SDK yang diunduh
otomatis. Pengaturan Android ada di `buildozer.spec` (buat dengan `buildozer init`
jika belum ada). Build pertama bisa memakan waktu cukup lama.

---

## [*] FAQ

[?] Apakah game ini butuh internet?
Tidak. Semua berjalan lokal. Bahkan tidak ada panggilan jaringan sama sekali.

[?] Apakah ini benar-benar hacking?
Tidak. Ini simulasi. Tidak ada eksploitasi nyata, tidak ada target nyata, dan tidak
ada kode yang dijalankan ke sistem lain. Kamu hanya memecahkan puzzle di dalam game.

[?] Di mana save disimpan?
Di `~/.cyber_road/save.json`. Hapus file itu atau pakai RESET PROGRES di Settings
untuk mengulang dari awal.

[?] Kenapa jawabannya tidak sensitif huruf besar?
Pengecekan jawaban mengabaikan huruf besar/kecil dan spasi berlebih di awal atau akhir.
Namun tanda baca tetap dihitung, misalnya `Kopi!Senja2026` harus persis.

[?] Bisakah game dimainkan di Windows atau macOS?
Bisa. Cukup pasang Python 3.10 atau lebih baru, lalu jalankan `pip install -r requirements.txt`
dan `python run.py`. Gunakan Windows Terminal atau terminal modern lain agar warna dan box-drawing tampil baik.

[?] Kenapa tidak ada suara?
Versi 1.0.0 memang fokus pada teks dan animasi terminal. Suara belum termasuk dalam rencana.

[?] Bagaimana cara mengganti bahasa?
Buka SETTINGS di menu utama, lalu pilih bahasa. Perubahan langsung tersimpan.

[?] Apa yang terjadi jika file save rusak?
Game akan memakai state default dan tidak crash. Save baru akan menimpa file rusak saat progres berikutnya disimpan.

[?] Apakah boleh dipakai untuk kelas atau pelatihan?
Boleh, selama kamu mencantumkan kredit dan mengikuti lisensi MIT.

---

## [*] AUTHOR & KONTAK

```
  Nama      : Danken/Mhd.Ali
  Telegram  : @D4Leoo
  WhatsApp  : https://whatsapp.com/channel/0029Vb8XLU0ICVfk3AwgJw0C
  GitHub    : github.com/leodrigantarad-blip
```

Lihat `CREDITS.md` untuk daftar lengkap kredit dan referensi.

---

## [*] LISENSI

Proyek ini dirilis di bawah **MIT License**. Lihat file `LICENSE` untuk teks lengkap.

---

## [!] DISCLAIMER ETIKA

Game ini dibuat untuk pendidikan. Semua teknik yang muncul di dalamnya hanya simulasi
dan disederhanakan agar mudah dipahami pemula. Gunakan pengetahuan ini hanya pada
sistem yang kamu miliki atau yang sudah kamu dapat izin tertulis untuk diuji.
Mengakses sistem orang lain tanpa izin adalah tindakan ilegal di banyak negara.

Penulis tidak bertanggung jawab atas penyalahgunaan ilmu yang dipelajari dari game ini.

```
>> Be the good guy. Stay on the road to white hat. <<
```
