from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from apps.common.models import FeatureFlag, LLMModel, Provider
from apps.content.models import ContentTemplate
from apps.credits.models import Plan

User = get_user_model()


PLANS = [
    {
        "code": "starter",
        "name": "Starter",
        "description": "Plan de demarrage pour les createurs solo.",
        "monthly_credits": 50,
        "is_active": True,
        "sort_order": 10,
    },
    {
        "code": "pro",
        "name": "Pro",
        "description": "Plan avance pour une production plus reguliere.",
        "monthly_credits": 250,
        "is_active": True,
        "sort_order": 20,
    },
    {
        "code": "team",
        "name": "Team",
        "description": "Plan collaboratif pour workspaces equipe.",
        "monthly_credits": 1000,
        "is_active": True,
        "sort_order": 30,
    },
]

PROVIDERS = [
    {"code": "gemini", "provider_type": Provider.ProviderType.LLM, "name": "Google Gemini", "is_active": True},
    {"code": "openai", "provider_type": Provider.ProviderType.LLM, "name": "OpenAI", "is_active": True},
    {"code": "anthropic", "provider_type": Provider.ProviderType.LLM, "name": "Anthropic", "is_active": True},
    {"code": "x", "provider_type": Provider.ProviderType.SOCIAL, "name": "X", "is_active": True},
    {"code": "lemonsqueezy", "provider_type": Provider.ProviderType.BILLING, "name": "Lemon Squeezy", "is_active": True},
]

LLM_MODELS = [
    {
        "provider_code": "gemini",
        "model_key": "gemini-2.0-flash",
        "label": "Gemini 2.0 Flash",
        "supports_streaming": True,
        "supports_json_mode": True,
        "input_cost_per_million": 0,
        "output_cost_per_million": 0,
        "is_active": True,
    },
    {
        "provider_code": "openai",
        "model_key": "gpt-4.1-mini",
        "label": "GPT-4.1 Mini",
        "supports_streaming": True,
        "supports_json_mode": True,
        "input_cost_per_million": 0,
        "output_cost_per_million": 0,
        "is_active": True,
    },
    {
        "provider_code": "anthropic",
        "model_key": "claude-3-5-sonnet",
        "label": "Claude 3.5 Sonnet",
        "supports_streaming": True,
        "supports_json_mode": True,
        "input_cost_per_million": 0,
        "output_cost_per_million": 0,
        "is_active": True,
    },
]

FEATURE_FLAGS = [
    {
        "code": "billing_enabled",
        "name": "Billing Enabled",
        "description": "Active le billing et la gestion de plans payants.",
        "is_active": False,
        "rollout_scope": FeatureFlag.RolloutScope.GLOBAL,
    },
    {
        "code": "x_integration_enabled",
        "name": "X Integration Enabled",
        "description": "Active la connexion et la publication vers X.",
        "is_active": False,
        "rollout_scope": FeatureFlag.RolloutScope.GLOBAL,
    },
    {
        "code": "pdf_export_enabled",
        "name": "PDF Export Enabled",
        "description": "Active les exports PDF.",
        "is_active": False,
        "rollout_scope": FeatureFlag.RolloutScope.GLOBAL,
    },
    {
        "code": "quiz_generation_enabled",
        "name": "Quiz Generation Enabled",
        "description": "Active la generation de quiz.",
        "is_active": False,
        "rollout_scope": FeatureFlag.RolloutScope.GLOBAL,
    },
    {
        "code": "team_workspace_enabled",
        "name": "Team Workspace Enabled",
        "description": "Active les workspaces collaboratifs et invitations.",
        "is_active": False,
        "rollout_scope": FeatureFlag.RolloutScope.GLOBAL,
    },
]

SYSTEM_TEMPLATES = [
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Thread educatif classique",
        "slug": "thread-educatif-classique",
        "description": "Structure simple avec hook, progression et conclusion.",
        "structure_json": {"sections": ["hook", "points_cles", "synthese", "cta"]},
        "rules_json": {"default_length": "medium"},
        "is_system": True,
        "is_active": True,
    },
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Storytelling + lecon",
        "slug": "storytelling-lecon",
        "description": "Commence par un cas ou une histoire puis tire la lecon.",
        "structure_json": {"sections": ["hook", "story", "lesson", "cta"]},
        "rules_json": {"default_length": "medium"},
        "is_system": True,
        "is_active": True,
    },
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Listicle pedagogique",
        "slug": "listicle-pedagogique",
        "description": "Liste numerotee avec explications progressives.",
        "structure_json": {"sections": ["hook", "list_items", "summary", "cta"]},
        "rules_json": {"default_length": "long"},
        "is_system": True,
        "is_active": True,
    },
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Mythe vs realite",
        "slug": "mythe-vs-realite",
        "description": "Debunking pedagogique autour d'une croyance commune.",
        "structure_json": {"sections": ["hook", "myth", "reality", "proof", "cta"]},
        "rules_json": {"default_length": "medium"},
        "is_system": True,
        "is_active": True,
    },
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Framework explique",
        "slug": "framework-explique",
        "description": "Explique un framework en etapes simples.",
        "structure_json": {"sections": ["hook", "definition", "steps", "example", "cta"]},
        "rules_json": {"default_length": "medium"},
        "is_system": True,
        "is_active": True,
    },
    {
        "template_type": ContentTemplate.TemplateType.THREAD,
        "scope": ContentTemplate.Scope.SYSTEM,
        "name": "Etude de cas",
        "slug": "etude-de-cas",
        "description": "Structure pour transformer un cas concret en thread pedagogique.",
        "structure_json": {"sections": ["hook", "context", "actions", "results", "lesson", "cta"]},
        "rules_json": {"default_length": "long"},
        "is_system": True,
        "is_active": True,
    },
]


class Command(BaseCommand):
    help = "Seed idempotent system data required for a usable PostgreSQL bootstrap."

    def handle(self, *args, **options):
        self.seed_plans()
        self.seed_providers()
        self.seed_llm_models()
        self.seed_feature_flags()
        self.seed_templates()
        self.stdout.write(self.style.SUCCESS("System data bootstrapped."))

    def seed_plans(self):
        for payload in PLANS:
            Plan.objects.update_or_create(code=payload["code"], defaults=payload)

    def seed_providers(self):
        for payload in PROVIDERS:
            Provider.objects.update_or_create(code=payload["code"], defaults=payload)

    def seed_llm_models(self):
        for payload in LLM_MODELS:
            provider = Provider.objects.get(code=payload["provider_code"])
            defaults = {
                "label": payload["label"],
                "supports_streaming": payload["supports_streaming"],
                "supports_json_mode": payload["supports_json_mode"],
                "input_cost_per_million": payload["input_cost_per_million"],
                "output_cost_per_million": payload["output_cost_per_million"],
                "is_active": payload["is_active"],
            }
            LLMModel.objects.update_or_create(
                provider=provider,
                model_key=payload["model_key"],
                defaults=defaults,
            )

    def seed_feature_flags(self):
        for payload in FEATURE_FLAGS:
            FeatureFlag.objects.update_or_create(code=payload["code"], defaults=payload)

    def seed_templates(self):
        for payload in SYSTEM_TEMPLATES:
            ContentTemplate.objects.update_or_create(
                scope=payload["scope"],
                workspace=None,
                slug=payload["slug"],
                defaults=payload,
            )
