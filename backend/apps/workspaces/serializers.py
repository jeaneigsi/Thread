from rest_framework import serializers

from .models import Workspace, WorkspaceMembership


class WorkspaceSummarySerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = Workspace
        fields = ("id", "name", "slug", "role", "created_at")

    def get_role(self, obj):
        membership = self.context.get("membership")
        return membership.role if membership else None


class WorkspaceMemberSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source="user.full_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    avatar_url = serializers.CharField(source="user.avatar_url", read_only=True)
    is_staff = serializers.BooleanField(source="user.is_staff", read_only=True)

    class Meta:
        model = WorkspaceMembership
        fields = ("id", "full_name", "email", "avatar_url", "role", "is_staff", "created_at")
