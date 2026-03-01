from django.urls import path

from .views import CompleteOnboardingView, OnboardingView

urlpatterns = [
    path("", OnboardingView.as_view(), name="onboarding"),
    path("complete/", CompleteOnboardingView.as_view(), name="onboarding-complete"),
]
