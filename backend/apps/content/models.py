import uuid

from django.conf import settings
from django.db import models

from apps.workspaces.models import Workspace


class Project(models.Model):
    class InputMode(models.TextChoices):
        SUBJECT = "subject", "Sujet / Idee"
        NOTE = "note", "Note / Brouillon"
        URL = "url", "URL / Lien"
        PDF = "pdf", "PDF / Document"
        TRANSCRIPT = "transcript", "Transcription"
        THREAD = "thread", "Thread existant"

    class TargetFormat(models.TextChoices):
        THREAD = "thread", "Thread"
        PDF = "pdf", "Fiche PDF"
        QUIZ = "quiz", "Quiz"
        ALL = "all", "Tous"

    class Status(models.TextChoices):
        DRAFT = "draft", "Brouillon"
        READY = "ready", "Pret"
        PUBLISHED = "published", "Publie"
        SCHEDULED = "scheduled", "Planifie"
        ARCHIVED = "archived", "Archive"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="projects")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="projects",
    )
    title = models.CharField(max_length=255)
    input_mode = models.CharField(max_length=32, choices=InputMode.choices, default=InputMode.SUBJECT)
    target_format = models.CharField(max_length=32, choices=TargetFormat.choices, default=TargetFormat.THREAD)
    source_text = models.TextField(blank=True)
    details = models.TextField(blank=True)
    audience = models.CharField(max_length=255, blank=True)
    tone = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.DRAFT)
    tags = models.JSONField(default=list, blank=True)
    is_starred = models.BooleanField(default=False)
    view_count = models.PositiveIntegerField(default=0)
    last_output = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-updated_at", "-created_at")

    def __str__(self):
        return self.title


class ContentTemplate(models.Model):
    class TemplateType(models.TextChoices):
        THREAD = "thread", "Thread"
        PDF = "pdf", "Fiche PDF"
        QUIZ = "quiz", "Quiz"
        EMAIL = "email", "Email"
        SUMMARY = "summary", "Resume"

    class Scope(models.TextChoices):
        SYSTEM = "system", "System"
        WORKSPACE = "workspace", "Workspace"
        PERSONAL = "personal", "Personal"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name="templates",
        blank=True,
        null=True,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="content_templates",
        blank=True,
        null=True,
    )
    template_type = models.CharField(max_length=32, choices=TemplateType.choices)
    scope = models.CharField(max_length=32, choices=Scope.choices, default=Scope.SYSTEM)
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255)
    description = models.TextField(blank=True)
    structure_json = models.JSONField(default=dict, blank=True)
    rules_json = models.JSONField(default=dict, blank=True)
    is_system = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("template_type", "name")
        unique_together = ("scope", "workspace", "slug")

    def __str__(self):
        return self.name


class ThreadGeneration(models.Model):
    class Length(models.TextChoices):
        SHORT = "short", "Court"
        MEDIUM = "medium", "Moyen"
        LONG = "long", "Long"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="thread_generations")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="thread_generations",
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="thread_generations",
    )
    subject = models.CharField(max_length=255)
    angle = models.CharField(max_length=255, blank=True)
    audience = models.CharField(max_length=255, blank=True)
    tone = models.CharField(max_length=255, blank=True)
    objective = models.CharField(max_length=255, blank=True)
    call_to_action = models.CharField(max_length=255, blank=True)
    template_name = models.CharField(max_length=255, blank=True)
    length = models.CharField(max_length=16, choices=Length.choices, default=Length.MEDIUM)
    credits_spent = models.PositiveIntegerField(default=0)
    tweets = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return self.subject


class ThreadDraft(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Brouillon"
        SCHEDULED = "scheduled", "Planifie"
        PUBLISHED = "published", "Publie"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="thread_drafts")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="thread_drafts",
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="thread_drafts",
    )
    source_generation = models.ForeignKey(
        ThreadGeneration,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="drafts",
    )
    title = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, blank=True)
    audience = models.CharField(max_length=255, blank=True)
    tone = models.CharField(max_length=255, blank=True)
    objective = models.CharField(max_length=255, blank=True)
    call_to_action = models.CharField(max_length=255, blank=True)
    template_name = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.DRAFT)
    tweets = models.JSONField(default=list, blank=True)
    published_platform = models.CharField(max_length=64, blank=True)
    external_post_ids = models.JSONField(default=list, blank=True)
    published_url = models.URLField(blank=True)
    scheduled_for = models.DateTimeField(null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-updated_at", "-created_at")

    def __str__(self):
        return self.title
