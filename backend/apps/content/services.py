from django.db import transaction
from django.utils import timezone
from rest_framework import serializers

from apps.credits.models import CreditWallet

from .models import Project, ThreadDraft, ThreadGeneration


def build_thread_tweets(subject, angle="", audience="", tone="", objective="", call_to_action="", template_name="", length="medium"):
    total = {
        "short": 5,
        "medium": 8,
        "long": 12,
    }.get(length, 8)

    tone_text = tone or "pedagogique"
    audience_text = audience or "votre audience"
    angle_text = angle or "des exemples simples"
    objective_text = objective or "mieux comprendre le sujet"
    cta_text = call_to_action or "Dites-moi si vous voulez une version PDF ensuite."
    template_text = template_name or "Thread educatif classique"

    tweets = [
        {
            "position": 1,
            "label": "Hook",
            "text": (
                f"{subject}\n\n"
                f"Voici un thread {tone_text} pour aider {audience_text} a saisir rapidement l'essentiel.\n\n"
                "On y va."
            ),
        }
    ]

    for index in range(2, total):
        part = index - 1
        tweets.append(
            {
                "position": index,
                "label": f"Point {part}",
                "text": (
                    f"{part}/ {subject}\n\n"
                    f"Angle : {angle_text}.\n"
                    f"Objectif : {objective_text}.\n\n"
                    f"Appliquez ce point de facon concrete et gardez le template {template_text} en tete."
                ),
            }
        )

    tweets.append(
        {
            "position": total,
            "label": "CTA",
            "text": (
                f"En resume, {subject.lower()} devient beaucoup plus clair quand on le structure correctement.\n\n"
                f"{cta_text}"
            ),
        }
    )
    return tweets


@transaction.atomic
def create_thread_generation(*, membership, user, data):
    wallet = CreditWallet.objects.select_for_update().get(workspace=membership.workspace)
    credits_cost = 5
    if wallet.balance < credits_cost:
        raise serializers.ValidationError({"detail": "Not enough credits to generate a thread."})

    project = None
    project_id = data.get("project_id")
    if project_id:
        project = Project.objects.filter(id=project_id, workspace=membership.workspace).first()

    tweets = build_thread_tweets(
        subject=data["subject"],
        angle=data.get("angle", ""),
        audience=data.get("audience", ""),
        tone=data.get("tone", ""),
        objective=data.get("objective", ""),
        call_to_action=data.get("call_to_action", ""),
        template_name=data.get("template_name", ""),
        length=data.get("length", ThreadGeneration.Length.MEDIUM),
    )

    generation = ThreadGeneration.objects.create(
        workspace=membership.workspace,
        created_by=user,
        project=project,
        subject=data["subject"],
        angle=data.get("angle", ""),
        audience=data.get("audience", ""),
        tone=data.get("tone", ""),
        objective=data.get("objective", ""),
        call_to_action=data.get("call_to_action", ""),
        template_name=data.get("template_name", ""),
        length=data.get("length", ThreadGeneration.Length.MEDIUM),
        credits_spent=credits_cost,
        tweets=tweets,
    )

    draft = ThreadDraft.objects.create(
        workspace=membership.workspace,
        created_by=user,
        project=project,
        source_generation=generation,
        title=data["subject"],
        subject=data["subject"],
        audience=data.get("audience", ""),
        tone=data.get("tone", ""),
        objective=data.get("objective", ""),
        call_to_action=data.get("call_to_action", ""),
        template_name=data.get("template_name", ""),
        tweets=tweets,
    )

    wallet.balance -= credits_cost
    wallet.save(update_fields=["balance", "updated_at"])

    if project:
        project.status = Project.Status.READY
        project.last_output = tweets
        project.title = data["subject"]
        project.audience = data.get("audience", "")
        project.tone = data.get("tone", "")
        project.details = data.get("angle", "")
        project.save(update_fields=["status", "last_output", "title", "audience", "tone", "details", "updated_at"])

    return generation, draft, wallet


def schedule_thread_draft(*, draft, scheduled_for):
    draft.status = ThreadDraft.Status.SCHEDULED
    draft.scheduled_for = scheduled_for
    draft.published_at = None
    draft.published_platform = ""
    draft.external_post_ids = []
    draft.published_url = ""
    draft.save(
        update_fields=[
            "status",
            "scheduled_for",
            "published_at",
            "published_platform",
            "external_post_ids",
            "published_url",
            "updated_at",
        ]
    )

    if draft.project:
        draft.project.status = Project.Status.SCHEDULED
        draft.project.save(update_fields=["status", "updated_at"])

    return draft


def publish_thread_draft(*, draft, platform="", external_post_ids=None, published_url=""):
    draft.status = ThreadDraft.Status.PUBLISHED
    draft.published_at = timezone.now()
    draft.scheduled_for = None
    draft.published_platform = platform
    draft.external_post_ids = external_post_ids or []
    draft.published_url = published_url
    draft.save(
        update_fields=[
            "status",
            "published_at",
            "scheduled_for",
            "published_platform",
            "external_post_ids",
            "published_url",
            "updated_at",
        ]
    )

    if draft.project:
        draft.project.status = Project.Status.PUBLISHED
        draft.project.save(update_fields=["status", "updated_at"])

    return draft
