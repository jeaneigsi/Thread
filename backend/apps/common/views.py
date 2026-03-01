from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.serializers import UserSerializer
from apps.credits.serializers import CreditWalletSerializer, PlanSerializer
from apps.workspaces.services import get_or_create_active_membership


class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        return Response({"status": "ok"})


class AppBootstrapView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_or_create_active_membership(request.user)
        workspace = membership.workspace
        wallet = getattr(workspace, "wallet", None)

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
