Version 1.0
Date : 1 mars 2026
1. Objet du document

Ce document décrit les choix techniques, l’architecture logicielle, l’architecture de repository, les bibliothèques à utiliser, les services Docker Compose à déployer, la stratégie d’intégration multi-provider LLM, la logique d’intégration X, ainsi que la stratégie de monétisation via Lemon Squeezy.

Il sert de document de référence pour l’équipe de développement afin de démarrer l’implémentation avec un cadre stable, cohérent et exploitable.

2. Taille prévue du document final

La version complète du document technique, si elle est mise au propre dans un format Word/Notion avec diagrammes, tableaux, conventions et annexes, doit viser environ 28 à 38 pages.

Une répartition réaliste serait la suivante :

Contexte, objectifs et périmètre : 3 à 4 pages

Stack technique, versions et dépendances : 4 à 5 pages

Architecture logicielle et repository : 5 à 6 pages

Base de données, tâches asynchrones et infra Compose : 5 à 6 pages

Intégrations externes LLM, X et billing : 6 à 8 pages

Sécurité, observabilité, déploiement et annexes : 5 à 7 pages

3. Décision d’architecture globale

L’architecture recommandée pour la première base sérieuse du produit est une architecture séparée frontend/backend, appuyée sur PostgreSQL et Celery.

Le choix recommandé est :

frontend React,
backend Django + Django REST Framework,
base PostgreSQL,
asynchrone via Celery,
broker/cache via Redis,
déploiement via Docker Compose sur le VPS,
orchestration et exposition via Coolify.

Cette architecture est cohérente avec ta stack de maîtrise, avec le besoin d’un back-office robuste, avec un modèle de données riche, et avec le besoin de worker asynchrone pour les générations IA, exports PDF, synchronisations billing et intégrations tierces.

4. Position technique sur la stack

Je recommande officiellement la stack suivante comme base projet.

4.1 Backend

Python 3.12
Django 5.2.x
Django REST Framework 3.16.x
Celery 5.6.x
Redis 7
PostgreSQL 16

Pourquoi cette combinaison ?

Django 5.2 est une LTS qui reçoit des mises à jour de sécurité pendant au moins trois ans, et Django REST Framework documente explicitement la compatibilité avec Django 5.2. Celery documente actuellement 5.6 comme branche stable.

4.2 Frontend

Node.js 22 LTS recommandé
React 19.2
Vite 7
TypeScript 5.x

React documente actuellement 19.2 comme version courante. La documentation Vite et sa page de migration confirment le cycle v7 comme base actuelle de documentation/migration.

5. Bibliothèques backend recommandées

Je te donne ici une base sérieuse, pas un package.json ou requirements.txt “fantaisie”.

5.1 Framework et API

Django==5.2.*
djangorestframework==3.16.*
django-filter
django-cors-headers

Django REST Framework reste le choix naturel pour exposer une API claire, sérialisée, testable et compatible avec ton besoin de rôles, crédits, workspaces, contenus, exports, billing et intégrations. DRF indique officiellement les versions Django supportées, ce qui sécurise ce choix.

5.2 Authentification et sécurité

django-allauth ou auth maison légère
djangorestframework-simplejwt
cryptography
python-dotenv

Mon avis : pour le web app principal, JWT côté API + refresh token en cookie sécurisé ou stockage contrôlé. Pour les providers externes, stocker les tokens utilisateur chiffrés côté serveur.

5.3 Base de données et ORM

psycopg[binary]
django-environ
django-extensions

5.4 Asynchrone et scheduling

celery==5.6.*
redis
django-celery-beat==2.8.*
flower en option

Celery 5.6 est la ligne stable actuelle, et django-celery-beat permet de stocker les tâches périodiques dans la base et de les gérer depuis l’admin Django. Ça colle très bien à ton besoin de jobs programmés, synchro billing, synchronisation de métriques et tâches différées.

