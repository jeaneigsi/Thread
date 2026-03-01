from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import OnboardingProfile
from .serializers import OnboardingProfileSerializer


class OnboardingView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, request):
        profile, _ = OnboardingProfile.objects.get_or_create(user=request.user)
        return profile

    def get(self, request):
        return Response(OnboardingProfileSerializer(self.get_object(request)).data)

    def put(self, request):
        profile = self.get_object(request)
        serializer = OnboardingProfileSerializer(profile, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


class CompleteOnboardingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile, _ = OnboardingProfile.objects.get_or_create(user=request.user)
        serializer = OnboardingProfileSerializer(profile, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(completed_at=timezone.now())
        request.user.onboarding_completed = True
        request.user.save(update_fields=["onboarding_completed"])
        return Response(OnboardingProfileSerializer(profile).data)
