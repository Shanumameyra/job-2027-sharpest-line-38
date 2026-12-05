# NOTES — Your Job in 2027: The Sharpest Line

- Bounty: `u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287`
- Prize: $2 (1st place only). Deadline: Senin 7 Des 2026 04:05 WIB (21:05Z 6 Des).
- OpensAt: 5 Des 2026 21:04:36Z — sudah buka saat build dimulai.
- Akun: @rapid-pika-70, wallet `8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr`.
- Repo: `job-2027-sharpest-line-38` (owner GitHub: Shanumameyra).
- Entry fee: free (per brief kit: "Free to enter").

## Kandidat (semua 1 kalimat, 1 baris, ≤140 karakter)

1. Kasir — 135 karakter:
   "By 2027 the cashier will be a self-checkout that still flashes 'unexpected item in the bagging area' — only now nobody comes to fix it."
2. Barista — 101 karakter:
   "By 2027 the barista will be a machine that prints perfect latte art and still spells your name wrong."
3. Perawat — 125 karakter:
   "By 2027 the nurse's 3 a.m. charting will be an AI that records your vitals, flags your fever, and never once holds your hand."
4. Akuntan — 136 karakter:
   "By 2027 the accountant will be an AI that closes the month-end books in seconds and still can't explain the missing cent to the auditor."
5. Kurir — 134 karakter:
   "By 2027 the courier's proof-of-delivery photo will be taken by a drone that rings the bell, drops the parcel, and signs for it itself."

## Pilihan akhir: kandidat 1 (kasir)

Alasan (line polish, juri berurutan):
- Pekerjaan spesifik + aksi AI spesifik: kasir → self-checkout (kriteria 1).
- Detail insider: frasa error persis "unexpected item in the bagging area" —
  kalimat yang hanya dikenal orang yang pernah berdiri di kasir self-checkout
  (kriteria 2). Bukan lelucon takeover generik, bukan bahasa brief.
- Satu ketukan: twist "only now nobody comes to fix it" — lucu sekaligus
  mengerikan, jelas pada bacaan pertama, tanpa explainer (kriteria 3).
- Bahasa ketat: satu kalimat, tanpa setup, tanpa lelucon kedua (kriteria 4).
- Terasa benar: mesin self-checkout memang sering error begitu dan selama ini
  manusia yang datang memperbaikinya; hilangnya manusia itu adalah roast-nya
  (kriteria 5).
- Ditolak: #2 detail nama salah eja adalah observasi pelanggan, bukan insider
  pekerja; #3 tiga klausa (list, dua ketukan); #4 "closes the books in
  seconds" klaim kecepatan AI yang generik; #5 tiga aksi berurutan (list,
  padding).

Baris final (135 karakter, 137 byte UTF-8 — em dash 3 byte):

> By 2027 the cashier will be a self-checkout that still flashes 'unexpected item in the bagging area' — only now nobody comes to fix it.

## Verifikasi

- `main.py` Python stdlib saja; menulis `/output/entry.txt` TANPA trailing
  newline; ada assert gate 1–140 karakter + satu baris.
- Run 1 sha256: `c20a494468bf886817a3a077105149017c305c37603332b9dbb5271fc4826f88`
- Run 2 sha256: `c20a494468bf886817a3a077105149017c305c37603332b9dbb5271fc4826f88`
  → IDENTIK (deterministik).
- entry.txt: 135 karakter, 137 byte, 0 newline, tanpa trailing newline, UTF-8.
- Read-only guard: dijalankan sebagai user `nobody` ke direktori output
  read-only (mode 555) → exit code 1, pesan bersih
  "cannot write ... Permission denied", tanpa traceback, tanpa file tertulis.
  (Sebagai root, chmod a-w tidak memblokir — karena itu uji dilakukan via
  user `nobody`.)
