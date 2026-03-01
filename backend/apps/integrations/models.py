import uuid

from django.conf import settings
from django.db import models

from apps.workspaces.models import Workspace


class XConnection(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.OneToOneField(Workspace, on_delete=models.CASCADE, related_name="x_connection")
    connected_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="x_connections",
        null=True,
        blank=True,
    )
    x_user_id = models.CharField(max_length=128)
    username = models.CharField(max_length=128)
    display_name = models.CharField(max_length=255, blank=True)
    profile_image_url = models.URLField(blank=True)
    scopes = models.JSONField(default=list, blank=True)
    access_token = models.TextField()
    refresh_token = models.TextField(blank=True)
    token_type = models.CharField(max_length=64, default="bearer")
    token_expires_at = models.DateTimeField(null=True, blank=True)
    connected_at = models.DateTimeField(auto_now_add=True)
    last_synced_at = models.DateTimeField(auto_now=True)
    metadata = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("-connected_at",)

    def __str__(self):
        return f"{self.workspace.name} -> @{self.username}"


class XOAuthState(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="x_oauth_states")
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="x_oauth_states")
    state = models.CharField(max_length=255, unique=True)
    code_verifier = models.CharField(max_length=255)
    expires_at = models.DateTimeField()
    redirect_to = models.CharField(max_length=255, default="/integration-x")
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.workspace.name}:{self.state}"

