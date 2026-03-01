from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.serializers import UserSerializer
from apps.credits.serializers import CreditWalletSerializer, PlanSerializer
from apps.workspaces.models import WorkspaceMembership


class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({"status": "ok"})


class AppBootstrapView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = (
            WorkspaceMembership.objects.select_related("workspace")
            .filter(user=request.user)
            .order_by("created_at")
            .first()
        )
        workspace = membership.workspace if membership else None
        wallet = getattr(workspace, "wallet", None) if workspace else None

        return Response(
            {
                "user": UserSerializer(request.user).data,
                "active_workspace": (
                    {
                        "id": str(workspace.id),
                        "name": workspace.name,
                        "role": membership.role,
                    }
                    if workspace and membership
                    else None
                ),
                "plan": PlanSerializer(wallet.plan).data if wallet else None,
                "wallet": CreditWalletSerializer(wallet).data if wallet else None,
            }
        )
