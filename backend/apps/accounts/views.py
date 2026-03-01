from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core import signing
from django.utils import timezone
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from apps.credits.models import CreditWallet, Plan
from apps.onboarding.models import OnboardingProfile
from apps.workspaces.models import Workspace, WorkspaceMembership
from django.conf import settings

from .serializers import (
    ForgotPasswordSerializer,
    LoginSerializer,
    ResetPasswordSerializer,
    SignupSerializer,
    UserSerializer,
    UserUpdateSerializer,
)

User = get_user_model()


def build_auth_payload(user):
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)
    return {
        "user": UserSerializer(user).data,
        "access_token": access_token,
        "refresh_token": str(refresh),
    }


def set_auth_cookies(response, payload):
    response.set_cookie(
        "refresh_token",
        payload["refresh_token"],
        httponly=True,
        secure=settings.COOKIE_SECURE,
        samesite=settings.COOKIE_SAMESITE,
        max_age=int(settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()),
    )
    response.set_cookie(
        "access_token",
        payload["access_token"],
        httponly=True,
        secure=settings.COOKIE_SECURE,
        samesite=settings.COOKIE_SAMESITE,
        max_age=int(settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds()),
    )


class SignupView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        workspace = Workspace.objects.create(name=user.full_name, owner=user)
        WorkspaceMembership.objects.create(
            user=user,
            workspace=workspace,
            role=WorkspaceMembership.Role.OWNER,
        )

        plan, _ = Plan.objects.get_or_create(
            code="starter",
            defaults={
                "name": "Starter",
                "monthly_credits": 50,
            },
        )
        CreditWallet.objects.create(
            workspace=workspace,
            plan=plan,
            balance=plan.monthly_credits,
            cycle_credits=plan.monthly_credits,
            cycle_renews_at=timezone.now() + timedelta(days=30),
        )
        OnboardingProfile.objects.get_or_create(user=user)

        payload = build_auth_payload(user)
        response = Response(
            {
                "user": payload["user"],
                "access_token": payload["access_token"],
            },
            status=status.HTTP_201_CREATED,
        )
        set_auth_cookies(response, payload)
        return response


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        payload = build_auth_payload(serializer.validated_data["user"])
        response = Response(
            {
                "user": payload["user"],
                "access_token": payload["access_token"],
            }
        )
        set_auth_cookies(response, payload)
        return response


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        response.delete_cookie("refresh_token")
        response.delete_cookie("access_token")
        return response


class RefreshView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        raw_refresh = request.COOKIES.get("refresh_token")
        if not raw_refresh:
            return Response({"detail": "Refresh token missing."}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            refresh = RefreshToken(raw_refresh)
            user = User.objects.get(id=refresh["user_id"])
        except Exception:
            return Response({"detail": "Invalid refresh token."}, status=status.HTTP_401_UNAUTHORIZED)

        payload = build_auth_payload(user)
        response = Response(
            {
                "user": payload["user"],
                "access_token": payload["access_token"],
            }
        )
        set_auth_cookies(response, payload)
        return response


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(UserSerializer(request.user).data)


class ForgotPasswordView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"detail": "If the account exists, a reset token has been generated."})

        token = signing.dumps(
            {
                "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                "token": default_token_generator.make_token(user),
            },
            salt="password-reset",
        )
        return Response({"detail": "Reset token generated.", "token": token})


class ResetPasswordView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            payload = signing.loads(
                serializer.validated_data["token"],
                salt="password-reset",
                max_age=86400,
            )
            user = User.objects.get(pk=force_str(urlsafe_base64_decode(payload["uid"])))
        except Exception:
            return Response({"detail": "Invalid or expired reset token."}, status=status.HTTP_400_BAD_REQUEST)

        if not default_token_generator.check_token(user, payload["token"]):
            return Response({"detail": "Invalid or expired reset token."}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(serializer.validated_data["password"])
        user.save(update_fields=["password"])
        return Response({"detail": "Password has been reset."})
