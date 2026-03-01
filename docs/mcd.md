# MCD Complet

Date : 1 mars 2026

Ce document fige le modele conceptuel de donnees cible de `ScribeThread AI`.

Il sert de reference unique pour :
- le backend Django
- la base PostgreSQL
- les migrations
- les seeds de demarrage
- les futures integrations billing, X, LLM, analytics et admin

Le principe retenu est simple :
- `workspace` est l'unite de possession metier
- `user` porte l'identite
- tout contenu, credit, abonnement, publication et analytics est rattache a un `workspace`
- les integrations externes sont separees du coeur metier
- les tables de reference systeme doivent etre prechargees au lancement

## 1. Regles de modelisation

### Identifiants

- Toutes les entites metier portent un `id` de type `UUID`.
- Les tables de reference systeme peuvent utiliser un `code` stable en cle primaire logique.

### Multi-tenant

- Le tenant fonctionnel est `workspace`.
- Toute donnee manipulable par l'utilisateur doit etre isolee par `workspace`, sauf :
  - identite utilisateur globale
  - sessions/authentification
  - journaux plateforme
  - catalogues systeme

### Auditabilite

- Toute action sensible doit laisser une trace soit dans `audit_log`, soit dans une table d'evenement specialisee.

### Versioning

- Les objets generes ou modifies par IA sont versionnes.
- Les templates et les brouillons ont leur propre historique.

### Billing

- La verite externe est Lemon Squeezy.
- La verite metier interne est PostgreSQL.

## 2. Vue d'ensemble par domaines

Le MCD complet est decoupe en 10 domaines :

1. identite et securite
2. workspace et acces
3. onboarding et preferences editoriales
4. contenu source et projets
5. generations, brouillons et sorties
6. templates et voix editoriale
7. exports et assets
8. billing et credits
9. integrations externes
10. analytics, audit et administration

## 3. Entites coeur et cardinalites

### 3.1 Identite et securite

#### `user`

Represente l'identite globale d'une personne sur la plateforme.

Attributs conceptuels :
- `id`
- `email`
- `full_name`
- `password_hash`
- `avatar_url`
- `language`
- `timezone`
- `status`
- `is_staff`
- `is_superuser`
- `onboarding_completed`
- `last_login_at`
- `created_at`
- `updated_at`

Relations :
- un `user` appartient a `0..n` `workspace` via `workspace_membership`
- un `user` possede `0..n` `auth_identity`
- un `user` possede `0..n` `user_session`
- un `user` possede `0..n` `security_event`
- un `user` possede `0..1` `onboarding_profile`
- un `user` peut creer `0..n` projets, generations, templates, publications

#### `auth_identity`

Represente un moyen d'authentification rattache a un utilisateur.

Attributs :
- `id`
- `user_id`
- `provider`
- `provider_user_id`
- `email_from_provider`
- `access_token_encrypted`
- `refresh_token_encrypted`
- `token_expires_at`
- `scopes`
- `metadata`
- `created_at`
- `updated_at`

Cas couverts :
- `password`
- `google`
- `x`
- `magic_link`

Cardinalite :
- un `user` a `0..n` `auth_identity`
- une `auth_identity` appartient a `1` `user`

#### `user_session`

Represente une session active ou revequable.

Attributs :
- `id`
- `user_id`
- `refresh_token_jti`
- `device_label`
- `ip_address`
- `user_agent`
- `last_seen_at`
- `revoked_at`
- `expires_at`
- `created_at`

Cardinalite :
- un `user` a `0..n` `user_session`

#### `password_reset_token`

Represente une demande de reinitialisation de mot de passe.

Attributs :
- `id`
- `user_id`
- `token_hash`
- `expires_at`
- `used_at`
- `created_at`

#### `security_event`

Journal securite orientee compte.

Attributs :
- `id`
- `user_id`
- `event_type`
- `ip_address`
- `user_agent`
- `payload`
- `created_at`

Exemples :
- login success
- login failure
- password reset requested
- password changed
- suspicious token refresh

### 3.2 Workspace et acces

#### `workspace`

Unite de possession metier.

Attributs :
- `id`
- `name`
- `slug`
- `workspace_type`
- `status`
- `owner_user_id`
- `active_plan_code`
- `created_at`
- `updated_at`

