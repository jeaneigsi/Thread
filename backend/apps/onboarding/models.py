import uuid

from django.conf import settings
from django.db import models


class OnboardingProfile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="onboarding_profile",
    )
    creator_type = models.CharField(max_length=128, blank=True, null=True)
    primary_language = models.CharField(max_length=32, blank=True, null=True)
    expertise_domain = models.CharField(max_length=255, blank=True, null=True)
    objectives = models.JSONField(default=list, blank=True)
    tones = models.JSONField(default=list, blank=True)
    preferred_formats = models.JSONField(default=list, blank=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Onboarding for {self.user.email}"
