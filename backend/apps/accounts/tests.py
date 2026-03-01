from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import User
from apps.credits.models import CreditWallet
from apps.workspaces.models import WorkspaceMembership


class AuthFlowTests(APITestCase):
    def test_signup_creates_user_workspace_wallet_and_onboarding(self):
        response = self.client.post(
            "/api/auth/signup/",
            {
                "full_name": "Marie Laurent",
                "email": "marie@example.com",
                "password": "secret1234",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        user = User.objects.get(email="marie@example.com")
        membership = WorkspaceMembership.objects.get(user=user)
        wallet = CreditWallet.objects.get(workspace=membership.workspace)

        self.assertEqual(membership.role, WorkspaceMembership.Role.OWNER)
        self.assertEqual(wallet.balance, 50)
        self.assertIn("refresh_token", response.cookies)
        self.assertIn("access_token", response.data)

    def test_login_and_me(self):
        User.objects.create_user(
            email="marie@example.com",
            full_name="Marie Laurent",
            password="secret1234",
        )

        login_response = self.client.post(
            "/api/auth/login/",
            {
                "email": "marie@example.com",
                "password": "secret1234",
            },
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")
        me_response = self.client.get("/api/auth/me/")
        self.assertEqual(me_response.status_code, status.HTTP_200_OK)
        self.assertEqual(me_response.data["email"], "marie@example.com")

    def test_patch_me(self):
        User.objects.create_user(
            email="marie@example.com",
            full_name="Marie Laurent",
            password="secret1234",
        )

        login_response = self.client.post(
            "/api/auth/login/",
            {
                "email": "marie@example.com",
                "password": "secret1234",
            },
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

        response = self.client.patch(
            "/api/auth/me/",
            {
                "full_name": "Marie L.",
                "language": "en",
                "timezone": "Europe/Paris",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["full_name"], "Marie L.")
        self.assertEqual(response.data["language"], "en")
