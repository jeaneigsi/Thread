from datetime import timedelta
from unittest.mock import patch

from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import User
from apps.content.models import ThreadDraft
from apps.credits.models import CreditWallet, Plan
from apps.integrations.models import XConnection
from apps.workspaces.models import Workspace, WorkspaceMembership


class ContentApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="content@example.com",
            full_name="Content User",
            password="secret1234",
            onboarding_completed=True,
        )
        self.workspace = Workspace.objects.create(name="Content User", owner=self.user)
        WorkspaceMembership.objects.create(
            user=self.user,
            workspace=self.workspace,
            role=WorkspaceMembership.Role.OWNER,
        )
        self.plan = Plan.objects.create(code="starter-content", name="Starter", monthly_credits=50)
        CreditWallet.objects.create(
            workspace=self.workspace,
            plan=self.plan,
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

    def test_create_project_and_list_library(self):
        create_response = self.client.post(
            "/api/content/projects/",
            {
                "title": "Les biais cognitifs du marketing",
                "input_mode": "subject",
                "target_format": "thread",
                "source_text": "Sujet initial",
                "details": "Points a traiter",
                "audience": "Debutants",
                "tone": "Pedagogique",
                "tags": ["Marketing"],
                "is_starred": True,
            },
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)

        library_response = self.client.get("/api/content/projects/")
        self.assertEqual(library_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(library_response.data), 1)
        self.assertEqual(library_response.data[0]["title"], "Les biais cognitifs du marketing")

    def test_generate_thread_consumes_credits(self):
        project_response = self.client.post(
            "/api/content/projects/",
            {
                "title": "Framework AIDA",
                "input_mode": "subject",
                "target_format": "thread",
                "source_text": "Framework AIDA",
                "details": "",
                "audience": "Marketeurs",
                "tone": "Pedagogique",
                "tags": ["Framework"],
                "is_starred": False,
            },
            format="json",
        )
        project_id = project_response.data["id"]

        generation_response = self.client.post(
            "/api/content/generations/thread/",
            {
                "project_id": project_id,
                "subject": "Framework AIDA",
                "angle": "Version simple",
                "audience": "Debutants",
                "tone": "Pedagogique",
                "objective": "Eduquer",
                "call_to_action": "Suivez pour plus de frameworks",
                "template_name": "Thread educatif classique",
                "length": "medium",
            },
            format="json",
        )
        self.assertEqual(generation_response.status_code, status.HTTP_200_OK)
        self.assertEqual(generation_response.data["wallet"]["balance"], 45)
        self.assertGreater(len(generation_response.data["generation"]["tweets"]), 0)
        self.assertIn("draft", generation_response.data)
        self.assertEqual(generation_response.data["draft"]["status"], "draft")

        history_response = self.client.get("/api/content/generations/thread/history/")
        self.assertEqual(history_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(history_response.data), 1)

    @patch("apps.content.views.post_thread_to_x")
    def test_update_schedule_and_publish_thread_draft(self, post_thread_mock):
        generation_response = self.client.post(
            "/api/content/generations/thread/",
            {
                "subject": "Framework AIDA",
                "angle": "Version simple",
                "audience": "Debutants",
                "tone": "Pedagogique",
                "objective": "Eduquer",
                "call_to_action": "Suivez pour plus de frameworks",
                "template_name": "Thread educatif classique",
                "length": "medium",
            },
            format="json",
        )
        draft_id = generation_response.data["draft"]["id"]

        update_response = self.client.patch(
            f"/api/content/drafts/thread/{draft_id}/",
            {
                "title": "Framework AIDA retravaille",
                "tweets": [
                    {"position": 1, "label": "Hook", "text": "Premier tweet"},
                    {"position": 2, "label": "CTA", "text": "Deuxieme tweet"},
                ],
            },
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data["title"], "Framework AIDA retravaille")
        self.assertEqual(update_response.data["tweet_count"], 2)

        scheduled_for = (timezone.now() + timedelta(hours=2)).isoformat()
        schedule_response = self.client.post(
            f"/api/content/drafts/thread/{draft_id}/schedule/",
            {"scheduled_for": scheduled_for},
            format="json",
        )
        self.assertEqual(schedule_response.status_code, status.HTTP_200_OK)
        self.assertEqual(schedule_response.data["status"], ThreadDraft.Status.SCHEDULED)

        XConnection.objects.create(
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
        post_thread_mock.return_value = {
            "post_ids": ["111", "222"],
            "published_url": "https://x.com/thread_user/status/111",
        }

        publish_response = self.client.post(
            f"/api/content/drafts/thread/{draft_id}/publish/",
            {},
            format="json",
        )
        self.assertEqual(publish_response.status_code, status.HTTP_200_OK)
        self.assertEqual(publish_response.data["status"], ThreadDraft.Status.PUBLISHED)
        self.assertEqual(publish_response.data["published_platform"], "x")
        self.assertIsNotNone(publish_response.data["published_at"])
