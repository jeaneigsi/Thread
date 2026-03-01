# Schema Logique Relationnel

Date : 1 mars 2026

Ce document traduit le MCD de [mcd.md](/mnt/c/Users/jean/Documents/2026/Thread/docs/mcd.md) en schema logique relationnel exploitable pour PostgreSQL et Django.

Le principe retenu est :
- tables metier isolees par `workspace_id` quand pertinent
- tables de reference systeme sans `workspace_id`
- references externes conservees localement
- tables de journalisation principalement append-only

## 1. Tables deja implementees

### `accounts_user`

- `id UUID PK`
- `email VARCHAR(254) UNIQUE NOT NULL`
- `full_name VARCHAR(255) NOT NULL`
- `avatar_url VARCHAR(...) NULL`
- `language VARCHAR(16) NOT NULL`
- `timezone VARCHAR(64) NOT NULL`
- `onboarding_completed BOOLEAN NOT NULL`
- `is_staff BOOLEAN NOT NULL`
- `is_superuser BOOLEAN NOT NULL`
- `is_active BOOLEAN NOT NULL`
- `last_login TIMESTAMPTZ NULL`
- `date_joined TIMESTAMPTZ NOT NULL`
- `password VARCHAR(128) NOT NULL`

Index/contraintes :
- unique `email`

### `workspaces_workspace`

- `id UUID PK`
- `name VARCHAR(255) NOT NULL`
- `slug VARCHAR(255) UNIQUE NOT NULL`
- `owner_id UUID FK -> accounts_user.id`
- `created_at TIMESTAMPTZ NOT NULL`

### `workspaces_workspacemembership`

- `id UUID PK`
- `user_id UUID FK -> accounts_user.id`
- `workspace_id UUID FK -> workspaces_workspace.id`
- `role VARCHAR(32) NOT NULL`
- `created_at TIMESTAMPTZ NOT NULL`

Contraintes :
- unique `(user_id, workspace_id)`

### `onboarding_onboardingprofile`

- `id UUID PK`
- `user_id UUID UNIQUE FK -> accounts_user.id`
- `creator_type VARCHAR(128) NULL`
- `primary_language VARCHAR(32) NULL`
- `expertise_domain VARCHAR(255) NULL`
- `objectives JSONB NOT NULL`
- `tones JSONB NOT NULL`
- `preferred_formats JSONB NOT NULL`
- `completed_at TIMESTAMPTZ NULL`
- `updated_at TIMESTAMPTZ NOT NULL`

### `credits_plan`

- `code VARCHAR(64) PK`
- `name VARCHAR(128) NOT NULL`
- `description TEXT NOT NULL DEFAULT ''`
- `monthly_credits INTEGER NOT NULL`
- `is_active BOOLEAN NOT NULL`
- `sort_order INTEGER NOT NULL`

### `credits_creditwallet`

- `id UUID PK`
- `workspace_id UUID UNIQUE FK -> workspaces_workspace.id`
- `plan_id VARCHAR(64) FK -> credits_plan.code`
- `balance INTEGER NOT NULL`
- `cycle_credits INTEGER NOT NULL`
- `cycle_renews_at TIMESTAMPTZ NOT NULL`
- `updated_at TIMESTAMPTZ NOT NULL`

### `content_project`

- `id UUID PK`
- `workspace_id UUID FK -> workspaces_workspace.id`
- `created_by_id UUID FK -> accounts_user.id`
- `title VARCHAR(255) NOT NULL`
- `input_mode VARCHAR(32) NOT NULL`
- `target_format VARCHAR(32) NOT NULL`
- `source_text TEXT NOT NULL DEFAULT ''`
- `details TEXT NOT NULL DEFAULT ''`
- `audience VARCHAR(255) NOT NULL DEFAULT ''`
- `tone VARCHAR(255) NOT NULL DEFAULT ''`
- `status VARCHAR(32) NOT NULL`
- `tags JSONB NOT NULL`
- `is_starred BOOLEAN NOT NULL`
- `view_count INTEGER NOT NULL`
- `last_output JSONB NOT NULL`
- `created_at TIMESTAMPTZ NOT NULL`
- `updated_at TIMESTAMPTZ NOT NULL`

Index recommandes :
- index `(workspace_id, updated_at DESC)`
- index `(workspace_id, status)`
- index `(workspace_id, target_format)`

### `content_threadgeneration`

- `id UUID PK`
- `workspace_id UUID FK -> workspaces_workspace.id`
- `created_by_id UUID FK -> accounts_user.id`
- `project_id UUID NULL FK -> content_project.id`
- `subject VARCHAR(255) NOT NULL`
- `angle VARCHAR(255) NOT NULL DEFAULT ''`
- `audience VARCHAR(255) NOT NULL DEFAULT ''`
- `tone VARCHAR(255) NOT NULL DEFAULT ''`
- `objective VARCHAR(255) NOT NULL DEFAULT ''`
- `call_to_action VARCHAR(255) NOT NULL DEFAULT ''`
- `template_name VARCHAR(255) NOT NULL DEFAULT ''`
- `length VARCHAR(16) NOT NULL`
- `credits_spent INTEGER NOT NULL`
- `tweets JSONB NOT NULL`
- `created_at TIMESTAMPTZ NOT NULL`

