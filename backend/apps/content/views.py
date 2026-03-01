from django.db.models import Q
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.workspaces.models import WorkspaceMembership

from .models import ContentTemplate, Project, ThreadGeneration
from .serializers import (
    ContentTemplateSerializer,
    ProjectListSerializer,
    ProjectSerializer,
    ThreadGenerationRequestSerializer,
    ThreadGenerationSerializer,
)
from .services import create_thread_generation


def get_active_membership(user):
    return (
        WorkspaceMembership.objects.select_related("workspace")
        .filter(user=user)
        .order_by("created_at")
        .first()
    )


class ProjectCollectionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        projects = Project.objects.filter(workspace=membership.workspace)

        search = request.query_params.get("search")
        target_format = request.query_params.get("target_format")
        if search:
            projects = projects.filter(Q(title__icontains=search))
        if target_format and target_format != "all":
            projects = projects.filter(target_format=target_format)

        return Response(ProjectListSerializer(projects[:24], many=True).data)

    def post(self, request):
        membership = get_active_membership(request.user)
        serializer = ProjectSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        project = Project.objects.create(
            workspace=membership.workspace,
            created_by=request.user,
            **serializer.validated_data,
        )
        return Response(ProjectSerializer(project).data, status=201)


class RecentProjectView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        projects = Project.objects.filter(workspace=membership.workspace)[:4]
        return Response(ProjectListSerializer(projects, many=True).data)


class ProjectDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, project_id):
        membership = get_active_membership(request.user)
        project = Project.objects.get(id=project_id, workspace=membership.workspace)
        return Response(ProjectSerializer(project).data)

    def patch(self, request, project_id):
        membership = get_active_membership(request.user)
        project = Project.objects.get(id=project_id, workspace=membership.workspace)
        serializer = ProjectSerializer(project, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(ProjectSerializer(project).data)


class ThreadGenerationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        membership = get_active_membership(request.user)
        serializer = ThreadGenerationRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        generation, wallet = create_thread_generation(
            membership=membership,
            user=request.user,
            data=serializer.validated_data,
        )
        return Response(
            {
                "generation": ThreadGenerationSerializer(generation).data,
                "wallet": {
                    "balance": wallet.balance,
                    "cycle_credits": wallet.cycle_credits,
                    "cycle_renews_at": wallet.cycle_renews_at,
                },
            }
        )


class ThreadGenerationHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        history = ThreadGeneration.objects.filter(workspace=membership.workspace)[:8]
        return Response(ThreadGenerationSerializer(history, many=True).data)


class TemplateCollectionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        template_type = request.query_params.get("template_type")
        search = request.query_params.get("search")

        templates = ContentTemplate.objects.filter(is_active=True).filter(
            Q(scope=ContentTemplate.Scope.SYSTEM, workspace__isnull=True)
            | Q(workspace=membership.workspace)
        )

        if template_type and template_type != "all":
            templates = templates.filter(template_type=template_type)

        if search:
            templates = templates.filter(Q(name__icontains=search) | Q(description__icontains=search))

        usage_counts = {}
        for item in ThreadGeneration.objects.filter(workspace=membership.workspace).values_list("template_name", flat=True):
            if item:
                usage_counts[item] = usage_counts.get(item, 0) + 1

        serializer = ContentTemplateSerializer(
            templates[:24],
            many=True,
            context={"usage_counts": usage_counts},
        )
        return Response(serializer.data)