Cardinalites :
- un `workspace` a `1..n` `workspace_membership`
- un `workspace` a `0..n` `project`
- un `workspace` a `0..n` `template`
- un `workspace` a `0..n` `voice_profile`
- un `workspace` a `0..n` `publication`
- un `workspace` a `0..n` `integration_account`
- un `workspace` a `1` `credit_wallet`
- un `workspace` a `0..n` `subscription`

#### `workspace_membership`

Jointure entre `user` et `workspace`.

Attributs :
- `id`
- `workspace_id`
- `user_id`
- `role`
- `status`
- `invited_by_user_id`
- `joined_at`
- `created_at`

Roles :
- `owner`
- `admin`
- `editor`
- `viewer`
- `billing_manager`

Contraintes :
- unicite `(workspace_id, user_id)`
- au moins un `owner` actif par `workspace`

#### `workspace_invitation`

Invitation d'un utilisateur a rejoindre un workspace.

Attributs :
- `id`
- `workspace_id`
- `email`
- `role`
- `token_hash`
- `invited_by_user_id`
- `expires_at`
- `accepted_at`
- `revoked_at`
- `created_at`

#### `workspace_preference`

Preferences globales du workspace.

Attributs :
- `id`
- `workspace_id`
- `default_language`
- `default_tone`
- `default_target_audience`
- `default_cta`
- `brand_guidelines`
- `metadata`
- `updated_at`

### 3.3 Onboarding et preferences editoriales

#### `onboarding_profile`

Etat d'onboarding d'un utilisateur.

Attributs :
- `id`
- `user_id`
- `creator_type`
- `primary_language`
- `expertise_domain`
- `primary_audience`
- `objectives`
- `tones`
- `preferred_formats`
- `favorite_ctas`
- `constraints`
- `completed_at`
- `updated_at`

Cardinalite :
- un `user` a `0..1` `onboarding_profile`

#### `voice_profile`

Profil de voix reutilisable pour generation.

Attributs :
- `id`
- `workspace_id`
- `created_by_user_id`
- `name`
- `description`
- `tone`
- `complexity_level`
- `cta_style`
- `lexicon_preferences`
- `avoid_rules`
- `example_texts`
- `is_default`
- `is_system`
- `created_at`
- `updated_at`

Cardinalite :
- un `workspace` a `0..n` `voice_profile`

#### `style_rule`

Regle fine rattachee a un `voice_profile`.

Attributs :
- `id`
- `voice_profile_id`
- `rule_type`
- `content`
- `priority`

Exemples :
- expressions interdites
- structure preferee
- longueur moyenne
- pattern de conclusion

### 3.4 Contenu source et projets

#### `project`

Agregat central de travail editorial.

Attributs :
- `id`
- `workspace_id`
- `created_by_user_id`
- `name`
- `title`
- `description`
- `status`
- `target_format`
- `campaign_label`
- `audience`
- `tone`
- `primary_topic`
- `is_starred`
- `metadata`
- `created_at`
- `updated_at`
- `archived_at`

Statuts cibles :
- `draft`
- `ready`
- `published`
- `scheduled`
- `archived`

Cardinalites :
- un `workspace` a `0..n` `project`
- un `project` a `0..n` `content_source`
- un `project` a `0..n` `draft`
- un `project` a `0..n` `generation_run`
- un `project` a `0..n` `export_job`
- un `project` a `0..n` `publication`

#### `project_tag`

Tag libre utilisable dans un workspace.

Attributs :
- `id`
- `workspace_id`
- `label`
- `color`
- `created_at`

#### `project_tag_link`

Jointure `project <-> project_tag`.

Attributs :
- `id`
- `project_id`
- `tag_id`

#### `content_source`

Source d'entree utilisee pour alimenter un projet.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `created_by_user_id`
- `source_type`
- `title`
- `source_url`
- `raw_content`
- `normalized_content`
- `extracted_summary`
- `language`
- `status`
- `metadata`
- `created_at`
- `updated_at`

Types cibles :
- `prompt`
- `note`
- `url`
- `pdf`
- `markdown`
- `transcript`
- `thread_x`
- `document`

