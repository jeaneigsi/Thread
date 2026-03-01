from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import User
from apps.content.models import Project, ThreadGeneration
from apps.credits.models import CreditWallet, Plan
from .models import Workspace, WorkspaceMembership


class WorkspaceApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="workspace@example.com",
            full_name="Workspace Owner",
            password="secret1234",
            onboarding_completed=True,
        )
        self.workspace = Workspace.objects.create(name="Workspace Owner", owner=self.user)
        WorkspaceMembership.objects.create(
            user=self.user,
            workspace=self.workspace,
            role=WorkspaceMembership.Role.OWNER,
        )
        self.plan = Plan.objects.create(
            code="starter-workspace",
            name="Starter",
            description="Plan test",
            monthly_credits=50,
            sort_order=10,
        )
        CreditWallet.objects.create(
            workspace=self.workspace,
            plan=self.plan,
            balance=45,
            cycle_credits=50,
            cycle_renews_at=timezone.now(),
        )
        Project.objects.create(
            workspace=self.workspace,
            created_by=self.user,
            title="Projet test",
            input_mode="subject",
            target_format="thread",
        )
        ThreadGeneration.objects.create(
            workspace=self.workspace,
            created_by=self.user,
            subject="Sujet test",
            credits_spent=5,
            tweets=[{"position": 1, "text": "Hook"}],
        )
        login_response = self.client.post(
            "/api/auth/login/",
            {"email": self.user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

    def test_current_workspace(self):
        response = self.client.get("/api/workspaces/current/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["workspace"]["name"], self.workspace.name)
        self.assertEqual(response.data["member_count"], 1)
        self.assertEqual(response.data["wallet"]["balance"], 45)
