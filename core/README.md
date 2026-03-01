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