Cardinalites :
- un `project` a `0..n` `content_source`
- un `content_source` a `0..n` `source_asset`

#### `source_asset`

Fichier physique rattache a une source.

Attributs :
- `id`
- `content_source_id`
- `storage_provider`
- `storage_key`
- `mime_type`
- `file_size`
- `checksum`
- `created_at`

### 3.5 Generations, brouillons et sorties

#### `generation_run`

Execution d'une generation IA ou pipeline de transformation.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `triggered_by_user_id`
- `source_id`
- `generation_type`
- `provider_id`
- `model_id`
- `template_id`
- `voice_profile_id`
- `status`
- `input_payload`
- `resolved_prompt`
- `output_payload`
- `error_message`
- `started_at`
- `finished_at`
- `created_at`

Types :
- `thread`
- `repurpose_pdf`
- `repurpose_quiz`
- `summary`
- `glossary`
- `cta_variant`
- `hook_regeneration`

Cardinalites :
- un `generation_run` peut produire `0..n` `generation_output`
- un `generation_run` peut consommer `0..n` lignes de `credit_ledger`

#### `generation_output`

Sortie metier persistante d'une generation.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `generation_run_id`
- `output_type`
- `title`
- `body_json`
- `body_text`
- `status`
- `version_number`
- `is_primary`
- `created_at`

Exemples :
- thread complet
- fiche PDF
- quiz
- email court
- FAQ

#### `draft`

Brouillon editable d'un projet.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `created_by_user_id`
- `current_version_number`
- `title`
- `status`
- `created_at`
- `updated_at`

#### `draft_version`

Version d'un brouillon.

Attributs :
- `id`
- `draft_id`
- `version_number`
- `source_generation_output_id`
- `content_json`
- `content_text`
- `change_summary`
- `created_by_user_id`
- `created_at`

Cardinalites :
- un `draft` a `1..n` `draft_version`

#### `content_asset`

Actif final stocke en fichier.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `generation_output_id`
- `asset_type`
- `storage_provider`
- `storage_key`
- `mime_type`
- `file_size`
- `checksum`
- `created_at`

### 3.6 Templates et voix editoriale

#### `template`

Template editorial ou pedagogique.

Attributs :
- `id`
- `workspace_id` nullable
- `created_by_user_id` nullable
- `template_type`
- `scope`
- `name`
- `slug`
- `description`
- `structure_json`
- `rules_json`
- `is_system`
- `is_active`
- `created_at`
- `updated_at`

Scopes :
- `system`
- `workspace`
- `personal`

Cardinalites :
- un `template` a `1..n` `template_version`

#### `template_version`

Version immutable d'un template.

Attributs :
- `id`
- `template_id`
- `version_number`
- `content_json`
- `changelog`
- `created_by_user_id`
- `created_at`

#### `template_usage`

Trace d'utilisation d'un template.

Attributs :
- `id`
- `template_id`
- `generation_run_id`
- `workspace_id`
- `created_at`

### 3.7 Exports et assets

#### `export_job`

Job d'export physique.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `generation_output_id`
- `requested_by_user_id`
- `export_type`
- `status`
- `render_engine`
- `input_payload`
- `error_message`
- `started_at`
- `finished_at`
- `created_at`

Types :
- `pdf`
- `markdown`
- `txt`
- `zip_bundle`

#### `export_file`

Fichier produit par `export_job`.

Attributs :
- `id`
- `export_job_id`
- `storage_provider`
- `storage_key`
- `mime_type`
- `file_size`
- `checksum`
- `download_count`
- `created_at`

### 3.8 Billing et credits

#### `plan`

Catalogue interne des plans.

Attributs :
- `code`
- `name`
- `description`
- `monthly_credits`
- `is_active`
- `sort_order`
- `created_at`
- `updated_at`

Cardinalites :
- un `plan` a `0..n` `plan_feature`
- un `plan` a `0..n` `subscription`
- un `plan` a `0..n` `credit_wallet`

#### `plan_feature`

Feature associee a un plan.

Attributs :
- `id`
- `plan_code`
- `feature_code`
- `feature_value`
- `is_enabled`

#### `billing_customer`

Correspondance workspace <-> client Lemon Squeezy.

