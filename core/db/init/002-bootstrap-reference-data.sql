DO $$
BEGIN
    IF to_regclass('public.credits_plan') IS NOT NULL THEN
        INSERT INTO public.credits_plan (code, name, description, monthly_credits, is_active, sort_order)
        VALUES
            ('starter', 'Starter', 'Plan de demarrage pour les createurs solo.', 50, TRUE, 10),
            ('pro', 'Pro', 'Plan avance pour une production plus reguliere.', 250, TRUE, 20),
            ('team', 'Team', 'Plan collaboratif pour workspaces equipe.', 1000, TRUE, 30)
        ON CONFLICT (code) DO UPDATE SET
            name = EXCLUDED.name,
            description = EXCLUDED.description,
            monthly_credits = EXCLUDED.monthly_credits,
            is_active = EXCLUDED.is_active,
            sort_order = EXCLUDED.sort_order;
    END IF;
END $$;

DO $$
BEGIN
    IF to_regclass('public.common_provider') IS NOT NULL THEN
        INSERT INTO public.common_provider (code, provider_type, name, is_active, metadata)
        VALUES
            ('gemini', 'llm', 'Google Gemini', TRUE, '{}'::jsonb),
            ('openai', 'llm', 'OpenAI', TRUE, '{}'::jsonb),
            ('anthropic', 'llm', 'Anthropic', TRUE, '{}'::jsonb),
            ('x', 'social', 'X', TRUE, '{}'::jsonb),
            ('lemonsqueezy', 'billing', 'Lemon Squeezy', TRUE, '{}'::jsonb)
        ON CONFLICT (code) DO UPDATE SET
            provider_type = EXCLUDED.provider_type,
            name = EXCLUDED.name,
            is_active = EXCLUDED.is_active,
            metadata = EXCLUDED.metadata;
    END IF;
END $$;

DO $$
BEGIN
    IF to_regclass('public.common_llmmodel') IS NOT NULL AND to_regclass('public.common_provider') IS NOT NULL THEN
        INSERT INTO public.common_llmmodel (
            id,
            provider_id,
            model_key,
            label,
            supports_streaming,
            supports_json_mode,
            input_cost_per_million,
            output_cost_per_million,
            is_active
        )
        VALUES
            (gen_random_uuid(), 'gemini', 'gemini-2.0-flash', 'Gemini 2.0 Flash', TRUE, TRUE, 0, 0, TRUE),
            (gen_random_uuid(), 'openai', 'gpt-4.1-mini', 'GPT-4.1 Mini', TRUE, TRUE, 0, 0, TRUE),
            (gen_random_uuid(), 'anthropic', 'claude-3-5-sonnet', 'Claude 3.5 Sonnet', TRUE, TRUE, 0, 0, TRUE)
        ON CONFLICT (provider_id, model_key) DO UPDATE SET
            label = EXCLUDED.label,
            supports_streaming = EXCLUDED.supports_streaming,
            supports_json_mode = EXCLUDED.supports_json_mode,
            input_cost_per_million = EXCLUDED.input_cost_per_million,
            output_cost_per_million = EXCLUDED.output_cost_per_million,
            is_active = EXCLUDED.is_active;
    END IF;
END $$;

DO $$
BEGIN
    IF to_regclass('public.common_featureflag') IS NOT NULL THEN
        INSERT INTO public.common_featureflag (
            code,
            name,
            description,
            is_active,
            rollout_scope,
            config_json,
            created_at,
            updated_at
        )
        VALUES
            ('billing_enabled', 'Billing Enabled', 'Active le billing et la gestion de plans payants.', FALSE, 'global', '{}'::jsonb, NOW(), NOW()),
            ('x_integration_enabled', 'X Integration Enabled', 'Active la connexion et la publication vers X.', FALSE, 'global', '{}'::jsonb, NOW(), NOW()),
            ('pdf_export_enabled', 'PDF Export Enabled', 'Active les exports PDF.', FALSE, 'global', '{}'::jsonb, NOW(), NOW()),
            ('quiz_generation_enabled', 'Quiz Generation Enabled', 'Active la generation de quiz.', FALSE, 'global', '{}'::jsonb, NOW(), NOW()),
            ('team_workspace_enabled', 'Team Workspace Enabled', 'Active les workspaces collaboratifs et invitations.', FALSE, 'global', '{}'::jsonb, NOW(), NOW())
        ON CONFLICT (code) DO UPDATE SET
            name = EXCLUDED.name,
            description = EXCLUDED.description,
            is_active = EXCLUDED.is_active,
            rollout_scope = EXCLUDED.rollout_scope,
            config_json = EXCLUDED.config_json,
            updated_at = NOW();
    END IF;