5.5 Génération PDF et documents

playwright ou weasyprint

Je recommande plutôt Playwright pour des rendus HTML/CSS très propres si tu veux produire des PDF modernes, visuels, et cohérents avec tes templates.

5.6 Observabilité et erreurs

sentry-sdk
structlog ou logging JSON standard
prometheus-client en option

6. Bibliothèques frontend recommandées

La base frontend recommandée est la suivante.

react
react-dom
typescript
vite
react-router-dom
@tanstack/react-query
axios
react-hook-form
zod
zustand
tailwindcss
shadcn/ui ou une couche UI maison
recharts ou echarts pour analytics

La logique ici est simple : React Query pour le serveur state, React Hook Form + Zod pour les formulaires robustes, Zustand pour de petits états transverses, Tailwind pour vitesse d’implémentation, et une couche de composants cohérente.

7. Couche multi-provider LLM

Tu m’as demandé si LiteLLM est le bon choix ou s’il y a mieux.

La réponse honnête est la suivante :

si tu veux une couche simple, self-hostable, proche du code et très adaptée à un produit qui doit parler à beaucoup de providers, LiteLLM est aujourd’hui le meilleur premier choix ;

si tu veux une couche plus “control plane”, gouvernance, observabilité poussée, analytics et politique enterprise, Portkey est très sérieux, mais plus riche, plus lourd, et plus orienté plateforme/gouvernance. LiteLLM documente une grande variété de providers, normalise les erreurs au format OpenAI-like, et expose aussi des fonctions de cost tracking. Portkey documente une AI Gateway unifiée avec observabilité, contrôle de coûts, fallback, gouvernance et support de très nombreux modèles, avec possibilité de self-host du gateway open-source.

7.1 Recommandation officielle

Je recommande :

LiteLLM comme couche principale v1,
Portkey comme option d’évolution ultérieure si tu veux un niveau enterprise de gouvernance et d’observabilité.

7.2 Pourquoi LiteLLM est le bon choix ici

Il colle mieux à ton contexte pour quatre raisons.

Premièrement, il est conçu précisément comme une couche d’abstraction entre ton application et de multiples providers. LiteLLM documente un très grand nombre de providers et un comportement unifié.

Deuxièmement, il réduit le verrouillage fournisseur. Tu peux commencer avec Gemini, puis ajouter OpenAI, Anthropic, xAI, OpenRouter ou d’autres sans réécrire toute ta logique provider.

Troisièmement, il est cohérent avec une architecture auto-hébergée sur ton VPS.

Quatrièmement, il est plus naturel à intégrer dans un backend Django piloté par tes propres règles de crédits et quotas.

7.3 Mode d’intégration recommandé

Deux options existent.

Option A : LiteLLM comme simple dépendance Python dans le backend Django.
Option B : LiteLLM Proxy comme service séparé dans Docker Compose.

Je recommande l’option B pour un produit un peu sérieux, car elle découple mieux la logique d’application de la logique fournisseur.

8. Monétisation : Lemon Squeezy comme choix principal

Oui, on intègre Lemon Squeezy comme choix principal de monétisation.

Lemon Squeezy documente une API REST, des webhooks, des guides pour paiements et abonnements SaaS, ainsi que la gestion des subscriptions. Lemon Squeezy se présente comme Merchant of Record, en gérant paiements, taxes, fraude, support multi-devise et récupération d’échecs de paiement. En parallèle, Stripe mentionne Lemon Squeezy dans ses entités de services liées aux fonctions Merchant of Record, et Lemon Squeezy confirme publiquement avoir été acquis par Stripe en 2024 puis poursuit ses évolutions produit en 2025–2026.

8.1 Décision produit

Le produit doit utiliser :

Lemon Squeezy pour checkout, abonnements, gestion des plans, coupons, paiements récurrents et webhooks de billing.

8.2 Faut-il intégrer Stripe directement aussi ?