Attributs :
- `id`
- `workspace_id`
- `provider`
- `provider_customer_id`
- `email`
- `country_code`
- `billing_name`
- `metadata`
- `created_at`
- `updated_at`

#### `subscription`

Abonnement payant d'un workspace.

Attributs :
- `id`
- `workspace_id`
- `billing_customer_id`
- `plan_code`
- `provider`
- `provider_subscription_id`
- `status`
- `billing_interval`
- `current_period_start`
- `current_period_end`
- `cancel_at_period_end`
- `canceled_at`
- `trial_ends_at`
- `created_at`
- `updated_at`

#### `credit_wallet`

Solde courant du workspace.

Attributs :
- `id`
- `workspace_id`
- `plan_code`
- `balance`
- `cycle_credits`
- `bonus_credits`
- `reserved_credits`
- `cycle_renews_at`
- `updated_at`

Cardinalites :
- un `workspace` a `1` `credit_wallet`
- un `credit_wallet` a `0..n` `credit_ledger`

#### `credit_ledger`

Journal immuable des mouvements de credits.

Attributs :
- `id`
- `workspace_id`
- `wallet_id`
- `entry_type`
- `amount`
- `balance_after`
- `reference_type`
- `reference_id`
- `reason`
- `metadata`
- `created_at`

Types :
- `grant_monthly`
- `grant_bonus`
- `consume_generation`
- `consume_export`
- `refund`
- `manual_adjustment`
- `pack_purchase`

#### `credit_pack_purchase`

Historique des achats one-shot de credits.

Attributs :
- `id`
- `workspace_id`
- `provider_order_id`
- `pack_code`
- `credits_granted`
- `amount_currency`
- `amount_cents`
- `status`
- `created_at`

#### `billing_webhook_event`

Reception idempotente des webhooks billing.

Attributs :
- `id`
- `provider`
- `provider_event_id`
- `event_type`
- `payload`
- `received_at`
- `processed_at`
- `status`
- `error_message`

#### `invoice_ref`

Reference facture synchronisee localement.

Attributs :
- `id`
- `workspace_id`
- `subscription_id`
- `provider_invoice_id`
- `invoice_number`
- `currency`
- `total_cents`
- `hosted_invoice_url`
- `issued_at`

### 3.9 Integrations externes

#### `provider`

Catalogue des providers externes.

Attributs :
- `code`
- `provider_type`
- `name`
- `is_active`
- `metadata`

Types :
- `llm`
- `social`
- `storage`
- `billing`

#### `llm_model`

Catalogue des modeles LLM utilisables.

Attributs :
- `id`
- `provider_code`
- `model_key`
- `label`
- `supports_streaming`
- `supports_json_mode`
- `input_cost_per_million`
- `output_cost_per_million`
- `is_active`

#### `integration_account`

Compte externe connecte a un workspace.

Attributs :
- `id`
- `workspace_id`
- `provider_code`
- `connected_by_user_id`
- `external_account_id`
- `display_name`
- `username`
- `access_token_encrypted`
- `refresh_token_encrypted`
- `token_expires_at`
- `scopes`
- `status`
- `metadata`
- `created_at`
- `updated_at`

Exemples :
- compte X
- compte Notion
- Google Drive

#### `oauth_state`

Etat temporaire de flux OAuth.

Attributs :
- `id`
- `workspace_id` nullable
- `user_id`
- `provider_code`
- `state`
- `code_verifier_encrypted`
- `redirect_uri`
- `expires_at`
- `consumed_at`
- `created_at`

#### `publication`

Publication ou tentative de publication externe.

Attributs :
- `id`
- `workspace_id`
- `project_id`
- `generation_output_id`
- `integration_account_id`
- `created_by_user_id`
- `channel`
- `status`
- `scheduled_for`
- `published_at`
- `external_publication_id`
- `payload`
- `error_message`
- `created_at`
- `updated_at`

Channels :
- `x`
- `email`
- `download`

#### `publication_item`

Element atomique d'une publication.

Attributs :
- `id`
- `publication_id`
- `position`
- `body_text`
- `external_item_id`
- `status`
- `published_at`

Exemple :
- tweets d'un thread

#### `publication_metric_snapshot`

Snapshot de performance d'une publication externe.

