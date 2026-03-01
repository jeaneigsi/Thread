from rest_framework import serializers

from .models import OnboardingProfile


class OnboardingProfileSerializer(serializers.ModelSerializer):
    completed = serializers.SerializerMethodField()

    class Meta:
        model = OnboardingProfile
        fields = (
            "creator_type",
            "primary_language",
            "expertise_domain",
            "objectives",
            "tones",
            "preferred_formats",
            "completed",
        )

    def get_completed(self, obj):
        return bool(obj.completed_at)