Ma recommandation nette : non, pas au départ.

Il ne faut pas faire un doublon Lemon Squeezy + Stripe direct dans l’app, sauf besoin précis. Si tu choisis Lemon Squeezy comme couche de monétisation, alors Lemon Squeezy devient la source de vérité billing côté app.

Autrement dit :

dans ton application, tu intègres Lemon Squeezy ;
tu ne crées pas une deuxième logique “Stripe native” en parallèle ;
tu gardes Stripe hors de ton code applicatif, même si Lemon Squeezy évolue dans l’écosystème Stripe.

Le bénéfice est énorme : moins de complexité, moins de dette, moins de cas de synchro incohérents.

8.3 Ce que l’application doit faire avec Lemon Squeezy

L’application doit :

créer ou relier un customer billing interne,
créer les liens de checkout ou sessions correspondantes,
recevoir les webhooks,
mettre à jour le plan utilisateur,
mettre à jour les crédits mensuels,
gérer les changements de statut d’abonnement,
gérer upgrade, downgrade, cancel, past_due, expired si besoin.

8.4 Source de vérité métier

La source de vérité paiement externe est Lemon Squeezy.

La source de vérité métier interne est PostgreSQL.

Donc la bonne pratique est :

Lemon Squeezy gère le commerce,
PostgreSQL garde les tables locales billing_customers, subscriptions, plans, credit_ledgers, webhook_events, invoices_ref, entitlements.

9. Intégration X : propre, “free”, et côté business

Tu m’as demandé un point important : si un utilisateur se connecte avec son compte X et partage certains droits, est-ce que l’intégration devient propre et “gratuite” comme GitHub ou Gmail ?

La bonne réponse technique et business est plus nuancée.

9.1 Côté authentification

Oui, côté authentification, X supporte OAuth 2.0 Authorization Code Flow avec PKCE pour les accès utilisateur. X documente explicitement ce flow, les scopes disponibles, et le fait que l’utilisateur voit un écran de consentement puis autorise ou refuse l’accès. C’est le même principe général que GitHub ou Google OAuth du point de vue UX : consentement utilisateur, redirection, échange de code contre access token.

9.2 Côté permissions

X documente les scopes comme tweet.read, tweet.write, users.read, users.email, offline.access, etc. Pour lire le profil authentifié, les données utilisateur ou publier un post, il faut demander les scopes adéquats. X documente aussi la correspondance entre endpoints, type d’authentification et scopes requis.

9.3 Côté coût business

Là est la différence importante : le fait qu’un utilisateur donne son consentement ne veut pas dire que l’intégration devient “gratuite” au sens business.

Le consentement utilisateur règle l’autorisation. Il ne supprime pas la politique produit et de billing de l’API X. X documente aujourd’hui une plateforme avec authentification, endpoints et modèle produit distincts, avec des capacités qui ne doivent pas être présumées gratuites ou illimitées simplement parce que l’utilisateur s’est connecté. L’auth utilisateur et la politique commerciale de l’API sont deux sujets différents.

Donc, concrètement :

le “sign in with X” est propre et standard ;
la lecture/écriture via X API reste soumise aux capacités et politiques de la plateforme ;
tu dois concevoir le produit pour fonctionner même si certaines opérations X sont limitées, coûteuses ou activées uniquement sur certains plans.

9.4 Stratégie recommandée

Je recommande trois niveaux d’intégration X.

Niveau 1 : simple connexion et récupération du profil utilisateur.
Scopes minimaux : users.read, éventuellement tweet.read.

Niveau 2 : audit de contenu et import du compte.
Scopes : users.read, tweet.read, éventuellement offline.access si tu veux éviter une reconnexion trop fréquente.

Niveau 3 : publication/scheduling sur X.
Scopes : tweet.read, tweet.write, users.read, souvent offline.access pour garder la connexion active. Le mapping officiel montre bien que poster un tweet requiert notamment tweet.read, tweet.write et users.read.

