from rest_framework import status
from rest_framework.test import APITestCase
from django.utils import timezone

from apps.accounts.models import User
from apps.credits.models import CreditWallet, Plan
from apps.workspaces.models import Workspace, WorkspaceMembership


class CommonApiTests(APITestCase):
    def test_health(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "ok")

    def test_bootstrap(self):
        user = User.objects.create_user(
            email="bootstrap@example.com",
            full_name="Bootstrap User",
            password="secret1234",
            onboarding_completed=True,
        )
        workspace = Workspace.objects.create(name="Bootstrap User", owner=user)
        WorkspaceMembership.objects.create(
            user=user,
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

        login_response = self.client.post(
            "/api/auth/login/",
            {"email": user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

        response = self.client.get("/api/app/bootstrap/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"]["email"], user.email)
        self.assertEqual(response.data["active_workspace"]["name"], workspace.name)

    def test_bootstrap_auto_provisions_workspace_for_manual_user(self):
        user = User.objects.create_user(
            email="manual-bootstrap@example.com",
            full_name="Manual Bootstrap",
            password="secret1234",
            onboarding_completed=True,
        )

        login_response = self.client.post(
            "/api/auth/login/",
            {"email": user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

        response = self.client.get("/api/app/bootstrap/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["user"]["email"], user.email)
        self.assertEqual(response.data["active_workspace"]["name"], user.full_name)
        self.assertEqual(response.data["active_workspace"]["role"], WorkspaceMembership.Role.OWNER)
        self.assertEqual(response.data["wallet"]["balance"], 50)
