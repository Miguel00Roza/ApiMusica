from rest_framework.serializers import ModelSerializer
from .models import *

class MusicaSerializer(ModelSerializer):
    class Meta:
        model = Musica
        fields = '__all__'