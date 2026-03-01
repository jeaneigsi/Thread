from django.utils.timesince import timesince
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.content.models import ContentTemplate, Project, ThreadGeneration
from apps.credits.models import CreditWallet

from .models import WorkspaceMembership
from .serializers import WorkspaceMemberSerializer, WorkspaceSummarySerializer


def get_active_membership(user):
    return (
        WorkspaceMembership.objects.select_related("workspace", "user")
        .filter(user=user)
        .order_by("created_at")
        .first()
    )


class CurrentWorkspaceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        workspace = membership.workspace
        members = WorkspaceMembership.objects.select_related("user").filter(workspace=workspace).order_by("created_at")
        wallet = CreditWallet.objects.filter(workspace=workspace).select_related("plan").first()

        recent_generations = [
            {
                "type": "thread_generation",
                "actor_name": generation.created_by.full_name,
                "action": "a genere un thread",
                "target": generation.subject,
                "time_label": f"Il y a {timesince(generation.created_at).split(',')[0]}",
            }
            for generation in ThreadGeneration.objects.select_related("created_by").filter(workspace=workspace)[:4]
        ]

        recent_templates = [
            {
                "type": "template_created",
                "actor_name": template.created_by.full_name if template.created_by else "Systeme",
                "action": "a ajoute un template",
                "target": template.name,
                "time_label": f"Il y a {timesince(template.updated_at).split(',')[0]}",
            }
            for template in ContentTemplate.objects.select_related("created_by").filter(workspace=workspace)[:2]
        ]

        recent_projects = [
            {
                "type": "project_updated",
                "actor_name": project.created_by.full_name,
                "action": "a mis a jour un projet",
                "target": project.title,
                "time_label": f"Il y a {timesince(project.updated_at).split(',')[0]}",
            }
            for project in Project.objects.select_related("created_by").filter(workspace=workspace)[:2]
        ]

        activity = (recent_generations + recent_templates + recent_projects)[:6]

        return Response(
            {
                "workspace": WorkspaceSummarySerializer(workspace, context={"membership": membership}).data,
                "members": WorkspaceMemberSerializer(members, many=True).data,
                "member_count": members.count(),
                "plan": {
                    "code": wallet.plan.code if wallet and wallet.plan else None,
                    "name": wallet.plan.name if wallet and wallet.plan else None,
                }
                if wallet
                else None,
                "wallet": {
                    "balance": wallet.balance,
                    "cycle_credits": wallet.cycle_credits,
                    "cycle_renews_at": wallet.cycle_renews_at,
                }
                if wallet
                else None,
                "recent_activity": activity,
            }
        )
