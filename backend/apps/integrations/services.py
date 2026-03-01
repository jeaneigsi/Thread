import base64
import hashlib
import json
import logging
import secrets
import time
from datetime import timedelta
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.conf import settings
from django.utils import timezone
from rest_framework import serializers

from .models import XConnection, XOAuthState

logger = logging.getLogger(__name__)


class XIntegrationError(serializers.ValidationError):
    pass


def get_x_redirect_uri():
    return getattr(settings, "X_REDIRECT_URI", "").strip()


def assert_x_configured():
    if not getattr(settings, "X_CLIENT_ID", "").strip():
        raise XIntegrationError({"detail": "X OAuth is not configured. Missing X_CLIENT_ID."})
    if not get_x_redirect_uri():
        raise XIntegrationError({"detail": "X OAuth is not configured. Missing X_REDIRECT_URI."})


def _build_basic_auth_header():
    client_id = getattr(settings, "X_CLIENT_ID", "").strip()
    client_secret = getattr(settings, "X_CLIENT_SECRET", "").strip()
    if not client_secret:
        return None
    encoded = base64.b64encode(f"{client_id}:{client_secret}".encode("utf-8")).decode("utf-8")
    return f"Basic {encoded}"


def _request_json(url, *, method="GET", data=None, headers=None, operation="X API request"):
    payload = None
    request_headers = headers.copy() if headers else {}
    if data is not None:
        if request_headers.get("Content-Type") == "application/x-www-form-urlencoded":
            payload = urlencode(data).encode("utf-8")
        else:
            request_headers.setdefault("Content-Type", "application/json")
            payload = json.dumps(data).encode("utf-8")

    request = Request(url, data=payload, headers=request_headers, method=method)
    attempts = 3

    for attempt in range(1, attempts + 1):
        try:
            with urlopen(request, timeout=20) as response:
                body = response.read().decode("utf-8")
                return json.loads(body) if body else {}
        except HTTPError as exc:
            body = exc.read().decode("utf-8")
            try:
                detail = json.loads(body) if body else {}
            except json.JSONDecodeError:
                detail = {"detail": body or "X API request failed."}

            logger.warning(
                "%s failed against %s with HTTP %s on attempt %s/%s. Response body: %s",
                operation,
                url,
                exc.code,
                attempt,
                attempts,
                body or "<empty>",
            )

            if exc.code >= 500 and attempt < attempts:
                time.sleep(attempt)
                continue

            message = detail.get("detail") if isinstance(detail, dict) else None
            raise XIntegrationError(
                {
                    "detail": message or f"{operation} failed with HTTP {exc.code} on X.",
                    "provider_status": exc.code,
                    "provider_url": url,
                }
            ) from exc
        except URLError as exc:
            logger.warning(
                "%s could not reach %s on attempt %s/%s: %s",
                operation,
                url,
                attempt,
                attempts,
                exc,
            )
            if attempt < attempts:
                time.sleep(attempt)
                continue
            raise XIntegrationError({"detail": f"{operation} could not reach X API."}) from exc


def _create_pkce_pair():
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode("utf-8")).digest()).decode("utf-8").rstrip("=")
    return verifier, challenge


def _token_headers():
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    basic_auth = _build_basic_auth_header()
    if basic_auth:
        headers["Authorization"] = basic_auth
    return headers


def create_x_authorization_request(*, user, workspace, redirect_to="/integration-x"):
    assert_x_configured()

    verifier, challenge = _create_pkce_pair()
    state_value = secrets.token_urlsafe(32)
    oauth_state = XOAuthState.objects.create(
        user=user,
        workspace=workspace,
        state=state_value,
        code_verifier=verifier,
        expires_at=timezone.now() + timedelta(minutes=15),
        redirect_to=redirect_to or "/integration-x",
    )

    scopes = getattr(settings, "X_OAUTH_SCOPES", [])
    query = urlencode(
        {
            "response_type": "code",
            "client_id": settings.X_CLIENT_ID,
            "redirect_uri": get_x_redirect_uri(),
            "scope": " ".join(scopes),
            "state": oauth_state.state,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        }
    )
    return {
        "authorization_url": f"{settings.X_OAUTH_AUTHORIZE_URL}?{query}",
        "state": oauth_state.state,
    }


def _exchange_code_for_token(*, code, code_verifier):
    data = {
        "code": code,
        "grant_type": "authorization_code",
        "client_id": settings.X_CLIENT_ID,
        "redirect_uri": get_x_redirect_uri(),
        "code_verifier": code_verifier,
    }
    return _request_json(
        settings.X_OAUTH_TOKEN_URL,
        method="POST",
        data=data,
        headers=_token_headers(),
        operation="X OAuth token exchange",
    )


def _refresh_access_token(connection):
    if not connection.refresh_token:
        raise XIntegrationError({"detail": "The X connection cannot be refreshed. Please reconnect the account."})

    data = {
        "refresh_token": connection.refresh_token,
        "grant_type": "refresh_token",
        "client_id": settings.X_CLIENT_ID,
    }
    token_data = _request_json(
        settings.X_OAUTH_TOKEN_URL,
        method="POST",
        data=data,
        headers=_token_headers(),
        operation="X OAuth token refresh",
    )
    _update_connection_tokens(connection, token_data)
    return connection


