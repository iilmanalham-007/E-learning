from django.urls import include, path
from rest_framework import routers

from .views import (
    DiskusiViewSet,
    KelasViewSet,
    KuisViewSet,
    LoginView,
    MataKuliahViewSet,
    MateriViewSet,
    PenilaianViewSet,
    PengumumanViewSet,
    PesertaKelasViewSet,
    ProfilePasswordView,
    RefreshTokenView,
    TugasViewSet,
    UjianViewSet,
    UserViewSet,
)

router = routers.DefaultRouter()
router.register(r"users", UserViewSet, basename="user")
router.register(r"mata-kuliah", MataKuliahViewSet, basename="matakuliah")
router.register(r"kelas", KelasViewSet, basename="kelas")
router.register(r"peserta-kelas", PesertaKelasViewSet, basename="pesertakelas")
router.register(r"materi", MateriViewSet, basename="materi")
router.register(r"tugas", TugasViewSet, basename="tugas")
router.register(r"kuis", KuisViewSet, basename="kuis")
router.register(r"ujian", UjianViewSet, basename="ujian")
router.register(r"penilaian", PenilaianViewSet, basename="penilaian")
router.register(r"pengumuman", PengumumanViewSet, basename="pengumuman")
router.register(r"diskusi", DiskusiViewSet, basename="diskusi")

urlpatterns = [
    path("auth/login/", LoginView.as_view(), name="api-login"),
    path("auth/refresh/", RefreshTokenView.as_view(), name="api-token-refresh"),
    path("auth/profile/password/", ProfilePasswordView.as_view(), name="profile-password"),
    path("", include(router.urls)),
]