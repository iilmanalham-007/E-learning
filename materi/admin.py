from django.contrib import admin

# Register your models here.
from .models import (
    Diskusi,
    Kelas,
    Kuis,
    MataKuliah,
    Materi,
    Penilaian,
    Pengumuman,
    PesertaKelas,
    Tugas,
    Ujian,
    User,
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id_user", "username", "role", "is_active", "created_at", "updated_at")
    list_filter = ("role", "is_active")
    search_fields = ("username",)
    ordering = ("id_user",)


@admin.register(MataKuliah)
class MataKuliahAdmin(admin.ModelAdmin):
    list_display = ("id_mata_kuliah", "kode_mk", "nama_mk", "sks")
    search_fields = ("kode_mk", "nama_mk")
    ordering = ("kode_mk",)


@admin.register(Kelas)
class KelasAdmin(admin.ModelAdmin):
    list_display = (
        "id_kelas",
        "nama_kelas",
        "id_mata_kuliah",
        "id_dosen",
        "semester",
        "angkatan",
        "jadwal_hari",
        "jam_mulai",
        "jam_selesai",
        "ruang",
    )
    list_filter = ("semester", "angkatan", "jadwal_hari", "id_mata_kuliah")
    search_fields = ("nama_kelas", "id_mata_kuliah__nama_mk", "id_dosen__username")
    ordering = ("id_kelas",)


@admin.register(PesertaKelas)
class PesertaKelasAdmin(admin.ModelAdmin):
    list_display = ("id_peserta", "id_kelas", "id_mahasiswa", "tanggal_gabung")
    list_filter = ("id_kelas",)
    search_fields = ("id_mahasiswa__username", "id_kelas__nama_kelas")
    ordering = ("-tanggal_gabung",)


@admin.register(Materi)
class MateriAdmin(admin.ModelAdmin):
    list_display = ("id_materi", "judul", "id_kelas", "pertemuan_ke", "created_at")
    list_filter = ("id_kelas", "pertemuan_ke")
    search_fields = ("judul", "deskripsi", "id_kelas__nama_kelas")
    ordering = ("id_kelas", "pertemuan_ke", "id_materi")


@admin.register(Tugas)
class TugasAdmin(admin.ModelAdmin):
    list_display = ("id_tugas", "judul", "id_kelas", "batas_waktu", "created_at")
    list_filter = ("id_kelas",)
    search_fields = ("judul", "deskripsi", "id_kelas__nama_kelas")
    ordering = ("-batas_waktu",)


@admin.register(Kuis)
class KuisAdmin(admin.ModelAdmin):
    list_display = ("id_kuis", "judul", "id_kelas", "waktu_mulai", "batas_waktu", "durasi_menit")
    list_filter = ("id_kelas",)
    search_fields = ("judul", "id_kelas__nama_kelas")
    ordering = ("-waktu_mulai",)


@admin.register(Ujian)
class UjianAdmin(admin.ModelAdmin):
    list_display = ("id_ujian", "jenis_ujian", "judul", "id_kelas", "waktu_mulai", "batas_waktu")
    list_filter = ("jenis_ujian", "id_kelas")
    search_fields = ("judul", "id_kelas__nama_kelas")
    ordering = ("-waktu_mulai",)


@admin.register(Penilaian)
class PenilaianAdmin(admin.ModelAdmin):
    list_display = (
        "id_penilaian",
        "id_kelas",
        "id_mahasiswa",
        "id_dosen",
        "jenis_sumber",
        "id_sumber",
        "nilai",
        "dinilai_pada",
    )
    list_filter = ("jenis_sumber", "id_kelas")
    search_fields = ("id_mahasiswa__username", "id_dosen__username", "catatan")
    ordering = ("-dinilai_pada", "-id_penilaian")


@admin.register(Pengumuman)
class PengumumanAdmin(admin.ModelAdmin):
    list_display = ("id_pengumuman", "judul", "id_kelas", "id_dosen", "created_at")
    list_filter = ("id_kelas",)
    search_fields = ("judul", "isi", "id_dosen__username")
    ordering = ("-created_at",)


@admin.register(Diskusi)
class DiskusiAdmin(admin.ModelAdmin):
    list_display = ("id_diskusi", "id_kelas", "id_user", "isi_pesan", "created_at")
    list_filter = ("id_kelas",)
    search_fields = ("isi_pesan", "id_user__username", "id_kelas__nama_kelas")
    ordering = ("-created_at",)