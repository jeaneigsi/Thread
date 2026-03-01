from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import User
from apps.content.models import ThreadGeneration
from apps.workspaces.models import Workspace, WorkspaceMembership

from .models import CreditWallet, Plan


class CreditsApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="credits@example.com",
            full_name="Credits User",
            password="secret1234",
            onboarding_completed=True,
        )
        self.workspace = Workspace.objects.create(name="Credits User", owner=self.user)
        WorkspaceMembership.objects.create(
            user=self.user,
            workspace=self.workspace,
            role=WorkspaceMembership.Role.OWNER,
        )
        self.plan = Plan.objects.create(
            code="starter-credits",
            name="Starter",
            description="Plan test",
            monthly_credits=50,
            sort_order=10,
        )
        CreditWallet.objects.create(
            workspace=self.workspace,
            plan=self.plan,
            balance=40,
            cycle_credits=50,
            cycle_renews_at=timezone.now(),
        )
        ThreadGeneration.objects.create(
            workspace=self.workspace,
            created_by=self.user,
            subject="Sujet credits",
            credits_spent=5,
            tweets=[{"position": 1, "text": "Hook"}],
        )
        login_response = self.client.post(
            "/api/auth/login/",
            {"email": self.user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

    def test_credits_summary(self):
        response = self.client.get("/api/credits/summary/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["wallet"]["balance"], 40)
        self.assertEqual(response.data["used_this_cycle"], 10)
        self.assertEqual(len(response.data["usage_history"]), 1)

    def test_billing_summary(self):
        response = self.client.get("/api/credits/billing-summary/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["current_plan"]["code"], self.plan.code)
        self.assertGreaterEqual(len(response.data["plans"]), 1)
