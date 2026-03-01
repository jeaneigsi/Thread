# Core

Ce dossier est réservé aux éléments d’infrastructure et d’orchestration du projet.

Il accueillera notamment :

- `compose/` pour Docker Compose
- `docker/` pour les Dockerfiles partagés
- `scripts/` pour les scripts d’initialisation et d’exploitation
- `db/` pour les éléments liés à l’initialisation PostgreSQL
- autres artefacts techniques transverses qui ne relèvent ni de `frontend/` ni de `backend/`

Le code applicatif reste séparé :

- `frontend/` pour l’application React
- `backend/` pour l’API Django

## Démarrage de l'infra locale

L'infra Docker locale se lance depuis la racine du projet avec :

```bash
docker compose --env-file core/compose/.env -f core/compose/docker-compose.dev.yml up -d
```

Vérifier l'état des services :

```bash
docker compose --env-file /.env -f core/compose/docker-compose.dev.yml ps
```

Arrêter l'infra :

```bash
docker compose --env-file core/compose/.env -f core/compose/docker-compose.dev.yml down
```

Services exposés avec la configuration actuelle de `core/compose/.env` :

- PostgreSQL : `localhost:5432`
- Redis : `localhost:6379`
- pgAdmin : `http://localhost:5050`

Identifiants pgAdmin actuels :

- email : `admin@example.com`
- mot de passe : `admin`
