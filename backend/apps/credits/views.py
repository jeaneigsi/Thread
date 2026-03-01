from django.utils.timesince import timesince
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.content.models import ThreadGeneration
from apps.workspaces.models import WorkspaceMembership

from .models import CreditWallet, Plan
from .serializers import CreditWalletSerializer, PlanSerializer


def get_active_membership(user):
    return (
        WorkspaceMembership.objects.select_related("workspace")
        .filter(user=user)
        .order_by("created_at")
        .first()
    )


class CreditsSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        wallet = CreditWallet.objects.select_related("plan").get(workspace=membership.workspace)
        generations = list(ThreadGeneration.objects.filter(workspace=membership.workspace)[:12])

        usage_history = [
            {
                "id": str(generation.id),
                "action": f"Thread genere : {generation.subject}",
                "credits": generation.credits_spent,
                "time_label": f"Il y a {timesince(generation.created_at).split(',')[0]}",
                "action_type": "thread",
            }
            for generation in generations
        ]

        total_spent = sum(item.credits_spent for item in generations) or 1
        action_costs = [
            {
                "action": "Generer un thread",
                "credits": sum(item.credits_spent for item in generations),
                "pct": int((sum(item.credits_spent for item in generations) / total_spent) * 100),
            }
        ]

        return Response(
            {
                "wallet": CreditWalletSerializer(wallet).data,
                "plan": PlanSerializer(wallet.plan).data,
                "used_this_cycle": max(wallet.cycle_credits - wallet.balance, 0),
                "usage_history": usage_history,
                "action_costs": action_costs,
            }
        )


class BillingSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        wallet = CreditWallet.objects.select_related("plan").get(workspace=membership.workspace)
        plans = Plan.objects.filter(is_active=True)

        return Response(
            {
                "current_plan": {
                    "code": wallet.plan.code,
                    "name": wallet.plan.name,
                    "description": wallet.plan.description,
                    "monthly_credits": wallet.plan.monthly_credits,
                    "cycle_renews_at": wallet.cycle_renews_at,
                },
                "plans": [
                    {
                        "code": plan.code,
                        "name": plan.name,
                        "description": plan.description,
                        "monthly_credits": plan.monthly_credits,
                        "is_current": plan.code == wallet.plan.code,
                    }
                    for plan in plans
                ],
                "credit_packs": [
                    {"code": "pack-200", "credits": 200, "price_label": "9 EUR"},
                    {"code": "pack-500", "credits": 500, "price_label": "19 EUR"},
                    {"code": "pack-1500", "credits": 1500, "price_label": "49 EUR"},
                ],
                "invoices": [],
            }
        )
