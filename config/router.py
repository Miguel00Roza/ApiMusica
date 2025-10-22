from rest_framework.routers import DefaultRouter
from musica.views import *

router = DefaultRouter()
router.register(r'musicas', MusicaViewSet)