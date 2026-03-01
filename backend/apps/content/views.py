from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.integrations.services import XIntegrationError, get_active_x_connection, post_thread_to_x
from apps.workspaces.services import get_or_create_active_membership

from .models import ContentTemplate, Project, ThreadDraft, ThreadGeneration
from .serializers import (
    ContentTemplateSerializer,
    ProjectListSerializer,
    ProjectSerializer,
    ThreadDraftScheduleSerializer,
    ThreadDraftSerializer,
    ThreadDraftUpdateSerializer,
    ThreadGenerationRequestSerializer,
    ThreadGenerationSerializer,
)
from .services import create_thread_generation, publish_thread_draft, schedule_thread_draft


def get_active_membership(user):
    return get_or_create_active_membership(user)


def get_thread_draft(*, membership, draft_id):
    return get_object_or_404(
        ThreadDraft.objects.select_related("project", "source_generation"),
        id=draft_id,
        workspace=membership.workspace,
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
        generation, draft, wallet = create_thread_generation(
            membership=membership,
            user=request.user,
            data=serializer.validated_data,
        )
        return Response(
            {
                "generation": ThreadGenerationSerializer(generation).data,
                "draft": ThreadDraftSerializer(draft).data,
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


class ThreadDraftCollectionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        membership = get_active_membership(request.user)
        drafts = ThreadDraft.objects.filter(workspace=membership.workspace)

        status_value = request.query_params.get("status")
        search = request.query_params.get("search")
        if status_value and status_value != "all":
            drafts = drafts.filter(status=status_value)
        if search:
            drafts = drafts.filter(Q(title__icontains=search) | Q(subject__icontains=search))

        return Response(ThreadDraftSerializer(drafts[:24], many=True).data)


class ThreadDraftDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, draft_id):
        membership = get_active_membership(request.user)
        draft = get_thread_draft(membership=membership, draft_id=draft_id)
        return Response(ThreadDraftSerializer(draft).data)

    def patch(self, request, draft_id):
        membership = get_active_membership(request.user)
        draft = get_thread_draft(membership=membership, draft_id=draft_id)
        serializer = ThreadDraftUpdateSerializer(draft, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(
            status=ThreadDraft.Status.DRAFT,
            scheduled_for=None,
            published_at=None,
            published_platform="",
            external_post_ids=[],
            published_url="",
        )
        return Response(ThreadDraftSerializer(draft).data)


class ThreadDraftPublishView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, draft_id):
        membership = get_active_membership(request.user)
        draft = get_thread_draft(membership=membership, draft_id=draft_id)
        connection = get_active_x_connection(membership.workspace)
        if not connection:
            raise XIntegrationError({"detail": "Connect an X account before publishing a thread."})

        published_thread = post_thread_to_x(connection=connection, tweets=draft.tweets)
        publish_thread_draft(
            draft=draft,
            platform="x",
            external_post_ids=published_thread["post_ids"],
            published_url=published_thread["published_url"],
        )
        return Response(ThreadDraftSerializer(draft).data)


class ThreadDraftScheduleView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, draft_id):
        membership = get_active_membership(request.user)
        draft = get_thread_draft(membership=membership, draft_id=draft_id)
        serializer = ThreadDraftScheduleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        schedule_thread_draft(draft=draft, scheduled_for=serializer.validated_data["scheduled_for"])
        return Response(ThreadDraftSerializer(draft).data)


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
