from rest_framework import serializers

from .models import XConnection


class XConnectionSerializer(serializers.ModelSerializer):
    connected = serializers.SerializerMethodField()
    token_expired = serializers.SerializerMethodField()

    class Meta:
        model = XConnection
        fields = (
            "connected",
            "is_active",
            "x_user_id",
            "username",
            "display_name",
            "profile_image_url",
            "scopes",
            "token_expires_at",
            "token_expired",
            "connected_at",
            "last_synced_at",
            "metadata",
        )

    def get_connected(self, obj):
        return bool(obj and obj.is_active)

    def get_token_expired(self, obj):
        expires_at = getattr(obj, "token_expires_at", None)
        if not expires_at:
            return False
        from django.utils import timezone

        return expires_at <= timezone.now()

