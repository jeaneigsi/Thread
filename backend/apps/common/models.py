import uuid

from django.db import models


class Provider(models.Model):
    class ProviderType(models.TextChoices):
        LLM = "llm", "LLM"
        SOCIAL = "social", "Social"
        BILLING = "billing", "Billing"
        STORAGE = "storage", "Storage"

    code = models.CharField(primary_key=True, max_length=64)
    provider_type = models.CharField(max_length=32, choices=ProviderType.choices)
    name = models.CharField(max_length=128)
    is_active = models.BooleanField(default=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ("provider_type", "name")

    def __str__(self):
        return self.name


class LLMModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    provider = models.ForeignKey(
        Provider,
        on_delete=models.CASCADE,
        related_name="llm_models",
        limit_choices_to={"provider_type": Provider.ProviderType.LLM},
    )
    model_key = models.CharField(max_length=128)
    label = models.CharField(max_length=128)
    supports_streaming = models.BooleanField(default=False)
    supports_json_mode = models.BooleanField(default=False)
    input_cost_per_million = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    output_cost_per_million = models.DecimalField(max_digits=10, decimal_places=4, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("provider__name", "label")
        unique_together = ("provider", "model_key")

    def __str__(self):
        return f"{self.provider.code}:{self.model_key}"


class FeatureFlag(models.Model):
    class RolloutScope(models.TextChoices):
        GLOBAL = "global", "Global"
        ENVIRONMENT = "environment", "Environment"
        PLAN = "plan", "Plan"
        WORKSPACE = "workspace", "Workspace"
        USER = "user", "User"

    code = models.CharField(primary_key=True, max_length=128)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=False)
    rollout_scope = models.CharField(
        max_length=32,
        choices=RolloutScope.choices,
        default=RolloutScope.GLOBAL,
    )
    config_json = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("code",)

    def __str__(self):
        return self.code
