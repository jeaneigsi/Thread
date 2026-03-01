from datetime import timedelta

from unittest.mock import patch

from django.test import override_settings
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import User
from apps.content.models import ThreadDraft
from apps.credits.models import CreditWallet, Plan
from apps.integrations.models import XConnection, XOAuthState
from apps.integrations.services import XIntegrationError
from apps.workspaces.models import Workspace, WorkspaceMembership


@override_settings(
    X_CLIENT_ID="test-client-id",
    X_CLIENT_SECRET="test-client-secret",
    X_REDIRECT_URI="http://localhost:8000/api/integrations/x/callback/",
    X_OAUTH_AUTHORIZE_URL="https://twitter.com/i/oauth2/authorize",
    X_OAUTH_TOKEN_URL="https://api.x.com/2/oauth2/token",
    X_API_BASE_URL="https://api.x.com/2",
    X_OAUTH_SCOPES=["tweet.read", "tweet.write", "users.read", "offline.access"],
    FRONTEND_BASE_URL="http://localhost:8080",
    DEV_FRONTEND_BRIDGE=False,
)
class XIntegrationApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="x@example.com",
            full_name="X User",
            password="secret1234",
            onboarding_completed=True,
        )
        self.workspace = Workspace.objects.create(name="X User", owner=self.user)
        WorkspaceMembership.objects.create(
            user=self.user,
            workspace=self.workspace,
            role=WorkspaceMembership.Role.OWNER,
        )
        plan = Plan.objects.create(code="starter-x", name="Starter", monthly_credits=50)
        CreditWallet.objects.create(
            workspace=self.workspace,
            plan=plan,
            balance=50,
            cycle_credits=50,
            cycle_renews_at=timezone.now(),
        )
        login_response = self.client.post(
            "/api/auth/login/",
            {"email": self.user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

    def test_start_x_connect_returns_authorization_url(self):
        response = self.client.post("/api/integrations/x/connect/", {"redirect_to": "/integration-x"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("authorization_url", response.data)
        self.assertEqual(XOAuthState.objects.count(), 1)

    def test_start_x_connect_auto_provisions_workspace_for_manual_user(self):
        manual_user = User.objects.create_user(
            email="manual-x@example.com",
            full_name="Manual X User",
            password="secret1234",
            onboarding_completed=True,
        )
        login_response = self.client.post(
            "/api/auth/login/",
            {"email": manual_user.email, "password": "secret1234"},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access_token']}")

        response = self.client.post("/api/integrations/x/connect/", {"redirect_to": "/integration-x"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("authorization_url", response.data)
        oauth_state = XOAuthState.objects.get(state=response.data["state"])
        self.assertEqual(oauth_state.workspace.name, manual_user.full_name)

    @patch("apps.integrations.services.fetch_x_profile")
    @patch("apps.integrations.services._exchange_code_for_token")
    def test_callback_persists_connection(self, exchange_mock, profile_mock):
        oauth_state = XOAuthState.objects.create(
            user=self.user,
            workspace=self.workspace,
            state="state-123",
            code_verifier="verifier",
            expires_at=timezone.now() + timedelta(minutes=10),
            redirect_to="/integration-x",
        )
        exchange_mock.return_value = {
            "access_token": "access-token",
            "refresh_token": "refresh-token",
            "token_type": "bearer",
            "expires_in": 7200,
            "scope": "tweet.read tweet.write users.read offline.access",
        }
        profile_mock.return_value = {
            "id": "999",
            "username": "thread_user",
            "name": "Thread User",
            "profile_image_url": "https://example.com/avatar.png",
            "public_metrics": {"followers_count": 1234},
        }

        response = self.client.get("/api/integrations/x/callback/?code=oauth-code&state=state-123")
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        self.assertIn("status=connected", response.url)

        oauth_state.refresh_from_db()
        self.assertIsNotNone(oauth_state.used_at)
        self.assertTrue(XConnection.objects.filter(workspace=self.workspace, username="thread_user").exists())

    @patch("apps.integrations.services.fetch_x_profile")
    @patch("apps.integrations.services._exchange_code_for_token")
    def test_callback_keeps_connection_when_profile_fetch_is_unavailable(self, exchange_mock, profile_mock):
        XOAuthState.objects.create(
            user=self.user,
            workspace=self.workspace,
            state="state-503",
            code_verifier="verifier",
            expires_at=timezone.now() + timedelta(minutes=10),
            redirect_to="/integration-x",
        )
        exchange_mock.return_value = {
            "access_token": "access-token",
            "refresh_token": "refresh-token",
            "token_type": "bearer",
            "expires_in": 7200,
            "scope": "tweet.read tweet.write users.read offline.access",
        }
        profile_mock.side_effect = XIntegrationError(
            {
                "detail": "Service Unavailable",
                "provider_status": 503,
                "provider_url": "https://api.x.com/2/users/me",
            }
        )

        response = self.client.get("/api/integrations/x/callback/?code=oauth-code&state=state-503")
        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        self.assertIn("status=connected_partial", response.url)

        connection = XConnection.objects.get(workspace=self.workspace)
        self.assertEqual(connection.access_token, "access-token")
        self.assertTrue(connection.metadata["profile_sync_pending"])

    @patch("apps.content.views.post_thread_to_x")
    def test_publish_thread_requires_real_x_post(self, post_mock):
        connection = XConnection.objects.create(
            workspace=self.workspace,
            connected_by=self.user,
            x_user_id="999",
            username="thread_user",
            display_name="Thread User",
            profile_image_url="https://example.com/avatar.png",
            scopes=["tweet.read", "tweet.write", "users.read", "offline.access"],
            access_token="access-token",
            refresh_token="refresh-token",
            metadata={},
        )
        draft = ThreadDraft.objects.create(
            workspace=self.workspace,
            created_by=self.user,
            title="Thread test",
            subject="Thread test",
            tweets=[
                {"position": 1, "label": "Hook", "text": "Premier tweet"},
                {"position": 2, "label": "CTA", "text": "Second tweet"},
            ],
        )
        post_mock.return_value = {
            "post_ids": ["111", "222"],
            "published_url": "https://x.com/thread_user/status/111",
        }

        response = self.client.post(f"/api/content/drafts/thread/{draft.id}/publish/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["published_platform"], "x")
        self.assertEqual(response.data["external_post_ids"], ["111", "222"])
        self.assertEqual(response.data["published_url"], "https://x.com/thread_user/status/111")
