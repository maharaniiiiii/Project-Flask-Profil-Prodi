from flask import Flask, render_template

app = Flask(__name__)

# Data Dosen
dosen = [
    {"nama": "Dr. Andi Wijaya, M.Kom", "nip": "198501012010011001", "bidang": "Kecerdasan Buatan", "email": "andi.wijaya@univ.ac.id"},
    {"nama": "Prof. Sari Dewi, Ph.D", "nip": "197803152005012002", "bidang": "Rekayasa Perangkat Lunak", "email": "sari.dewi@univ.ac.id"},
    {"nama": "Budi Santoso, M.T", "nip": "199002202015011003", "bidang": "Jaringan Komputer", "email": "budi.santoso@univ.ac.id"},
    {"nama": "Rina Kusuma, M.Cs", "nip": "198807112012012004", "bidang": "Basis Data", "email": "rina.kusuma@univ.ac.id"},
]

# Data Mahasiswa
mahasiswa = [
    {"nim": "2021001", "nama": "Ahmad Fauzi", "angkatan": 2021, "ipk": 3.85, "status": "Aktif"},
    {"nim": "2021002", "nama": "Bella Safitri", "angkatan": 2021, "ipk": 3.72, "status": "Aktif"},
    {"nim": "2021003", "nama": "Cahyo Nugroho", "angkatan": 2021, "ipk": 2.50, "status": "Cuti"},
    {"nim": "2022001", "nama": "Dina Rahayu", "angkatan": 2022, "ipk": 3.91, "status": "Aktif"},
    {"nim": "2022002", "nama": "Eko Prasetyo", "angkatan": 2022, "ipk": 3.60, "status": "Aktif"},
    {"nim": "2022003", "nama": "Fitri Handayani", "angkatan": 2022, "ipk": 1.80, "status": "Tidak Aktif"},
    {"nim": "2023001", "nama": "Gilang Ramadan", "angkatan": 2023, "ipk": 3.45, "status": "Aktif"},
    {"nim": "2023002", "nama": "Hana Pertiwi", "angkatan": 2023, "ipk": 3.78, "status": "Aktif"},
    {"nim": "2023003", "nama": "Irfan Maulana", "angkatan": 2023, "ipk": 2.90, "status": "Cuti"},
    {"nim": "2024001", "nama": "Jasmine Aulia", "angkatan": 2024, "ipk": 3.95, "status": "Aktif"},
    {"nim": "2024002", "nama": "Kevin Saputra", "angkatan": 2024, "ipk": 3.30, "status": "Aktif"},
    {"nim": "2024003", "nama": "Laila Rahmadhani", "angkatan": 2024, "ipk": 3.88, "status": "Aktif"},
]

@app.route('/')
def home():
    return render_template('home.html', total_dosen=len(dosen), total_mahasiswa=len(mahasiswa))

@app.route('/profil')
def profil():
    return render_template('profil.html')

@app.route('/dosen')
def daftar_dosen():
    return render_template('dosen.html', dosen=dosen)

@app.route('/mahasiswa')
def daftar_mahasiswa():
    return render_template('mahasiswa.html', mahasiswa=mahasiswa)

if __name__ == '__main__':
    app.run(debug=True)
