from django.contrib import admin

from .models import ContentTemplate, Project, ThreadGeneration


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "target_format", "status", "workspace", "created_by", "updated_at")
    search_fields = ("title", "audience", "tone")
    list_filter = ("target_format", "status", "input_mode")


@admin.register(ThreadGeneration)
class ThreadGenerationAdmin(admin.ModelAdmin):
    list_display = ("subject", "workspace", "created_by", "length", "credits_spent", "created_at")
    search_fields = ("subject", "angle", "objective")
    list_filter = ("length",)


@admin.register(ContentTemplate)
class ContentTemplateAdmin(admin.ModelAdmin):
    list_display = ("name", "template_type", "scope", "workspace", "is_system", "is_active", "updated_at")
    list_filter = ("template_type", "scope", "is_system", "is_active")
    search_fields = ("name", "slug", "description")