Index recommandes :
- index `(workspace_id, created_at DESC)`
- index `(project_id, created_at DESC)`

## 2. Tables de reference systeme a ajouter

### `common_provider`

- `code VARCHAR(64) PK`
- `provider_type VARCHAR(32) NOT NULL`
- `name VARCHAR(128) NOT NULL`
- `is_active BOOLEAN NOT NULL`
- `metadata JSONB NOT NULL`

### `common_llmmodel`

- `id UUID PK`
- `provider_id VARCHAR(64) FK -> common_provider.code`
- `model_key VARCHAR(128) NOT NULL`
- `label VARCHAR(128) NOT NULL`
- `supports_streaming BOOLEAN NOT NULL`
- `supports_json_mode BOOLEAN NOT NULL`
- `input_cost_per_million NUMERIC(10,4) NOT NULL`
- `output_cost_per_million NUMERIC(10,4) NOT NULL`
- `is_active BOOLEAN NOT NULL`

Contraintes :
- unique `(provider_id, model_key)`

### `common_featureflag`

- `code VARCHAR(128) PK`
- `name VARCHAR(255) NOT NULL`
- `description TEXT NOT NULL DEFAULT ''`
- `is_active BOOLEAN NOT NULL`
- `rollout_scope VARCHAR(32) NOT NULL`
- `config_json JSONB NOT NULL`
- `created_at TIMESTAMPTZ NOT NULL`
- `updated_at TIMESTAMPTZ NOT NULL`

### `content_contenttemplate`

- `id UUID PK`
- `workspace_id UUID NULL FK -> workspaces_workspace.id`
- `created_by_id UUID NULL FK -> accounts_user.id`
- `template_type VARCHAR(32) NOT NULL`
- `scope VARCHAR(32) NOT NULL`
- `name VARCHAR(255) NOT NULL`
- `slug VARCHAR(255) NOT NULL`
- `description TEXT NOT NULL DEFAULT ''`
- `structure_json JSONB NOT NULL`
- `rules_json JSONB NOT NULL`
- `is_system BOOLEAN NOT NULL`
- `is_active BOOLEAN NOT NULL`
- `created_at TIMESTAMPTZ NOT NULL`
- `updated_at TIMESTAMPTZ NOT NULL`

Contraintes :
- unique `(scope, workspace_id, slug)`

## 3. Tables cibles suivantes

Ces tables sont validees conceptuellement et doivent etre ajoutees ensuite dans cet ordre.

### Bloc collaboration

- `workspaces_workspaceinvitation`
- `workspaces_workspacepreference`

### Bloc contenu source

- `content_contentsource`
- `content_sourceasset`
- `content_projecttag`
- `content_projecttaglink`

### Bloc generation avancee

- `content_generationrun`
- `content_generationoutput`
- `content_draft`
- `content_draftversion`

### Bloc export

- `exports_exportjob`
- `exports_exportfile`

### Bloc billing complet

- `billing_billingcustomer`
- `billing_subscription`
- `credits_creditledger`
- `billing_creditpackpurchase`
- `billing_webhookevent`
- `billing_invoiceref`
- `billing_planfeature`

### Bloc integrations

- `integrations_integrationaccount`
- `integrations_oauthstate`
- `publishing_publication`
- `publishing_publicationitem`
- `publishing_publicationmetricsnapshot`

### Bloc analytics / audit

- `analytics_analyticsevent`
- `analytics_workspacemetricdaily`
- `audit_auditlog`
- `admin_featureflagtarget`

## 4. Seeds systeme minimaux

Pour qu'un PostgreSQL neuf soit exploitable, il doit contenir au minimum :

### Plans

- `starter`
- `pro`
- `team`

### Providers

- `gemini`
- `openai`
- `anthropic`
- `x`
- `lemonsqueezy`

### Modeles LLM

- un modele actif pour chaque provider LLM supporte

### Feature flags

- `billing_enabled`
- `x_integration_enabled`
- `pdf_export_enabled`
- `quiz_generation_enabled`
- `team_workspace_enabled`

### Templates systeme

- `thread-educatif-classique`
- `storytelling-lecon`
- `listicle-pedagogique`
- `mythe-vs-realite`
- `framework-explique`
- `etude-de-cas`

## 5. Regles de bootstrap

Le bootstrap doit etre :
- idempotent
- lance apres `migrate`
- sans duplication
- capable de mettre a jour les references systeme si leur definition change

Le moyen retenu dans ce depot est :
- commande Django `bootstrap_system_data`
- appelee par l'entrypoint backend apres migrations

## 6. Decision de mise en oeuvre

Le schema logique de reference est maintenant fige sur ces principes :
- `workspace` reste le tenant metier
- les catalogues systeme sont seedes au lancement
- PostgreSQL ne doit jamais etre livre vide de references
- les futures apps doivent s'aligner sur ce schema logique avant toute nouvelle migration lourde
