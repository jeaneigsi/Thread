from rest_framework import status
from rest_framework.test import APITestCase
from django.utils import timezone

from apps.accounts.models import User
from apps.credits.models import CreditWallet, Plan
from apps.onboarding.models import OnboardingProfile
from apps.workspaces.models import Workspace, WorkspaceMembership


class OnboardingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="onboarding@example.com",
            full_name="Onboarding User",
            password="secret1234",
        )
        workspace = Workspace.objects.create(name="Onboarding User", owner=self.user)
        WorkspaceMembership.objects.create(
            user=self.user,
            workspace=workspace,
            role=WorkspaceMembership.Role.OWNER,
        )
        plan = Plan.objects.create(code="starter", name="Starter", monthly_credits=50)
        CreditWallet.objects.create(
            workspace=workspace,
            plan=plan,
            balance=50,
            cycle_credits=50,
            cycle_renews_at=timezone.now(),
        )
        OnboardingProfile.objects.create(user=self.user)

        login_response = self.client.post(
            "/api/auth/login/",
            {"email": self.user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

    def test_onboarding_read_write_and_complete(self):
        payload = {
            "creator_type": "Coach",
            "primary_language": "Français",
            "expertise_domain": "Marketing digital",
            "objectives": ["Publier des threads"],
            "tones": ["Pédagogique"],
            "preferred_formats": ["Threads X"],
        }

        put_response = self.client.put("/api/onboarding/", payload, format="json")
        self.assertEqual(put_response.status_code, status.HTTP_200_OK)
        self.assertEqual(put_response.data["creator_type"], "Coach")

        complete_response = self.client.post("/api/onboarding/complete/", payload, format="json")
        self.assertEqual(complete_response.status_code, status.HTTP_200_OK)

        self.user.refresh_from_db()
        self.assertTrue(self.user.onboarding_completed)
