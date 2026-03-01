from django.contrib import admin

from .models import FeatureFlag, LLMModel, Provider


@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "provider_type", "is_active")
    list_filter = ("provider_type", "is_active")
    search_fields = ("code", "name")


@admin.register(LLMModel)
class LLMModelAdmin(admin.ModelAdmin):
    list_display = ("model_key", "label", "provider", "supports_streaming", "supports_json_mode", "is_active")
    list_filter = ("provider", "supports_streaming", "supports_json_mode", "is_active")
    search_fields = ("model_key", "label")


@admin.register(FeatureFlag)
class FeatureFlagAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "is_active", "rollout_scope", "updated_at")
    list_filter = ("is_active", "rollout_scope")
    search_fields = ("code", "name")

# Register your models here.
