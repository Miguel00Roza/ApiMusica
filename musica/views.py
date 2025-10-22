from rest_framework.viewsets import ModelViewSet
from .models import *
from .serializers import *

class MusicaViewSet(ModelViewSet):
    queryset = Musica.objects.all()
    serializer_class = MusicaSerializer