9.5 Conclusion d’architecture sur X

Le document technique doit donc bien dire :

l’intégration X doit être pensée comme un module optionnel,
le login X ne signifie pas gratuité de l’usage API,
les scopes doivent être demandés progressivement,
la publication automatique ne doit jamais être une dépendance vitale du produit.

10. Architecture du repository

Je recommande un monorepo simple avec séparation claire frontend/backend/infra/docs.

scribethread/
├── apps/
│   ├── backend/
│   │   ├── config/
│   │   ├── apps/
│   │   │   ├── accounts/
│   │   │   ├── workspaces/
│   │   │   ├── content_sources/
│   │   │   ├── generations/
│   │   │   ├── templates/
│   │   │   ├── exports/
│   │   │   ├── analytics/
│   │   │   ├── billing/
│   │   │   ├── credits/
│   │   │   ├── integrations_x/
│   │   │   ├── integrations_llm/
│   │   │   ├── notifications/
│   │   │   └── audit/
│   │   ├── static/
│   │   ├── media/
│   │   ├── requirements/
│   │   │   ├── base.txt
│   │   │   ├── dev.txt
│   │   │   └── prod.txt
│   │   ├── manage.py
│   │   └── pyproject.toml
│   └── frontend/
│       ├── src/
│       │   ├── app/
│       │   ├── pages/
│       │   ├── features/
│       │   ├── components/
│       │   ├── hooks/
│       │   ├── services/
│       │   ├── lib/
│       │   ├── store/
│       │   ├── types/
│       │   └── styles/
│       ├── public/
│       ├── package.json
│       ├── vite.config.ts
│       └── tsconfig.json
├── infra/
│   ├── docker/
│   │   ├── backend.Dockerfile
│   │   ├── frontend.Dockerfile
│   │   └── nginx.Dockerfile
│   ├── compose/
│   │   ├── docker-compose.yml
│   │   ├── docker-compose.dev.yml
│   │   └── .env.example
│   └── scripts/
├── docs/
│   ├── prd/
│   ├── technical-design/
│   ├── architecture/
│   ├── api/
│   ├── db/
│   └── runbooks/
├── .github/
│   └── workflows/
├── Makefile
├── README.md
└── .editorconfig
11. Découpage backend Django

Le backend doit être modulaire.

accounts gère users, sessions, auth providers et préférences.
workspaces gère espaces, membres et rôles.
content_sources gère les entrées, sources, imports et parsing.
generations gère prompts, sorties, versions et régénérations.
templates gère les templates éditoriaux et pédagogiques.
exports gère PDF, textes, bundles et fichiers.
billing gère Lemon Squeezy, abonnements et webhooks.
credits gère les quotas, ledger, consommations et bonus.
integrations_x gère OAuth X, tokens, import et publication.
integrations_llm gère LiteLLM, providers, fallback et coûts.
analytics gère les événements produit.
audit garde la traçabilité.

12. Docker Compose : services à prévoir

Tu avais évoqué Postgres, pgAdmin et “une image Celery”. Je vais clarifier un point important : on n’utilise généralement pas une image publique séparée “celery” pour ton app. Le plus propre est d’avoir une seule image backend Python construite depuis ton code, puis de la réutiliser pour trois services différents :

api,
celery_worker,
celery_beat.

Autrement dit, Celery n’a pas sa propre image externe dédiée ; il réutilise l’image de ton backend avec une commande différente.

12.1 Services minimum recommandés

Les services Compose minimum sont :

postgres
redis
backend
celery_worker
celery_beat
frontend
pgadmin

12.2 Services optionnels mais très utiles

flower pour monitorer Celery
litellm_proxy si tu choisis le mode gateway séparé
nginx si tu veux une couche reverse proxy locale hors Coolify
mailpit en dev pour tester les emails

12.3 Images recommandées

Je recommande cette base :