Attributs :
- `id`
- `publication_id`
- `snapshot_at`
- `impressions`
- `engagements`
- `likes`
- `replies`
- `reposts`
- `bookmarks`
- `profile_visits`
- `link_clicks`
- `followers_gained`
- `payload`

### 3.10 Analytics, audit et administration

#### `analytics_event`

Evenement produit unitaire.

Attributs :
- `id`
- `workspace_id` nullable
- `user_id` nullable
- `event_name`
- `session_id`
- `source`
- `properties`
- `occurred_at`

Exemples :
- project_created
- source_imported
- generation_started
- generation_finished
- export_downloaded
- billing_checkout_opened

#### `workspace_metric_daily`

Agregat journalier.

Attributs :
- `id`
- `workspace_id`
- `metric_date`
- `projects_created`
- `generations_count`
- `exports_count`
- `publications_count`
- `credits_consumed`
- `active_users_count`

#### `audit_log`

Journal metier et admin.

Attributs :
- `id`
- `workspace_id` nullable
- `actor_user_id` nullable
- `target_type`
- `target_id`
- `action`
- `payload`
- `created_at`

Exemples :
- membership_role_changed
- wallet_adjusted
- template_disabled
- subscription_synced

#### `feature_flag`

Pilotage produit.

Attributs :
- `id`
- `code`
- `name`
- `description`
- `is_active`
- `rollout_scope`
- `config_json`
- `created_at`
- `updated_at`

#### `feature_flag_target`

Assignment fin d'une feature flag.

Attributs :
- `id`
- `feature_flag_id`
- `target_type`
- `target_value`

Targets :
- environment
- plan
- workspace
- user

## 4. Relations cardinales resumees

### Relations structurantes

- `user` 1 <-> 0..1 `onboarding_profile`
- `user` 1 <-> 0..n `workspace_membership`
- `workspace` 1 <-> 1..n `workspace_membership`
- `workspace` 1 <-> 1 `credit_wallet`
- `workspace` 1 <-> 0..n `project`
- `project` 1 <-> 0..n `content_source`
- `project` 1 <-> 0..n `draft`
- `project` 1 <-> 0..n `generation_run`
- `generation_run` 1 <-> 0..n `generation_output`
- `draft` 1 <-> 1..n `draft_version`
- `workspace` 1 <-> 0..n `template`
- `workspace` 1 <-> 0..n `voice_profile`
- `workspace` 1 <-> 0..n `integration_account`
- `workspace` 1 <-> 0..n `subscription`
- `credit_wallet` 1 <-> 0..n `credit_ledger`
- `publication` 1 <-> 1..n `publication_item`
- `publication` 1 <-> 0..n `publication_metric_snapshot`

## 5. Diagramme MCD simplifie

```mermaid
erDiagram
    USER ||--o{ WORKSPACE_MEMBERSHIP : belongs_to
    WORKSPACE ||--o{ WORKSPACE_MEMBERSHIP : has
    USER ||--o| ONBOARDING_PROFILE : completes
    WORKSPACE ||--|| CREDIT_WALLET : owns
    PLAN ||--o{ CREDIT_WALLET : powers
    WORKSPACE ||--o{ PROJECT : contains
    PROJECT ||--o{ CONTENT_SOURCE : ingests
    PROJECT ||--o{ DRAFT : owns
    DRAFT ||--o{ DRAFT_VERSION : versions
    PROJECT ||--o{ GENERATION_RUN : triggers
    GENERATION_RUN ||--o{ GENERATION_OUTPUT : produces
    WORKSPACE ||--o{ TEMPLATE : shares
    TEMPLATE ||--o{ TEMPLATE_VERSION : versions
    WORKSPACE ||--o{ VOICE_PROFILE : customizes
    VOICE_PROFILE ||--o{ STYLE_RULE : defines
    WORKSPACE ||--o{ SUBSCRIPTION : subscribes
    WORKSPACE ||--o{ BILLING_CUSTOMER : bills
    CREDIT_WALLET ||--o{ CREDIT_LEDGER : logs
    WORKSPACE ||--o{ INTEGRATION_ACCOUNT : connects
    PROJECT ||--o{ PUBLICATION : publishes
    PUBLICATION ||--o{ PUBLICATION_ITEM : splits
    PUBLICATION ||--o{ PUBLICATION_METRIC_SNAPSHOT : measures
    WORKSPACE ||--o{ ANALYTICS_EVENT : emits
    WORKSPACE ||--o{ AUDIT_LOG : audits
```

