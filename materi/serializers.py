from django.contrib.auth.hashers import check_password, make_password
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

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


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError("Username atau password salah.")

        if not user.is_active:
            raise serializers.ValidationError("Akun tidak aktif.")

        if not check_password(password, user.password):
            raise serializers.ValidationError("Username atau password salah.")

        refresh = RefreshToken()
        refresh["user_id"] = user.id_user
        refresh["id_user"] = user.id_user
        refresh["username"] = user.username
        refresh["role"] = user.role

        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": {
                "id_user": user.id_user,
                "username": user.username,
                "role": user.role,
            },
        }


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True)

    def validate_old_password(self, value):
        request = self.context.get("request")
        user = getattr(request, "user", None)
        if not user or not check_password(value, user.password):
            raise serializers.ValidationError("Password lama tidak sesuai.")
        return value

    def validate(self, attrs):
        old_password = attrs["old_password"]
        new_password = attrs["new_password"]

        if old_password == new_password:
            raise serializers.ValidationError(
                {"new_password": "Password baru harus berbeda dari password lama."}
            )

        return attrs


class UserSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="user-detail", lookup_field="pk"
    )
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = User
        fields = [
            "url",
            "id_user",
            "username",
            "password",
            "role",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id_user", "created_at", "updated_at"]

    def create(self, validated_data):
        raw_password = validated_data.pop("password", None)
        if raw_password:
            validated_data["password"] = make_password(raw_password)
        return super().create(validated_data)

    def update(self, instance, validated_data):
        raw_password = validated_data.pop("password", None)
        if raw_password:
            instance.password = make_password(raw_password)
        return super().update(instance, validated_data)


class MataKuliahSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="matakuliah-detail", lookup_field="pk"
    )

    class Meta:
        model = MataKuliah
        fields = ["url", "id_mata_kuliah", "kode_mk", "nama_mk", "sks"]
        read_only_fields = ["id_mata_kuliah"]


class KelasSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="kelas-detail", lookup_field="pk"
    )

    class Meta:
        model = Kelas
        fields = [
            "url",
            "id_kelas",
            "id_mata_kuliah",
            "id_dosen",
            "nama_kelas",
            "angkatan",
            "semester",
            "jadwal_hari",
            "jam_mulai",
            "jam_selesai",
            "ruang",
        ]
        read_only_fields = ["id_kelas"]


class PesertaKelasSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="pesertakelas-detail", lookup_field="pk"
    )

    class Meta:
        model = PesertaKelas
        fields = ["url", "id_peserta", "id_kelas", "id_mahasiswa", "tanggal_gabung"]
        read_only_fields = ["id_peserta", "tanggal_gabung"]


class MateriSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="materi-detail", lookup_field="pk"
    )

    class Meta:
        model = Materi
        fields = [
            "url",
            "id_materi",
            "id_kelas",
            "judul",
            "deskripsi",
            "file_url",
            "pertemuan_ke",
            "created_at",
        ]
        read_only_fields = ["id_materi", "created_at"]


class TugasSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="tugas-detail", lookup_field="pk"
    )

    class Meta:
        model = Tugas
        fields = [
            "url",
            "id_tugas",
            "id_kelas",
            "judul",
            "deskripsi",
            "file_soal_url",
            "batas_waktu",
            "created_at",
        ]
        read_only_fields = ["id_tugas", "created_at"]


class KuisSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="kuis-detail", lookup_field="pk"
    )

    class Meta:
        model = Kuis
        fields = [
            "url",
            "id_kuis",
            "id_kelas",
            "judul",
            "waktu_mulai",
            "batas_waktu",
            "durasi_menit",
            "created_at",
        ]
        read_only_fields = ["id_kuis", "created_at"]


class UjianSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="ujian-detail", lookup_field="pk"
    )

    class Meta:
        model = Ujian
        fields = [
            "url",
            "id_ujian",
            "id_kelas",
            "jenis_ujian",
            "judul",
            "waktu_mulai",
            "batas_waktu",
            "created_at",
        ]
        read_only_fields = ["id_ujian", "created_at"]


class PenilaianSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="penilaian-detail", lookup_field="pk"
    )

    class Meta:
        model = Penilaian
        fields = [
            "url",
            "id_penilaian",
            "id_kelas",
            "id_mahasiswa",
            "id_dosen",
            "jenis_sumber",
            "id_sumber",
            "nilai",
            "catatan",
            "dinilai_pada",
        ]
        read_only_fields = ["id_penilaian"]


class PengumumanSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="pengumuman-detail", lookup_field="pk"
    )

    class Meta:
        model = Pengumuman
        fields = [
            "url",
            "id_pengumuman",
            "id_kelas",
            "id_dosen",
            "judul",
            "isi",
            "created_at",
        ]
        read_only_fields = ["id_pengumuman", "created_at"]


class DiskusiSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(
        view_name="diskusi-detail", lookup_field="pk"
    )

    class Meta:
        model = Diskusi
        fields = [
            "url",
            "id_diskusi",
            "id_kelas",
            "id_user",
            "isi_pesan",
            "created_at",
        ]
        read_only_fields = ["id_diskusi", "created_at"]