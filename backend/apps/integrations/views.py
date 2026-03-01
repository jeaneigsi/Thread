import logging
from urllib.parse import urlencode

from django.conf import settings
from django.http import HttpResponse, HttpResponseRedirect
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

logger = logging.getLogger(__name__)


def build_frontend_redirect_response(*, frontend_base, redirect_to, query_params):
    target = f"{frontend_base}{redirect_to}?{urlencode(query_params)}"

    if not getattr(settings, "DEV_FRONTEND_BRIDGE", False):
        return HttpResponseRedirect(target)

    readiness_url = f"{frontend_base}/@vite/client"
    html = f"""<!doctype html>
<html lang="fr">
  <head>
    <meta charset="utf-8" />
    <title>Redirection vers l'application</title>
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <style>
      body {{
        font-family: system-ui, sans-serif;
        display: grid;
        place-items: center;
        min-height: 100vh;
        margin: 0;
        background: #f6f4ee;
        color: #1f1f1f;
      }}
      .box {{
        width: min(560px, calc(100vw - 32px));
        background: #fff;
        border: 1px solid #e7e2d8;
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.08);
      }}
      p {{ margin: 0 0 12px; line-height: 1.5; }}
      a {{ color: #0f766e; }}
    </style>
  </head>
  <body>
    <div class="box">
      <p>Retour vers l'application en cours.</p>
      <p>Si la page ne se charge pas automatiquement, utilisez ce lien :
        <a href="{target}">ouvrir l'application</a>
      </p>
    </div>
    <script>
      const readinessUrl = {readiness_url!r};
      const targetUrl = {target!r};
      let attempts = 0;
      const maxAttempts = 20;

      const go = () => window.location.replace(targetUrl);

      const waitForFrontend = async () => {{
        attempts += 1;
        try {{
          const response = await fetch(readinessUrl, {{ cache: "no-store", mode: "cors" }});
          if (response.ok) {{
            go();
            return;
          }}
        }} catch (error) {{
        }}

        if (attempts >= maxAttempts) {{
          go();
          return;
        }}

        window.setTimeout(waitForFrontend, 250);
      }};

      waitForFrontend();
    </script>
  </body>
</html>"""
    return HttpResponse(html)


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
            connection, redirect_to = complete_x_oauth_callback(code=code, state=state)
            status_value = (
                "connected_partial"
                if (connection.metadata or {}).get("profile_sync_pending")
                else "connected"
            )
            return build_frontend_redirect_response(
                frontend_base=frontend_base,
                redirect_to=redirect_to,
                query_params={"status": status_value},
            )
        except XIntegrationError as exc:
            detail = exc.detail
            if isinstance(detail, dict):
                message = detail.get("detail", "X connection failed.")
            else:
                message = "X connection failed."
            logger.warning("X OAuth callback failed: %s", detail)
            return build_frontend_redirect_response(
                frontend_base=frontend_base,
                redirect_to="/integration-x",
                query_params={"status": "error", "message": message},
            )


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