## 6. Ce qui existe deja dans le code

### Entites deja implementees

- `user`
- `workspace`
- `workspace_membership`
- `onboarding_profile`
- `plan`
- `credit_wallet`
- `project`
- `thread_generation`

### Entites encore a implementer

- `auth_identity`
- `user_session`
- `password_reset_token` persistant
- `workspace_invitation`
- `workspace_preference`
- `voice_profile`
- `style_rule`
- `content_source`
- `source_asset`
- `project_tag`
- `project_tag_link`
- `generation_run`
- `generation_output`
- `draft`
- `draft_version`
- `content_asset`
- `template`
- `template_version`
- `template_usage`
- `export_job`
- `export_file`
- `plan_feature`
- `billing_customer`
- `subscription`
- `credit_ledger`
- `credit_pack_purchase`
- `billing_webhook_event`
- `invoice_ref`
- `provider`
- `llm_model`
- `integration_account`
- `oauth_state`
- `publication`
- `publication_item`
- `publication_metric_snapshot`
- `analytics_event`
- `workspace_metric_daily`
- `audit_log`
- `feature_flag`
- `feature_flag_target`

## 7. Tables de reference a precharger au lancement

Ces donnees doivent exister dans PostgreSQL des le bootstrap.

### `plan`

Minimum :
- `starter`
- `pro`
- `team`

Colonnes minimales :
- `code`
- `name`
- `description`
- `monthly_credits`
- `is_active`
- `sort_order`

### `provider`

Minimum :
- `gemini`
- `openai`
- `anthropic`
- `x`
- `lemonsqueezy`

### `llm_model`

Minimum :
- au moins 1 modele actif par provider LLM supporte

### `feature_flag`

Minimum :
- `billing_enabled`
- `x_integration_enabled`
- `pdf_export_enabled`
- `quiz_generation_enabled`
- `team_workspace_enabled`

### `template`

Minimum systeme :
- `thread_educatif_classique`
- `storytelling_lecon`
- `listicle_pedagogique`
- `mythe_vs_realite`
- `framework_explique`
- `etude_de_cas`

### Optionnel mais recommande

- un `workspace` demo
- un `user` admin plateforme
- un `voice_profile` systeme par langue principale

## 8. Regles d'integrite a verrouiller

### Identite

- `user.email` unique globalement
- `auth_identity(provider, provider_user_id)` unique

### Workspace

- `workspace.slug` unique
- `workspace_membership(workspace_id, user_id)` unique

### Billing

- un seul `credit_wallet` par `workspace`
- `billing_customer(provider, provider_customer_id)` unique
- `subscription(provider, provider_subscription_id)` unique
- `billing_webhook_event(provider, provider_event_id)` unique

### Templates

- `template(scope, workspace_id, slug)` unique

### Publications

- `publication_item(publication_id, position)` unique

### Analytics

- index sur `workspace_id`, `occurred_at`

## 9. Strategie de migration logique

L'ordre de construction recommande est :

1. identite
2. workspace
3. onboarding
4. billing/credits
5. projets et sources
6. generations et drafts
7. templates et voix
8. exports
9. integrations
10. analytics et audit

## 10. Decision finale

Ce MCD est la cible officielle du produit.

Cela signifie :
- toute nouvelle table doit se rattacher a un des domaines ci-dessus
- aucune table metier ne doit etre ajoutee hors `workspace` sans justification explicite
- les modules billing, X, LLM, analytics et admin ne seront pas improvises table par table
- le bootstrap PostgreSQL devra charger les references systeme minimales avant usage applicatif

## 11. Prochaine traduction technique

La traduction directe de ce MCD en implementation doit se faire en trois couches :

1. modeles Django
2. migrations PostgreSQL
3. seeds idempotents de references systeme

Ce document suffit pour figer le modele conceptuel. La suite naturelle est la generation du schema logique relationnel et du bootstrap SQL/management command qui le rend operationnel des le lancement.
