from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated

from . import serializers


class RegisterView(CreateAPIView):
    serializer_class = serializers.RegisterUserSerializer
    permission_classes = [AllowAny]