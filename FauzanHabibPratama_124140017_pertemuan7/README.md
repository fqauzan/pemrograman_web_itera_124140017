# LibraryAPI

REST API untuk mengelola data penulis (Author) dan buku (Book), dibuat dengan
Pyramid, SQLAlchemy, Alembic, Marshmallow, dan PostgreSQL.

## Identitas Praktikan

- Nama  : Fauzan Habib Pratama
- NIM   : 124140017
- Kelas : RB

## Relasi Model

Satu `Author` dapat memiliki banyak `Book` (one-to-many). Setiap `Book`
terhubung ke satu `Author` melalui foreign key `author_id`. Jika author
dihapus, semua bukunya ikut terhapus (cascade).

## Struktur

- `library_api/models/`   : model SQLAlchemy (Author, Book) dan koneksi database
- `library_api/schemas/`  : validasi input dengan Marshmallow
- `library_api/services/` : logika akses data
- `library_api/views/`    : endpoint HTTP
- `library_api/alembic/`  : migrasi database
- `tests/`                : unit test dengan pytest

## Instalasi dan Konfigurasi

Jalankan semua perintah dari folder yang berisi `development.ini`.

1. Buat dan aktifkan virtual environment, lalu install proyek (PowerShell):

       python -m venv venv
       .\venv\Scripts\Activate.ps1
       pip install -e ".[testing]"

2. Buat database PostgreSQL bernama `library_api_db`.

3. Buat file `.env` (contohnya ada di `.env.example`), lalu sesuaikan
   password PostgreSQL:

       DB_USER=postgres
       DB_PASSWORD=ganti_dengan_password_anda
       DB_HOST=localhost
       DB_PORT=5432
       DB_NAME=library_api_db

## Migrasi Database (Alembic)

    alembic -c development.ini upgrade head

Isi data awal:

    python -m library_api.scripts.initialize_db

## Menjalankan Server

    pserve development.ini

Server berjalan di http://localhost:6543.

## Endpoint

| Method | URL                 | Keterangan                   |
|--------|---------------------|------------------------------|
| GET    | /                   | Cek status layanan           |
| GET    | /authors            | Daftar author                |
| POST   | /authors            | Tambah author                |
| GET    | /authors/{id}       | Detail author                |
| PUT    | /authors/{id}       | Ubah author (name, bio)      |
| DELETE | /authors/{id}       | Hapus author beserta bukunya |
| GET    | /authors/{id}/books | Daftar buku milik author     |
| GET    | /books              | Daftar buku aktif            |
| POST   | /books              | Tambah buku                  |
| GET    | /books/{id}         | Detail buku                  |
| PUT    | /books/{id}         | Ubah buku                    |
| DELETE | /books/{id}         | Hapus buku (soft delete)     |

## Catatan Desain

- Menghapus buku hanya menandai `is_active = false` (soft delete).
- Error dari API dikembalikan sebagai JSON, misalnya
  `{"error": "Buku tidak ditemukan"}`.
- Kode status: 201 (dibuat), 204 (dihapus), 400 (validasi gagal),
  404 (tidak ditemukan), 409 (email atau ISBN duplikat).

## Menjalankan Tes

    pytest -v

Tes memakai SQLite di memori, jadi tidak menyentuh database PostgreSQL.