postgres:16
redis:7-alpine
dpage/pgadmin4:latest
backend : image custom construite depuis backend.Dockerfile
frontend : image custom construite depuis frontend.Dockerfile
mher/flower:latest ou exécution Flower depuis l’image backend
LiteLLM proxy : soit package dans backend, soit service dédié LiteLLM selon ton mode d’intégration

12.4 Pourquoi Redis doit être là

Redis ne sert pas juste de cache. Ici il sert aussi de broker Celery, éventuellement de backend de résultats, et peut servir pour certains verrous, rate limits ou petits états volatils.

12.5 Pourquoi pgAdmin reste utile

Oui, pgAdmin est pertinent en environnement de dev ou d’admin technique, surtout pour inspecter la base, vérifier les tables billing, ledger de crédits, webhooks, jobs et sorties générées. Je le garderais.

13. Exemple de structure Compose logique

Le Compose doit modéliser les services suivants :

postgres : base principale
redis : broker/cache
backend : Django + Gunicorn/Uvicorn
celery_worker : workers async
celery_beat : tâches planifiées
frontend : React build/serve
pgadmin : admin base
flower : monitoring Celery
litellm_proxy : gateway LLM optionnelle

14. Variables d’environnement critiques

Le document technique doit lister au minimum :

DJANGO_SECRET_KEY
DJANGO_DEBUG
DATABASE_URL
REDIS_URL
CELERY_BROKER_URL
CELERY_RESULT_BACKEND
LITELLM_MASTER_KEY si proxy séparé
GOOGLE_API_KEY / autres clés providers
LEMON_SQUEEZY_API_KEY
LEMON_SQUEEZY_WEBHOOK_SECRET
X_CLIENT_ID
X_CLIENT_SECRET si flow confidentiel utilisé côté backend
X_REDIRECT_URI
APP_BASE_URL
FRONTEND_BASE_URL

15. Stratégie de billing interne

Le produit doit conserver une couche billing locale, même si Lemon Squeezy gère le paiement.

Je recommande ces tables internes :

billing_customers
billing_subscriptions
billing_orders
billing_webhook_events
billing_invoices_ref
plans
plan_features
credit_wallets
credit_ledger

Lemon Squeezy reste la source de vérité commerciale externe, mais l’application doit rester capable d’auditer, reconstruire et piloter ses droits localement via PostgreSQL. Lemon Squeezy documente justement l’API, les webhooks et la gestion des subscriptions comme premier mode d’intégration pour les apps SaaS.

16. Stratégie de webhooks

Le produit doit prévoir des consommateurs de webhooks pour deux grands blocs :

billing via Lemon Squeezy,
événements internes ou tâches différées.

Les webhooks Lemon Squeezy doivent être :

vérifiés par signature,
persistés bruts,
traités de façon idempotente,
rejouables en cas d’erreur.

Même logique pour les futurs webhooks X ou autres providers si tu en ajoutes.

17. Sécurité technique

Le document doit imposer les règles suivantes.

Les tokens X utilisateur sont stockés chiffrés côté backend.
Les secrets billing et LLM ne doivent jamais vivre dans le frontend.
Les appels Lemon Squeezy sensibles se font uniquement côté backend.
Les scopes X doivent être minimaux au départ et élevés seulement si l’utilisateur active des fonctions plus poussées. X documente précisément le principe scope-based et PKCE user authorization.

18. Recommandation finale ferme

Je te donne ici la décision d’architecture la plus cohérente pour ce projet.

Base recommandée :

Django 5.2 LTS + DRF 3.16.x
React 19.2 + Vite 7 + TypeScript
PostgreSQL 16
Redis 7
Celery 5.6
LiteLLM comme abstraction multi-provider principale
Lemon Squeezy comme couche unique de monétisation
X OAuth 2.0 PKCE avec scopes progressifs
Docker Compose sur VPS
déploiement via Coolify

