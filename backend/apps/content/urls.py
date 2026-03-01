from django.urls import path

from .views import (
    ProjectCollectionView,
    ProjectDetailView,
    RecentProjectView,
    ThreadGenerationHistoryView,
    ThreadGenerationView,
)

urlpatterns = [
    path("projects/", ProjectCollectionView.as_view(), name="project-collection"),
    path("projects/recent/", RecentProjectView.as_view(), name="project-recent"),
    path("projects/<uuid:project_id>/", ProjectDetailView.as_view(), name="project-detail"),
    path("generations/thread/", ThreadGenerationView.as_view(), name="thread-generation"),
    path("generations/thread/history/", ThreadGenerationHistoryView.as_view(), name="thread-generation-history"),
]
