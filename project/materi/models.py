from django.db import models

# Create your models here.
class User(models.Model):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        DOSEN = "dosen", "Dosen"
        MAHASISWA = "mahasiswa", "Mahasiswa"

    id_user = models.AutoField(primary_key=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=Role.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "users"

    def __str__(self):
        return f"{self.username} ({self.role})"


class MataKuliah(models.Model):
    id_mata_kuliah = models.AutoField(primary_key=True)
    kode_mk = models.CharField(max_length=20, unique=True)
    nama_mk = models.CharField(max_length=100)
    sks = models.IntegerField()

    class Meta:
        db_table = "mata_kuliah"

    def __str__(self):
        return f"{self.kode_mk} - {self.nama_mk}"


class Kelas(models.Model):
    id_kelas = models.AutoField(primary_key=True)
    id_mata_kuliah = models.ForeignKey(
        MataKuliah,
        on_delete=models.CASCADE,
        db_column="id_mata_kuliah",
        related_name="kelas_list",
    )
    id_dosen = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_dosen",
        related_name="kelas_diampu",
    )
    nama_kelas = models.CharField(max_length=20)
    angkatan = models.CharField(max_length=10)
    semester = models.CharField(max_length=30)
    jadwal_hari = models.CharField(max_length=15)
    jam_mulai = models.TimeField()
    jam_selesai = models.TimeField()
    ruang = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = "kelas"

    def __str__(self):
        return f"{self.id_mata_kuliah.nama_mk} - {self.nama_kelas}"


class PesertaKelas(models.Model):
    id_peserta = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="peserta_list",
    )
    id_mahasiswa = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_mahasiswa",
        related_name="kelas_diikuti",
    )
    tanggal_gabung = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "peserta_kelas"
        constraints = [
            models.UniqueConstraint(
                fields=["id_kelas", "id_mahasiswa"],
                name="unique_peserta_per_kelas",
            )
        ]

    def __str__(self):
        return f"{self.id_mahasiswa.username} -> {self.id_kelas}"


class Materi(models.Model):
    id_materi = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="materi_list",
    )
    judul = models.CharField(max_length=150)
    deskripsi = models.TextField(blank=True, null=True)
    file_url = models.CharField(max_length=255)
    pertemuan_ke = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "materi"

    def __str__(self):
        return self.judul


class Tugas(models.Model):
    id_tugas = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="tugas_list",
    )
    judul = models.CharField(max_length=150)
    deskripsi = models.TextField(blank=True, null=True)
    file_soal_url = models.CharField(max_length=255, blank=True, null=True)
    batas_waktu = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "tugas"

    def __str__(self):
        return self.judul


class Kuis(models.Model):
    id_kuis = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="kuis_list",
    )
    judul = models.CharField(max_length=150)
    waktu_mulai = models.DateTimeField(blank=True, null=True)
    batas_waktu = models.DateTimeField(blank=True, null=True)
    durasi_menit = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "kuis"

    def __str__(self):
        return self.judul


class Ujian(models.Model):
    class JenisUjian(models.TextChoices):
        UTS = "uts", "UTS"
        UAS = "uas", "UAS"

    id_ujian = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="ujian_list",
    )
    jenis_ujian = models.CharField(max_length=10, choices=JenisUjian.choices)
    judul = models.CharField(max_length=150)
    waktu_mulai = models.DateTimeField(blank=True, null=True)
    batas_waktu = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ujian"

    def __str__(self):
        return f"{self.get_jenis_ujian_display()} - {self.judul}"


class Penilaian(models.Model):
    class JenisSumber(models.TextChoices):
        TUGAS = "tugas", "Tugas"
        KUIS = "kuis", "Kuis"
        UJIAN = "ujian", "Ujian"

    id_penilaian = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="penilaian_list",
    )
    id_mahasiswa = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_mahasiswa",
        related_name="nilai_diterima",
    )
    id_dosen = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_dosen",
        related_name="nilai_diberikan",
    )
    jenis_sumber = models.CharField(max_length=10, choices=JenisSumber.choices)
    id_sumber = models.IntegerField(blank=True, null=True)
    nilai = models.DecimalField(max_digits=5, decimal_places=2)
    catatan = models.TextField(blank=True, null=True)
    dinilai_pada = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "penilaian"

    def __str__(self):
        return f"{self.id_mahasiswa.username} - {self.jenis_sumber}: {self.nilai}"


class Pengumuman(models.Model):
    id_pengumuman = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="pengumuman_list",
    )
    id_dosen = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_dosen",
        related_name="pengumuman_diterbitkan",
    )
    judul = models.CharField(max_length=150)
    isi = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "pengumuman"

    def __str__(self):
        return self.judul


class Diskusi(models.Model):
    id_diskusi = models.AutoField(primary_key=True)
    id_kelas = models.ForeignKey(
        Kelas,
        on_delete=models.CASCADE,
        db_column="id_kelas",
        related_name="diskusi_list",
    )
    id_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_column="id_user",
        related_name="pesan_diskusi",
    )
    isi_pesan = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "diskusi"

    def __str__(self):
        return f"{self.id_user.username}: {self.isi_pesan[:30]}"