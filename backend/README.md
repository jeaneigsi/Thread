# Backend

API Django/DRF du lot 1.

## Démarrage local

1. Créer ou réutiliser un environnement virtuel Python.
2. Installer les dépendances de `requirements.txt`.
3. Copier `.env.example` vers `.env` et ajuster les valeurs si nécessaire.
4. Lancer les migrations :

```bash
python manage.py migrate
```

5. Démarrer le serveur :

```bash
python manage.py runserver
```

## Endpoints principaux

- `GET /api/health/`
- `POST /api/auth/signup/`
- `POST /api/auth/login/`
- `POST /api/auth/logout/`
- `POST /api/auth/refresh/`
- `GET /api/auth/me/`
- `POST /api/auth/forgot-password/`
- `POST /api/auth/reset-password/`
- `GET /api/app/bootstrap/`
- `GET /api/onboarding/`
- `PUT /api/onboarding/`
- `POST /api/onboarding/complete/`
- `GET /api/integrations/x/status/`
- `POST /api/integrations/x/connect/`
- `GET /api/integrations/x/callback/`
- `POST /api/integrations/x/resync/`
- `POST /api/integrations/x/disconnect/`

## Base de données

- PostgreSQL est obligatoire via `DATABASE_URL`
- aucun fallback SQLite n'est conservé

## Infra

Les éléments d’orchestration transverses comme Docker Compose, scripts d’initialisation et setup PostgreSQL doivent vivre dans `../core/`.

## Variables X OAuth

Pour publier réellement sur X, compléter au minimum :

- `X_CLIENT_ID`
- `X_CLIENT_SECRET`
- `X_REDIRECT_URI`

En local avec le backend sur `localhost:8000`, la callback attendue est :

```bash
X_REDIRECT_URI=http://localhost:8000/api/integrations/x/callback/
```

Pour un frontend Vite lancé localement sur `localhost:8080`, garder aussi :

```bash
DEV_FRONTEND_BRIDGE=true
```

Ce mode évite les retours OAuth fragiles quand le serveur Vite répond de manière transitoire pendant une redirection externe.
