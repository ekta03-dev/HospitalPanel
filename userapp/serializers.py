from rest_framework import serializers
from userapp.models import User
from userapp.utils import generate_access_token, generate_refresh_token
from rest_framework_simplejwt.tokens import RefreshToken

class LoginSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = []

    def get_user_details(self, instance):

        refresh = RefreshToken.for_user(instance)

        return {
            "status": True,
            "access_token": str(refresh.access_token),
            "refresh_token": str(refresh),
            "data": {
                "username": instance.username,
                "full_name": instance.get_full_name(),
                "email": instance.email,
                "mobile": instance.mobile,
                "role": instance.role.name if instance.role else None,
            }
        }

    def to_representation(self, instance):
        return self.get_user_details(instance)