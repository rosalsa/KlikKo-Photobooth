# Cara menambahkan template sendiri

1. Buat template **PNG** dengan bagian foto **transparan** (lubang). Dekorasi/frame/teks ada di bagian yang tidak transparan.
   - Jumlah lubang = jumlah foto: **1**, **2**, **3**, **4**, atau **6**.
   - Lubang boleh berbentuk persegi/rounded. Urutan foto otomatis: atas → bawah, kiri → kanan.
2. Taruh file PNG di folder ini (`public/templates/`).
3. Daftarkan di `manifest.json`:

```json
{
  "replaceBuiltin": true,
  "templates": [
    { "name": "Pinky 3", "src": "pinky-3.png" },
    { "name": "Squad 6", "src": "squad-6.png", "slots": 6 }
  ]
}
```

- Jumlah slot **terdeteksi otomatis** dari lubang transparan. `slots` hanya opsional (untuk validasi).
- Kalau deteksi kurang pas, tentukan sendiri area foto (piksel pada gambar asli):
  `"photoSlots": [{ "x": 50, "y": 150, "w": 620, "h": 400 }, ...]`
- `replaceBuiltin: true` menyembunyikan template bawaan untuk ukuran yang sudah punya template kamu.
- Template muncul otomatis sesuai jumlah slot yang dipilih pengguna.

## Cara cepat (disarankan): pakai skrip

Frame biasa (semua ukuran boleh dicampur dalam satu folder, jumlah foto dibaca otomatis dari lubang):

```
python3 scripts/build-biasa.py "<folder biasa>" public/templates
```

Frame K-Pop (satu sub-folder per grup, foto sampul grup opsional: `<grup>.jpeg`):

```
python3 scripts/build-kpop.py "<folder kpop>" public/templates/kpop "<folder sampul>"
```

Nama tampil grup dan urutannya diatur lewat `LABELS` dan `ORDER` di `scripts/build-kpop.py`.
