# Website Profil Program Studi — Flask & Jinja2

## Struktur Folder
```
flask_project/
├── app.py                  # File utama Flask
├── requirements.txt        # Dependencies
└── templates/
    ├── base.html           # Template utama (Template Inheritance)
    ├── home.html           # Halaman Home
    ├── profil.html         # Halaman Profil Prodi
    ├── dosen.html          # Halaman Daftar Dosen
    └── mahasiswa.html      # Halaman Daftar Mahasiswa
```

## Cara Menjalankan

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Jalankan aplikasi:
```bash
python app.py
```

3. Buka browser, akses: `http://127.0.0.1:5000`

## Fitur yang Diimplementasikan

| Konsep | Implementasi |
|--------|-------------|
| Template Inheritance | `base.html` digunakan semua halaman via `{% extends %}` |
| Variable Rendering | `{{ total_dosen }}`, `{{ d.nama }}`, `{{ mhs.ipk }}` dll |
| For Loop | Daftar dosen & mahasiswa menggunakan `{% for %}` |
| If Statement | Status mahasiswa (Aktif/Cuti/Tidak Aktif) menggunakan `{% if %}` |

## Halaman

- `/` — Home: info umum & statistik prodi
- `/profil` — Profil Prodi: deskripsi, visi, misi, tujuan
- `/dosen` — Daftar Dosen: 4 dosen dengan kartu profil
- `/mahasiswa` — Daftar Mahasiswa: 12 mahasiswa dengan status
