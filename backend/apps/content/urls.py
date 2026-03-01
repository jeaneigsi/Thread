from django.urls import path

from .views import (
    ProjectCollectionView,
    ProjectDetailView,
    RecentProjectView,
    TemplateCollectionView,
    ThreadDraftCollectionView,
    ThreadDraftDetailView,
    ThreadDraftPublishView,
    ThreadDraftScheduleView,
    ThreadGenerationHistoryView,
    ThreadGenerationView,
)

urlpatterns = [
    path("projects/", ProjectCollectionView.as_view(), name="project-collection"),
    path("projects/recent/", RecentProjectView.as_view(), name="project-recent"),
    path("projects/<uuid:project_id>/", ProjectDetailView.as_view(), name="project-detail"),
    path("drafts/thread/", ThreadDraftCollectionView.as_view(), name="thread-draft-collection"),
    path("drafts/thread/<uuid:draft_id>/", ThreadDraftDetailView.as_view(), name="thread-draft-detail"),
    path("drafts/thread/<uuid:draft_id>/publish/", ThreadDraftPublishView.as_view(), name="thread-draft-publish"),
    path("drafts/thread/<uuid:draft_id>/schedule/", ThreadDraftScheduleView.as_view(), name="thread-draft-schedule"),
    path("templates/", TemplateCollectionView.as_view(), name="template-collection"),
    path("generations/thread/", ThreadGenerationView.as_view(), name="thread-generation"),
    path("generations/thread/history/", ThreadGenerationHistoryView.as_view(), name="thread-generation-history"),
]