END $$;

DO $$
DECLARE
    template_id uuid;
BEGIN
    IF to_regclass('public.content_contenttemplate') IS NOT NULL THEN
        FOR template_id IN
            SELECT id
            FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL
        LOOP
            NULL;
        END LOOP;

        UPDATE public.content_contenttemplate
        SET
            name = 'Thread educatif classique',
            description = 'Structure simple avec hook, progression et conclusion.',
            structure_json = '{"sections":["hook","points_cles","synthese","cta"]}'::jsonb,
            rules_json = '{"default_length":"medium"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'thread-educatif-classique';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Thread educatif classique', 'thread-educatif-classique',
            'Structure simple avec hook, progression et conclusion.',
            '{"sections":["hook","points_cles","synthese","cta"]}'::jsonb,
            '{"default_length":"medium"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'thread-educatif-classique'
        );

        UPDATE public.content_contenttemplate
        SET
            name = 'Storytelling + lecon',
            description = 'Commence par un cas ou une histoire puis tire la lecon.',
            structure_json = '{"sections":["hook","story","lesson","cta"]}'::jsonb,
            rules_json = '{"default_length":"medium"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'storytelling-lecon';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Storytelling + lecon', 'storytelling-lecon',
            'Commence par un cas ou une histoire puis tire la lecon.',
            '{"sections":["hook","story","lesson","cta"]}'::jsonb,
            '{"default_length":"medium"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'storytelling-lecon'
        );

        UPDATE public.content_contenttemplate
        SET
            name = 'Listicle pedagogique',
            description = 'Liste numerotee avec explications progressives.',
            structure_json = '{"sections":["hook","list_items","summary","cta"]}'::jsonb,
            rules_json = '{"default_length":"long"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'listicle-pedagogique';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Listicle pedagogique', 'listicle-pedagogique',
            'Liste numerotee avec explications progressives.',
            '{"sections":["hook","list_items","summary","cta"]}'::jsonb,
            '{"default_length":"long"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'listicle-pedagogique'
        );

        UPDATE public.content_contenttemplate
        SET
            name = 'Mythe vs realite',
            description = 'Debunking pedagogique autour d''une croyance commune.',
            structure_json = '{"sections":["hook","myth","reality","proof","cta"]}'::jsonb,
            rules_json = '{"default_length":"medium"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'mythe-vs-realite';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Mythe vs realite', 'mythe-vs-realite',
            'Debunking pedagogique autour d''une croyance commune.',
            '{"sections":["hook","myth","reality","proof","cta"]}'::jsonb,
            '{"default_length":"medium"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'mythe-vs-realite'
        );

        UPDATE public.content_contenttemplate
        SET
            name = 'Framework explique',
            description = 'Explique un framework en etapes simples.',
            structure_json = '{"sections":["hook","definition","steps","example","cta"]}'::jsonb,
            rules_json = '{"default_length":"medium"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'framework-explique';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Framework explique', 'framework-explique',
            'Explique un framework en etapes simples.',
            '{"sections":["hook","definition","steps","example","cta"]}'::jsonb,
            '{"default_length":"medium"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'framework-explique'
        );

        UPDATE public.content_contenttemplate
        SET
            name = 'Etude de cas',
            description = 'Structure pour transformer un cas concret en thread pedagogique.',
            structure_json = '{"sections":["hook","context","actions","results","lesson","cta"]}'::jsonb,
            rules_json = '{"default_length":"long"}'::jsonb,
            is_system = TRUE,
            is_active = TRUE,
            updated_at = NOW()
        WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'etude-de-cas';

        INSERT INTO public.content_contenttemplate (
            id, workspace_id, created_by_id, template_type, scope, name, slug,
            description, structure_json, rules_json, is_system, is_active, created_at, updated_at
        )
        SELECT
            gen_random_uuid(), NULL, NULL, 'thread', 'system', 'Etude de cas', 'etude-de-cas',
            'Structure pour transformer un cas concret en thread pedagogique.',
            '{"sections":["hook","context","actions","results","lesson","cta"]}'::jsonb,
            '{"default_length":"long"}'::jsonb,
            TRUE, TRUE, NOW(), NOW()
        WHERE NOT EXISTS (
            SELECT 1 FROM public.content_contenttemplate
            WHERE scope = 'system' AND workspace_id IS NULL AND slug = 'etude-de-cas'
        );
    END IF;
END $$;
