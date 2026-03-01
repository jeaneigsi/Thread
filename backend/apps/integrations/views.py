from urllib.parse import urlencode

from django.conf import settings
from django.http import HttpResponseRedirect
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.workspaces.services import get_or_create_active_membership

from .serializers import XConnectionSerializer
from .services import (
    XIntegrationError,
    complete_x_oauth_callback,
    create_x_authorization_request,
    disconnect_x_connection,
    get_active_x_connection,
    resync_x_connection,
)


def get_active_membership(user):
    return get_or_create_active_membership(user)


class XStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        connection = get_active_x_connection(membership.workspace) if membership else None
        if not connection:
            return Response({"connected": False, "is_active": False, "scopes": []})
        return Response(XConnectionSerializer(connection).data)


class XConnectView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        membership = get_active_membership(request.user)
        redirect_to = request.data.get("redirect_to", "/integration-x")
        payload = create_x_authorization_request(
            user=request.user,
            workspace=membership.workspace,
            redirect_to=redirect_to,
        )
        return Response(payload, status=201)


class XCallbackView(APIView):
    authentication_classes = []
    permission_classes = []

    def get(self, request):
        code = request.query_params.get("code")
        state = request.query_params.get("state")
        frontend_base = getattr(settings, "FRONTEND_BASE_URL", "http://localhost:8080").rstrip("/")

        try:
            if not code or not state:
                raise XIntegrationError({"detail": "Missing X OAuth callback parameters."})
            _, redirect_to = complete_x_oauth_callback(code=code, state=state)
            query = urlencode({"status": "connected"})
            return HttpResponseRedirect(f"{frontend_base}{redirect_to}?{query}")
        except XIntegrationError as exc:
            detail = exc.detail
            if isinstance(detail, dict):
                message = detail.get("detail", "X connection failed.")
            else:
                message = "X connection failed."
            query = urlencode({"status": "error", "message": message})
            return HttpResponseRedirect(f"{frontend_base}/integration-x?{query}")


class XDisconnectView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        membership = get_active_membership(request.user)
        connection = get_active_x_connection(membership.workspace) if membership else None
        if not connection:
            return Response({"connected": False, "is_active": False, "scopes": []})
        disconnect_x_connection(connection)
        return Response({"connected": False, "is_active": False, "scopes": []})


class XResyncView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        membership = get_active_membership(request.user)
        connection = get_active_x_connection(membership.workspace) if membership else None
        if not connection:
            return Response({"detail": "No active X connection for this workspace."}, status=400)
        connection = resync_x_connection(connection)
        return Response(XConnectionSerializer(connection).data)
