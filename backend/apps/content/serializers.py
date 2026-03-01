from rest_framework import serializers

from .models import Project, ThreadGeneration


class ProjectSerializer(serializers.ModelSerializer):
    format_label = serializers.CharField(source="get_target_format_display", read_only=True)
    status_label = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Project
        fields = (
            "id",
            "title",
            "input_mode",
            "target_format",
            "format_label",
            "source_text",
            "details",
            "audience",
            "tone",
            "status",
            "status_label",
            "tags",
            "is_starred",
            "view_count",
            "last_output",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("status", "view_count", "last_output", "created_at", "updated_at")


class ProjectListSerializer(serializers.ModelSerializer):
    format_label = serializers.CharField(source="get_target_format_display", read_only=True)
    status_label = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Project
        fields = (
            "id",
            "title",
            "target_format",
            "format_label",
            "status",
            "status_label",
            "tags",
            "is_starred",
            "view_count",
            "created_at",
            "updated_at",
        )


class ThreadGenerationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ThreadGeneration
        fields = (
            "id",
            "project",
            "subject",
            "angle",
            "audience",
            "tone",
            "objective",
            "call_to_action",
            "template_name",
            "length",
            "credits_spent",
            "tweets",
            "created_at",
        )


class ThreadGenerationRequestSerializer(serializers.Serializer):
    project_id = serializers.UUIDField(required=False, allow_null=True)
    subject = serializers.CharField(max_length=255)
    angle = serializers.CharField(max_length=255, required=False, allow_blank=True)
    audience = serializers.CharField(max_length=255, required=False, allow_blank=True)
    tone = serializers.CharField(max_length=255, required=False, allow_blank=True)
    objective = serializers.CharField(max_length=255, required=False, allow_blank=True)
    call_to_action = serializers.CharField(max_length=255, required=False, allow_blank=True)
    template_name = serializers.CharField(max_length=255, required=False, allow_blank=True)
    length = serializers.ChoiceField(choices=ThreadGeneration.Length.choices, default=ThreadGeneration.Length.MEDIUM)
