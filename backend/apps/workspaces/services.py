from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from apps.credits.models import CreditWallet, Plan

from .models import Workspace, WorkspaceMembership


@transaction.atomic
def get_or_create_active_membership(user):
    membership = (
        WorkspaceMembership.objects.select_related("workspace")
        .filter(user=user)
        .order_by("created_at")
        .first()
    )
    if membership:
        workspace = membership.workspace
        _ensure_workspace_wallet(workspace)
        return membership

    workspace = Workspace.objects.create(name=user.full_name, owner=user)
    membership = WorkspaceMembership.objects.create(
        user=user,
        workspace=workspace,
        role=WorkspaceMembership.Role.OWNER,
    )
    _ensure_workspace_wallet(workspace)
    return membership


def _ensure_workspace_wallet(workspace):
    if hasattr(workspace, "wallet"):
        return workspace.wallet

    plan, _ = Plan.objects.get_or_create(
        code="starter",
        defaults={
            "name": "Starter",
            "monthly_credits": 50,
        },
    )
    wallet, _ = CreditWallet.objects.get_or_create(
        workspace=workspace,
        defaults={
            "plan": plan,
            "balance": plan.monthly_credits,
            "cycle_credits": plan.monthly_credits,
            "cycle_renews_at": timezone.now() + timedelta(days=30),
        },
    )
    return wallet
