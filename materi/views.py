from django.contrib.auth.hashers import make_password
from django.shortcuts import render
from rest_framework import permissions, status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from .authentication import CustomJWTAuthentication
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
from .permissions import (
    IsAdminOrDosenRole,
    IsAdminOrReadOnlyForAuthenticated,
    IsAdminRole,
    IsAuthenticatedCustomUser,
)
from .serializers import (
    ChangePasswordSerializer,
    DiskusiSerializer,
    KelasSerializer,
    KuisSerializer,
    LoginSerializer,
    MataKuliahSerializer,
    MateriSerializer,
    PenilaianSerializer,
    PengumumanSerializer,
    PesertaKelasSerializer,
    TugasSerializer,
    UjianSerializer,
    UserSerializer,
)


class LoginView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=status.HTTP_200_OK)


class RefreshTokenView(APIView):
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return Response(
                {"detail": "Field 'refresh' wajib diisi."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            token = RefreshToken(refresh_token)
            return Response(
                {"access": str(token.access_token)},
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {"detail": "Refresh token tidak valid atau sudah kedaluwarsa."},
                status=status.HTTP_401_UNAUTHORIZED,
            )


class ProfilePasswordView(APIView):
    authentication_classes = [CustomJWTAuthentication]
    permission_classes = [IsAuthenticatedCustomUser]

    def post(self, request):
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)

        user = request.user
        user.password = make_password(serializer.validated_data["new_password"])
        user.save(update_fields=["password"])

        return Response(
            {"detail": "Password berhasil diperbarui."},
            status=status.HTTP_200_OK,
        )


class BaseElearningViewSet(viewsets.ModelViewSet):
    authentication_classes = [CustomJWTAuthentication]
    permission_classes = [IsAuthenticatedCustomUser]
    pagination_class = None


class UserViewSet(BaseElearningViewSet):
    queryset = User.objects.all().order_by("id_user")
    serializer_class = UserSerializer
    permission_classes = [IsAdminRole]


class MataKuliahViewSet(BaseElearningViewSet):
    queryset = MataKuliah.objects.all().order_by("id_mata_kuliah")
    serializer_class = MataKuliahSerializer
    permission_classes = [IsAdminOrReadOnlyForAuthenticated]


class KelasViewSet(BaseElearningViewSet):
    queryset = Kelas.objects.all().order_by("id_kelas")
    serializer_class = KelasSerializer
    permission_classes = [IsAdminOrReadOnlyForAuthenticated]


class PesertaKelasViewSet(BaseElearningViewSet):
    queryset = PesertaKelas.objects.all().order_by("id_peserta")
    serializer_class = PesertaKelasSerializer


class MateriViewSet(BaseElearningViewSet):
    queryset = Materi.objects.all().order_by("id_materi")
    serializer_class = MateriSerializer


class TugasViewSet(BaseElearningViewSet):
    queryset = Tugas.objects.all().order_by("id_tugas")
    serializer_class = TugasSerializer


class KuisViewSet(BaseElearningViewSet):
    queryset = Kuis.objects.all().order_by("id_kuis")
    serializer_class = KuisSerializer


class UjianViewSet(BaseElearningViewSet):
    queryset = Ujian.objects.all().order_by("id_ujian")
    serializer_class = UjianSerializer


class PenilaianViewSet(BaseElearningViewSet):
    queryset = Penilaian.objects.all().order_by("id_penilaian")
    serializer_class = PenilaianSerializer


class PengumumanViewSet(BaseElearningViewSet):
    queryset = Pengumuman.objects.all().order_by("id_pengumuman")
    serializer_class = PengumumanSerializer


class DiskusiViewSet(BaseElearningViewSet):
    queryset = Diskusi.objects.all().order_by("id_diskusi")
    serializer_class = DiskusiSerializer