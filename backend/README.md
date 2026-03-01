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

## Base de données

- PostgreSQL est obligatoire via `DATABASE_URL`
- aucun fallback SQLite n'est conservé

## Infra

Les éléments d’orchestration transverses comme Docker Compose, scripts d’initialisation et setup PostgreSQL doivent vivre dans `../core/`.