def _update_connection_tokens(connection, token_data):
    expires_in = token_data.get("expires_in")
    connection.access_token = token_data["access_token"]
    connection.refresh_token = token_data.get("refresh_token", connection.refresh_token)
    connection.token_type = token_data.get("token_type", connection.token_type or "bearer")
    connection.token_expires_at = (
        timezone.now() + timedelta(seconds=int(expires_in))
        if expires_in
        else None
    )
    connection.save(
        update_fields=[
            "access_token",
            "refresh_token",
            "token_type",
            "token_expires_at",
            "last_synced_at",
        ]
    )


def _authorized_get(url, access_token):
    return _request_json(
        url,
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        operation="X authenticated GET",
    )


def fetch_x_profile(access_token):
    params = urlencode({"user.fields": "id,name,username,profile_image_url,public_metrics"})
    response = _request_json(
        f"{settings.X_API_BASE_URL}/users/me?{params}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        operation="X profile fetch",
    )
    return response.get("data", {})


def complete_x_oauth_callback(*, code, state):
    oauth_state = (
        XOAuthState.objects.select_related("workspace", "user")
        .filter(state=state, used_at__isnull=True)
        .first()
    )
    if not oauth_state or oauth_state.expires_at <= timezone.now():
        raise XIntegrationError({"detail": "This X authorization request is invalid or expired."})

    token_data = _exchange_code_for_token(code=code, code_verifier=oauth_state.code_verifier)
    profile = {}
    profile_sync_pending = False
    profile_sync_error = None

    try:
        profile = fetch_x_profile(token_data["access_token"])
    except XIntegrationError as exc:
        detail = exc.detail if isinstance(exc.detail, dict) else {"detail": str(exc.detail)}
        provider_status = detail.get("provider_status")
        try:
            provider_status_code = int(provider_status)
        except (TypeError, ValueError):
            provider_status_code = None

        if provider_status_code and provider_status_code >= 500:
            profile_sync_pending = True
            profile_sync_error = detail.get("detail")
            logger.warning(
                "X OAuth completed but profile fetch is temporarily unavailable. Continuing with a partial connection. Detail: %s",
                detail,
            )
        else:
            raise

    connection, _ = XConnection.objects.update_or_create(
        workspace=oauth_state.workspace,
        defaults={
            "connected_by": oauth_state.user,
            "x_user_id": str(profile.get("id", "")),
            "username": profile.get("username", ""),
            "display_name": profile.get("name", ""),
            "profile_image_url": profile.get("profile_image_url", ""),
            "scopes": token_data.get("scope", "").split(),
            "access_token": token_data["access_token"],
            "refresh_token": token_data.get("refresh_token", ""),
            "token_type": token_data.get("token_type", "bearer"),
            "token_expires_at": (
                timezone.now() + timedelta(seconds=int(token_data["expires_in"]))
                if token_data.get("expires_in")
                else None
            ),
            "metadata": {
                "public_metrics": profile.get("public_metrics", {}),
                "profile_sync_pending": profile_sync_pending,
                "profile_sync_error": profile_sync_error,
            },
            "is_active": True,
        },
    )

    oauth_state.used_at = timezone.now()
    oauth_state.save(update_fields=["used_at"])
    return connection, oauth_state.redirect_to


def get_active_x_connection(workspace):
    return XConnection.objects.filter(workspace=workspace, is_active=True).first()


def resync_x_connection(connection):
    if connection.token_expires_at and connection.token_expires_at <= timezone.now():
        _refresh_access_token(connection)

    profile = fetch_x_profile(connection.access_token)
    connection.username = profile.get("username", connection.username)
    connection.display_name = profile.get("name", connection.display_name)
    connection.profile_image_url = profile.get("profile_image_url", connection.profile_image_url)
    connection.metadata = {
        **(connection.metadata or {}),
        "public_metrics": profile.get("public_metrics", {}),
        "profile_sync_pending": False,
        "profile_sync_error": None,
    }
    connection.last_synced_at = timezone.now()
    connection.save(update_fields=["username", "display_name", "profile_image_url", "metadata", "last_synced_at"])
    return connection


def disconnect_x_connection(connection):
    connection.is_active = False
    connection.save(update_fields=["is_active", "last_synced_at"])
    return connection


def post_thread_to_x(*, connection, tweets):
    if connection.token_expires_at and connection.token_expires_at <= timezone.now():
        _refresh_access_token(connection)

    created_ids = []
    previous_tweet_id = None

    for tweet in tweets:
        payload = {"text": tweet["text"]}
        if previous_tweet_id:
            payload["reply"] = {"in_reply_to_tweet_id": previous_tweet_id}

        response = _request_json(
            f"{settings.X_API_BASE_URL}/tweets",
            method="POST",
            data=payload,
            headers={
                "Authorization": f"Bearer {connection.access_token}",
            },
            operation="X thread publish",
        )
        previous_tweet_id = response.get("data", {}).get("id")
        if previous_tweet_id:
            created_ids.append(previous_tweet_id)

    published_url = f"https://x.com/{connection.username}/status/{created_ids[0]}" if created_ids and connection.username else ""
    return {
        "post_ids": created_ids,
        "published_url": published_url,
    }
