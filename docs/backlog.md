# Backlog complet - ScribeThread AI

## 1. Objectif du backlog

Ce backlog traduit les documents produits (`prd.md`, `Technical_Document.md`, `’intégrationX.md`) en lots de travail exécutables pour construire **ScribeThread AI**, une plateforme SaaS de transformation de savoir pour créateurs éducatifs sur X.

Le backlog couvre :

- le socle produit et technique ;
- les fonctionnalités utilisateur ;
- les intégrations externes ;
- la monétisation, l’observabilité et l’administration ;
- les chantiers de fiabilité, sécurité et exploitation.

## 2. Principes de priorisation

### P0

Indispensable pour lancer une alpha/bêta exploitable.

### P1

Très important pour délivrer la proposition de valeur principale et rendre le produit commercialisable.

### P2

Important mais peut être livré après le premier lancement si le socle est stable.

### P3

Amélioration, extension ou boucle de croissance non critique au démarrage.

## 3. Légende

- **Type** : Epic, Story, Tech, Ops
- **Priorité** : P0 à P3
- **Complexité** : S, M, L, XL
- **Dépendances** : éléments devant exister avant implémentation

## 4. Releases recommandées

### Release 1 - Fondations bêta fermée

- Authentification
- Workspaces simples
- Projets
- Ingestion texte/Markdown/PDF
- Génération de thread
- Historique de versions minimal
- Exports de base
- Crédits et quotas
- Admin interne
- Observabilité de base
- Déploiement Compose

### Release 2 - Différenciation pédagogique

- Profils de voix
- Templates
- Fiches pédagogiques
- Quiz
- Score qualité
- Bibliothèque de contenus
- Analytics produit de base

### Release 3 - Monétisation et distribution

- Lemon Squeezy
- Plans et entitlements
- Publication X
- Scheduling
- Bundles de campagne
- Analytics diffusion connectées

### Release 4 - Collaboration et scale

- Équipe et rôles avancés
- Workflow review/approval
- A/B tests
- Feature flags
- Boucles virales
- Marketplace/templates communautaires

---

## 5. Backlog détaillé par epic

## EPIC-01 - Fondations produit, architecture et environnement

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Objectif

Mettre en place la base monorepo, l’architecture backend/frontend, la base de données, les workers asynchrones et le socle d’exécution local/VPS.

### Stories

#### ST-001 - Initialiser le monorepo produit

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: aucune
- **Description**: Créer la structure `apps/backend`, `apps/frontend`, `infra`, `docs`, `.github`.
- **Critères d’acceptation**:
- Le dépôt suit la structure cible du document technique.
- Chaque application possède sa configuration initiale.
- Le README explique le démarrage local.

#### ST-002 - Démarrer le backend Django/DRF

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-001
- **Description**: Initialiser Django 5.2, DRF, configuration multi-environnements, apps métier vides.
- **Critères d’acceptation**:
- Le backend démarre localement.
- Une route de healthcheck répond.
- Les apps métier sont précréées.

#### ST-003 - Démarrer le frontend React/Vite/TypeScript

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-001
- **Description**: Initialiser React 19, Vite 7, TypeScript, routing et socle UI.
- **Critères d’acceptation**:
- Le frontend démarre localement.
- Le routing applicatif minimal est opérationnel.
- Une page d’accueil et une page de login existent.

#### ST-004 - Configurer PostgreSQL, Redis et Celery

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-002
- **Description**: Brancher PostgreSQL, Redis, Celery worker et Celery beat.
- **Critères d’acceptation**:
- Les workers traitent une tâche de test.
- La base est accessible par le backend.
- Redis sert de broker Celery.

#### ST-005 - Définir la stratégie de configuration et secrets

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-002, ST-003
- **Description**: Mettre en place `.env.example`, settings par environnement, validation des variables critiques.
- **Critères d’acceptation**:
- Les variables manquantes sont détectées au démarrage.
- Les secrets ne sont jamais exposés au frontend.
- Les environnements local, staging et prod sont documentés.

#### ST-006 - Fournir l’infrastructure Docker Compose locale

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-002, ST-003, ST-004
- **Description**: Définir `postgres`, `redis`, `backend`, `celery_worker`, `celery_beat`, `frontend`, `pgadmin`, optionnellement `flower` et `litellm_proxy`.
- **Critères d’acceptation**:
- Un `docker compose up` permet de lancer la stack.
- Les services minimum sont interconnectés.
- La documentation de démarrage est fournie.

#### ST-007 - Mettre en place CI minimale

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-002, ST-003
- **Description**: Ajouter lint, tests unitaires, build frontend, checks backend.
- **Critères d’acceptation**:
- Une pipeline s’exécute à chaque PR.
- Les erreurs de lint ou de tests bloquent la CI.
- Le build frontend est vérifié.

---

## EPIC-02 - Authentification, comptes et sécurité d’accès

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-008 - Créer le modèle utilisateur et profil

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-002
- **Description**: Gérer compte, profil, avatar, langue, fuseau horaire et préférences.
- **Critères d’acceptation**:
- Un utilisateur peut être créé et mis à jour.
- Les champs de profil sont exposés via API.
- Les préférences sont persistées.

#### ST-009 - Implémenter signup/login email + mot de passe

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-008
- **Description**: Permettre création de compte et connexion sécurisée.
- **Critères d’acceptation**:
- L’utilisateur peut créer un compte.
- Les mots de passe respectent des règles minimales.
- L’API renvoie un état d’authentification exploitable.

#### ST-010 - Implémenter magic link

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-009
- **Description**: Ajouter un parcours de connexion sans mot de passe.
- **Critères d’acceptation**:
- Un lien de connexion expirant peut être demandé.
- Le lien ne peut pas être rejoué indéfiniment.
- Les événements d’auth sont journalisés.

#### ST-011 - Implémenter Google OAuth

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-008
- **Description**: Permettre l’authentification Google.
- **Critères d’acceptation**:
- Le login Google crée ou relie un compte local.
- Les erreurs de consentement sont gérées.
- Le parcours est testé en local/staging.

#### ST-012 - Gérer sessions, révocation et appareils connectés

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-009
- **Description**: Exposer la liste des sessions et permettre leur révocation.
- **Critères d’acceptation**:
- L’utilisateur voit ses sessions actives.
- Il peut révoquer une session.
- Un audit de sécurité est conservé.

#### ST-013 - Ajouter récupération de compte et reset mot de passe

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-009
- **Description**: Fournir le flux de reset sécurisé.
- **Critères d’acceptation**:
- Le lien de reset est signé et expirant.
- Les tentatives échouées sont tracées.
- Le mot de passe est réellement mis à jour.

---

## EPIC-03 - Workspaces, rôles et structure multi-projets

**Type**: Epic  
**Priorité**: P0  
**Complexité**: L

### Stories

#### ST-014 - Créer le modèle workspace

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-008
- **Description**: Permettre un espace individuel ou équipe.
- **Critères d’acceptation**:
- Un utilisateur possède au moins un workspace.
- Le workspace a un owner identifié.
- Les métadonnées de base sont modifiables.

#### ST-015 - Gérer membres et rôles

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-014
- **Description**: Gérer owner, admin, editor, viewer, billing manager.
- **Critères d’acceptation**:
- Les permissions diffèrent selon le rôle.
- Les invitations et suppressions sont tracées.
- Les endpoints sensibles sont protégés.

#### ST-016 - Créer le modèle projet éditorial

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-014
- **Description**: Créer les projets avec sujet, campagne, statut et rattachement workspace.
- **Critères d’acceptation**:
- Un workspace peut contenir plusieurs projets.
- Les projets sont filtrables et archivables.
- Les droits suivent ceux du workspace.

#### ST-017 - Fournir la navigation workspace/projets

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-016, ST-003
- **Description**: Créer le sélecteur de workspace et la liste des projets.
- **Critères d’acceptation**:
- L’utilisateur change de workspace sans rupture UX.
- Les projets du bon workspace s’affichent.
- Les routes sont protégées.

---

## EPIC-04 - Onboarding et profil éditorial

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-018 - Construire l’onboarding guidé

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-009, ST-017
- **Description**: Collecter profil, sujets, audience, langue, tonalité et objectifs.
- **Critères d’acceptation**:
- Le parcours est progressif.
- Les réponses sont sauvegardées.
- L’utilisateur peut le reprendre plus tard.

#### ST-019 - Capturer les préférences éditoriales

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-018
- **Description**: Stocker ton, niveau de technicité, contraintes, CTA favoris, formats préférés.
- **Critères d’acceptation**:
- Les préférences alimentent les appels de génération.
- Elles sont modifiables depuis les settings.
- Elles sont isolées par workspace si nécessaire.

#### ST-020 - Importer des contenus historiques pour profil de style

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-018, ST-028
- **Description**: Permettre l’import d’exemples pour entraîner la mémoire éditoriale.
- **Critères d’acceptation**:
- L’utilisateur peut fournir des exemples.
- Les exemples sont rattachés à un profil de voix.
- Les contenus sont analysés et indexés.

---

## EPIC-05 - Espace de travail éditorial et cycle de vie du contenu

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-021 - Créer les vues Source, Draft, Output, History, Assets, Performance

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-016, ST-003
- **Description**: Mettre en place les vues centrales du projet.
- **Critères d’acceptation**:
- Chaque projet expose ces vues.
- Les données affichées sont cohérentes.
- Les transitions entre vues sont fluides.

#### ST-022 - Définir le modèle source/draft/output/version/export

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-016
- **Description**: Formaliser la filiation entre sources, brouillons, sorties et exports.
- **Critères d’acceptation**:
- Les relations sont persistées en base.
- Une source peut produire plusieurs dérivés.
- L’historique est interrogeable.

#### ST-023 - Implémenter le stockage des assets liés au projet

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-022
- **Description**: Gérer pièces jointes, PDF, exports et assets visuels.
- **Critères d’acceptation**:
- Les assets sont uploadables et téléchargeables.
- Les permissions sont respectées.
- Les assets sont traçables par projet.

---

## EPIC-06 - Ingestion de contenu source

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-024 - Ingestion par prompt texte et sujet

- **Type**: Story
- **Priorité**: P0
- **Complexité**: S
- **Dépendances**: ST-021
- **Description**: Accepter un sujet, un angle ou un prompt libre.
- **Critères d’acceptation**:
- L’utilisateur peut saisir un texte brut.
- La source est enregistrée.
- La génération peut partir de cette source.

#### ST-025 - Import de texte long et Markdown

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-024
- **Description**: Permettre l’import de notes longues et fichiers Markdown.
- **Critères d’acceptation**:
- Le contenu est nettoyé et normalisé.
- Le formatage essentiel est conservé.
- La source extraite est exploitable par le moteur.

#### ST-026 - Import PDF et extraction de points clés

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-024, ST-004
- **Description**: Extraire le texte d’un PDF puis résumer les points clés.
- **Critères d’acceptation**:
- Un PDF peut être uploadé.
- Le texte extrait est stocké.
- Les points clés sont générés et éditables.

#### ST-027 - Import de thread existant

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-024
- **Description**: Coller un thread X existant pour analyse et enrichissement.
- **Critères d’acceptation**:
- Le thread est découpé en posts.
- La structure est reconnue.
- L’utilisateur peut lancer une version enrichie.

#### ST-028 - Import via URL d’article

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-024
- **Description**: Extraire et nettoyer un contenu à partir d’un lien.
- **Critères d’acceptation**:
- Le système récupère le texte principal.
- Les erreurs de scraping sont gérées.
- Le contenu est rattaché à la source.

#### ST-029 - Import de transcription audio

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-024
- **Description**: Permettre l’import d’une transcription ou d’un texte issu d’audio.
- **Critères d’acceptation**:
- Le texte est structuré en sections.
- Les points clés sont détectés.
- La source est réutilisable.

---

## EPIC-07 - Couche multi-provider LLM et orchestration IA

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-030 - Intégrer LiteLLM comme couche d’abstraction

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-004
- **Description**: Brancher LiteLLM en mode proxy ou dépendance backend.
- **Critères d’acceptation**:
- Le backend appelle un provider via une interface unifiée.
- Le provider par défaut est configurable.
- Les clés restent côté serveur.

#### ST-031 - Modéliser les providers, modèles et règles de routage

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-030
- **Description**: Définir modèles disponibles, capacités, coûts et priorités.
- **Critères d’acceptation**:
- Un modèle peut être activé/désactivé.
- Le routage dépend du type de tâche.
- Les métadonnées de coût sont stockées.

#### ST-032 - Gérer retry, fallback et erreurs fournisseurs

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-030
- **Description**: Encadrer les erreurs réseau, timeouts, réponses invalides et fallback.
- **Critères d’acceptation**:
- Les échecs transitoires sont rejoués.
- Un fallback peut être activé par feature.
- Les erreurs sont journalisées.

#### ST-033 - Tracer coût estimé, tokens et latence par appel

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-030
- **Description**: Enregistrer métriques de coût et consommation pour chaque opération IA.
- **Critères d’acceptation**:
- Chaque appel produit un événement d’usage.
- Les coûts sont reliés au ledger de crédits.
- Les dashboards internes peuvent les exploiter.

---

## EPIC-08 - Moteur d’idéation

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-034 - Générer idées de threads, hooks et angles

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-024, ST-030
- **Description**: Proposer idées, hooks, angles et contre-angles à partir d’un sujet.
- **Critères d’acceptation**:
- L’utilisateur peut choisir un type d’idéation.
- Les résultats sont sauvegardables.
- Chaque idée peut lancer une génération.

#### ST-035 - Générer variantes par niveau et persona

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-034
- **Description**: Produire des idées adaptées débutant, intermédiaire, avancé ou à un persona.
- **Critères d’acceptation**:
- Les variantes sont clairement labellisées.
- Les préférences utilisateur influencent les résultats.
- Les idées restent éditables.

#### ST-036 - Proposer séries éditoriales et calendrier d’idées

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-034
- **Description**: Générer des séries hebdomadaires et une organisation par thème.
- **Critères d’acceptation**:
- Les idées sont regroupées par thème.
- Un export de calendrier est possible.
- Les items peuvent être convertis en projet.

---

## EPIC-09 - Génération de thread

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-037 - Générer un thread complet à partir d’une source

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-024, ST-030, ST-022
- **Description**: Produire un thread structuré depuis une source.
- **Critères d’acceptation**:
- Le thread est généré de manière asynchrone.
- Le résultat est stocké comme draft/output.
- L’utilisateur voit l’état du job.

#### ST-038 - Ajouter contrôles de génération

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-037
- **Description**: Gérer longueur, ton, niveau technique, CTA, nombre de posts, style pédagogique.
- **Critères d’acceptation**:
- Les paramètres sont visibles côté UI.
- Ils sont transmis à la couche IA.
- Ils modifient réellement les sorties.

#### ST-039 - Générer variantes courte, longue, humanisée, authoritative, virale, teaching-first

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037
- **Description**: Décliner un thread dans plusieurs variantes.
- **Critères d’acceptation**:
- Chaque variante est traçable.
- Les coûts sont comptabilisés séparément.
- L’utilisateur peut comparer les variantes.

#### ST-040 - Régénération partielle par hook, transition, conclusion ou post individuel

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-037
- **Description**: Cibler une partie du thread sans régénérer tout le fil.
- **Critères d’acceptation**:
- La sélection partielle est possible dans l’éditeur.
- La régénération n’écrase pas les sections figées.
- Une nouvelle version est créée.

---

## EPIC-10 - Profils de voix et mémoire éditoriale

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-041 - Créer les profils de voix

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-019
- **Description**: Permettre plusieurs voix éditoriales par utilisateur ou workspace.
- **Critères d’acceptation**:
- Un profil de voix est créable, clonable et supprimable.
- Il peut être sélectionné lors d’une génération.
- Les champs de style sont persistés.

#### ST-042 - Stocker expressions préférées, expressions interdites, structures favorites et CTA

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-041
- **Description**: Formaliser la mémoire éditoriale exploitable par les prompts.
- **Critères d’acceptation**:
- Les préférences influencent les sorties.
- Les éléments interdits sont évités.
- Le profil est éditable depuis l’UI.

#### ST-043 - Aligner la génération sur un profil de voix

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-041, ST-037
- **Description**: Utiliser la mémoire éditoriale dans génération et repurposing.
- **Critères d’acceptation**:
- Le profil choisi apparaît dans la requête de génération.
- Le rendu diffère selon la voix.
- Les sorties restent auditées.

---

## EPIC-11 - Enrichissement pédagogique

**Type**: Epic  
**Priorité**: P1  
**Complexité**: XL

### Stories

#### ST-044 - Générer fiche de synthèse et résumé ultra-court

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037
- **Description**: Produire une fiche claire et un condensé réutilisable.
- **Critères d’acceptation**:
- Les deux formats peuvent être générés depuis une source ou un thread.
- Les sorties sont stockées comme outputs.
- Les templates de rendu sont distincts.

#### ST-045 - Générer glossaire, définitions simplifiées et analogies

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037
- **Description**: Créer des éléments pédagogiques de compréhension.
- **Critères d’acceptation**:
- Les concepts clés sont détectés.
- Chaque définition est éditable.
- Les analogies sont séparées du texte principal.

#### ST-046 - Générer mini-quiz, réponses expliquées et questions de compréhension

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-037
- **Description**: Créer un quiz pédagogique avec correction.
- **Critères d’acceptation**:
- Le quiz contient questions, options et bonne réponse.
- Les explications sont stockées.
- L’utilisateur peut exporter le quiz.

#### ST-047 - Générer erreurs fréquentes, points à retenir et progression de difficulté

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-037
- **Description**: Produire des modules de révision et de progression pédagogique.
- **Critères d’acceptation**:
- Les rubriques sont distinguées dans la sortie.
- Elles peuvent être recombinées dans d’autres formats.
- Elles sont éditables.

#### ST-048 - Transformer un sujet en séquences d’apprentissage

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-037
- **Description**: Découper un sujet en modules, sous-notions et étapes.
- **Critères d’acceptation**:
- Le plan est hiérarchisé.
- Il peut servir de base à une mini-formation.
- Il est relié à la source initiale.

---

## EPIC-12 - Repurposing multi-format

**Type**: Epic  
**Priorité**: P1  
**Complexité**: XL

### Stories

#### ST-049 - Générer post court, note pédagogique et email court

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037
- **Description**: Transformer une source en formats courts réutilisables.
- **Critères d’acceptation**:
- Chaque format a son template.
- Le ton et l’objectif restent configurables.
- Les outputs sont versionnés.

#### ST-050 - Générer lead magnet, page de vente courte et FAQ

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-049
- **Description**: Ajouter les formats de monétisation et conversion.
- **Critères d’acceptation**:
- Les formats sont générables depuis un même contenu source.
- Les CTA sont personnalisables.
- Les sorties sont exportables.

#### ST-051 - Générer plan de mini-formation et script vidéo court

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-048
- **Description**: Décliner un contenu en séquence pédagogique ou script.
- **Critères d’acceptation**:
- Le plan suit une structure pédagogique claire.
- Le script possède un format distinct.
- Les deux peuvent être édités.

#### ST-052 - Générer bundle de campagne multi-assets

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-049, ST-050
- **Description**: Produire un lot cohérent thread + email + PDF + CTA.
- **Critères d’acceptation**:
- Le bundle regroupe plusieurs outputs liés.
- L’utilisateur peut lancer la génération en une opération.
- Les coûts agrégés sont visibles.

---

## EPIC-13 - Bibliothèque de templates

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-053 - Créer les templates système initiaux

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037, ST-049
- **Description**: Livrer la première bibliothèque de templates éditoriaux et pédagogiques.
- **Critères d’acceptation**:
- Les templates listés dans le PRD existent.
- Ils sont catégorisés par format.
- Ils sont sélectionnables à la génération.

#### ST-054 - Permettre clonage et personnalisation de templates

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-053
- **Description**: Autoriser la duplication d’un template au niveau utilisateur/workspace.
- **Critères d’acceptation**:
- Un template cloné est modifiable sans toucher l’original.
- Les droits workspace s’appliquent.
- L’historique de modification est conservé.

#### ST-055 - Activer/désactiver les templates par plan ou feature flag

- **Type**: Tech
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-053, ST-079
- **Description**: Conditionner l’accès à certains templates.
- **Critères d’acceptation**:
- Les templates premium sont contrôlés.
- L’admin peut gérer leur disponibilité.
- Le front masque proprement les éléments non accessibles.

---

## EPIC-14 - Éditeur avancé, versions et diff

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-056 - Construire l’éditeur riche de contenu

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-021, ST-037
- **Description**: Offrir un éditeur pour modifier manuellement les contenus.
- **Critères d’acceptation**:
- L’utilisateur peut éditer tous les outputs textuels.
- Les modifications sont sauvegardées.
- L’UI gère correctement les longs contenus.

#### ST-057 - Implémenter versioning et restauration

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-056, ST-022
- **Description**: Historiser les versions et permettre un rollback.
- **Critères d’acceptation**:
- Chaque modification produit une version.
- Une version antérieure peut être restaurée.
- La filiation des versions reste lisible.

#### ST-058 - Ajouter diff visuel entre versions

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-057
- **Description**: Comparer deux versions de contenu.
- **Critères d’acceptation**:
- Les ajouts et suppressions sont visibles.
- Le diff reste lisible sur des threads multi-posts.
- L’utilisateur choisit les versions à comparer.

#### ST-059 - Ajouter sélection, figer bloc, suggestions IA ciblées et accept/reject

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-056, ST-040
- **Description**: Permettre l’édition assistée bloc par bloc.
- **Critères d’acceptation**:
- Une zone peut être sélectionnée.
- Une zone peut être marquée non modifiable.
- Les suggestions peuvent être acceptées ou rejetées.

---

## EPIC-15 - Export et documents

**Type**: Epic  
**Priorité**: P0  
**Complexité**: L

### Stories

#### ST-060 - Export texte/Markdown/copy-paste

- **Type**: Story
- **Priorité**: P0
- **Complexité**: S
- **Dépendances**: ST-056
- **Description**: Copier ou exporter les contenus au format texte et Markdown.
- **Critères d’acceptation**:
- L’utilisateur peut copier un thread proprement segmenté.
- Un export Markdown est disponible.
- Les métadonnées minimales sont conservées.

#### ST-061 - Générer PDF téléchargeable

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-044, ST-004
- **Description**: Produire des PDF propres via Playwright ou équivalent.
- **Critères d’acceptation**:
- Le PDF respecte un template de rendu.
- La génération passe par une tâche asynchrone.
- Le fichier est stocké comme asset/export.

#### ST-062 - Gérer exports packagés

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-052, ST-061
- **Description**: Regrouper plusieurs outputs dans un bundle exportable.
- **Critères d’acceptation**:
- Le bundle contient tous les assets attendus.
- Le téléchargement est possible en une opération.
- Le coût d’export est tracé.

---

## EPIC-16 - Qualité, scoring et recommandations

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-063 - Calculer scores de clarté, structure, pédagogie et lisibilité

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-037, ST-056
- **Description**: Fournir une évaluation exploitable avant export ou publication.
- **Critères d’acceptation**:
- Les scores sont visibles dans l’UI.
- Les dimensions sont distinctes.
- Les résultats sont recalculables après édition.

#### ST-064 - Ajouter scores engagement, conversion, ton et redondance

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-063
- **Description**: Étendre l’évaluation à des signaux plus marketing.
- **Critères d’acceptation**:
- Les scores sont justifiés par des explications.
- Les dimensions ne sont pas mélangées.
- Le modèle de scoring reste configurable.

#### ST-065 - Générer recommandations d’amélioration actionnables

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-063
- **Description**: Transformer le scoring en suggestions concrètes.
- **Critères d’acceptation**:
- Chaque score faible peut renvoyer des suggestions.
- Les suggestions peuvent déclencher une régénération ciblée.
- Les améliorations sont traçables.

---

## EPIC-17 - Bibliothèque de contenus, recherche et filiation

**Type**: Epic  
**Priorité**: P1  
**Complexité**: L

### Stories

#### ST-066 - Construire la bibliothèque de contenus

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-022
- **Description**: Centraliser sources, drafts, outputs et exports.
- **Critères d’acceptation**:
- L’utilisateur retrouve tous ses contenus.
- Les formats sont clairement identifiés.
- Les données sont filtrables.

#### ST-067 - Implémenter recherche et filtres

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-066
- **Description**: Filtrer par sujet, format, date, statut, coût, performance ou campagne.
- **Critères d’acceptation**:
- Les filtres sont combinables.
- Les résultats sont paginés.
- Les droits workspace sont respectés.

#### ST-068 - Visualiser la filiation source -> dérivés

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-022, ST-066
- **Description**: Rendre visible les transformations depuis une source.
- **Critères d’acceptation**:
- Une source affiche tous ses dérivés.
- Les liens restent navigables.
- La vue aide à mesurer la réutilisation.

---

## EPIC-18 - Crédits, quotas et ledger d’usage

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-069 - Créer wallet et ledger de crédits

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-014, ST-033
- **Description**: Gérer le portefeuille, le solde et les lignes de ledger.
- **Critères d’acceptation**:
- Chaque workspace a un wallet.
- Chaque consommation produit une ligne de ledger.
- Les soldes sont cohérents et auditables.

#### ST-070 - Tarifer les actions IA et exports

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-069, ST-033
- **Description**: Associer un coût crédit à chaque action.
- **Critères d’acceptation**:
- Le coût est connu avant exécution si possible.
- Le débit est appliqué après traitement ou réservation.
- Les règles de tarification sont administrables.

#### ST-071 - Appliquer quotas mensuels, quotidiens, horaires et limites par action

- **Type**: Story
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-069
- **Description**: Bloquer ou limiter les usages excessifs.
- **Critères d’acceptation**:
- Les limites sont configurables par plan.
- Un dépassement renvoie un message clair.
- Les jobs ne partent pas si le solde est insuffisant.

#### ST-072 - Ajouter bonus, crédits offerts, sponsorisés, remboursés et expirables

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-069
- **Description**: Couvrir les variantes de crédit prévues par le PRD.
- **Critères d’acceptation**:
- Les types de crédits sont distingués.
- Les expirations sont gérées.
- L’admin peut créditer/débiter manuellement.

#### ST-073 - Construire le dashboard de consommation

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-069, ST-070
- **Description**: Afficher solde, projection, actions coûteuses et historique.
- **Critères d’acceptation**:
- Le solde courant est visible.
- L’utilisateur voit les principales consommations.
- Les données correspondent au ledger.

---

## EPIC-19 - Billing et monétisation Lemon Squeezy

**Type**: Epic  
**Priorité**: P1  
**Complexité**: XL

### Stories

#### ST-074 - Modéliser plans, features et entitlements

- **Type**: Tech
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-069
- **Description**: Définir les plans, limites et droits activables.
- **Critères d’acceptation**:
- Les plans existent en base.
- Les features sont liées aux plans.
- Les droits sont exploitables par le produit.

#### ST-075 - Intégrer checkout Lemon Squeezy

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-074
- **Description**: Créer ou relier un client billing et lancer le paiement.
- **Critères d’acceptation**:
- Un utilisateur peut ouvrir un checkout.
- Le lien est rattaché au bon plan.
- La création du customer local est assurée.

#### ST-076 - Consommer webhooks Lemon Squeezy

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-075
- **Description**: Mettre à jour abonnement, statut et crédits depuis les webhooks.
- **Critères d’acceptation**:
- Les signatures sont vérifiées.
- Les événements sont persistés bruts.
- Le traitement est idempotent.

#### ST-077 - Gérer upgrade, downgrade, cancel, past_due et renouvellement

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-076
- **Description**: Répercuter les changements d’abonnement dans l’app.
- **Critères d’acceptation**:
- Les entitlements sont recalculés.
- Les crédits mensuels sont réinitialisés si nécessaire.
- L’historique billing est traçable.

#### ST-078 - Gérer packs de crédits et offres promotionnelles

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-076
- **Description**: Ajouter achats ponctuels et promotions.
- **Critères d’acceptation**:
- Un pack crédite le wallet correct.
- Les coupons/promos sont reflétés en base.
- Les actions sont auditables.

---

## EPIC-20 - Intégration X

**Type**: Epic  
**Priorité**: P1  
**Complexité**: XL

### Stories

#### ST-079 - Modéliser le compte X connecté

- **Type**: Tech
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-008
- **Description**: Créer la table d’intégration X et stocker tokens chiffrés, scopes, expiration et statut.
- **Critères d’acceptation**:
- Les champs sensibles sont chiffrés.
- Le lien avec l’utilisateur/workspace est clair.
- L’état de connexion est exposé via API.

#### ST-080 - Implémenter OAuth 2.0 PKCE côté backend

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-079
- **Description**: Gérer `connect`, `callback`, `status`, `disconnect`.
- **Critères d’acceptation**:
- Le backend génère state, code_verifier et code_challenge.
- Le callback échange le code contre un token utilisateur.
- Les erreurs de consentement et de state sont gérées.

#### ST-081 - Rafraîchir les tokens X avec offline.access

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-080
- **Description**: Maintenir la connexion sans reconnexion trop fréquente.
- **Critères d’acceptation**:
- L’expiration est détectée.
- Le refresh met à jour les tokens stockés.
- Les échecs sont journalisés.

#### ST-082 - Publier un post simple sur X

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-080
- **Description**: Envoyer un contenu simple via `POST /2/tweets`.
- **Critères d’acceptation**:
- Le backend publie au nom de l’utilisateur.
- L’id du post créé est stocké.
- Les erreurs API sont visibles côté UI.

#### ST-083 - Publier un thread multi-posts

- **Type**: Story
- **Priorité**: P1
- **Complexité**: L
- **Dépendances**: ST-082, ST-004
- **Description**: Publier les posts en chaîne avec gestion des échecs partiels.
- **Critères d’acceptation**:
- Les posts sont publiés dans l’ordre.
- L’état de chaque segment est tracé.
- Les retries ne dupliquent pas silencieusement.

#### ST-084 - Ajouter scheduling et publication différée

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-083, ST-004
- **Description**: Programmer une publication X via Celery/beat.
- **Critères d’acceptation**:
- Une publication peut être planifiée.
- Le job programmé est visible.
- L’échec différé remonte une notification.

#### ST-085 - Importer profil et contenus X pour audit simple

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-080
- **Description**: Récupérer profil, posts et premiers signaux utiles.
- **Critères d’acceptation**:
- Le profil X est affichable.
- Des posts peuvent être importés comme sources.
- Les coûts et limites API sont respectés.

---

## EPIC-21 - Analytics produit et analytics diffusion

**Type**: Epic  
**Priorité**: P1  
**Complexité**: XL

### Stories

#### ST-086 - Journaliser les événements produit

- **Type**: Tech
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-022, ST-033
- **Description**: Tracer génération, export, publication, échec, coût et usage.
- **Critères d’acceptation**:
- Les événements clés sont persistés.
- Chaque événement possède un type et des métadonnées.
- Les dashboards peuvent les exploiter.

#### ST-087 - Construire les analytics internes

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-086, ST-073
- **Description**: Afficher contenus générés, formats utilisés, coût par action, temps gagné et réutilisation.
- **Critères d’acceptation**:
- Les métriques de base sont visibles par workspace.
- Les données peuvent être filtrées par période.
- Les graphiques restent compréhensibles.

#### ST-088 - Ajouter analytics de performance des contenus connectés

- **Type**: Story
- **Priorité**: P2
- **Complexité**: L
- **Dépendances**: ST-085
- **Description**: Remonter impressions, likes, replies, CTR, performances par angle ou longueur.
- **Critères d’acceptation**:
- Les métriques sont reliées au contenu source.
- Les limitations API sont gérées.
- Les données sont rafraîchissables.

#### ST-089 - Mesurer conversion génération -> export -> publication

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-086, ST-087
- **Description**: Donner une vision du funnel produit.
- **Critères d’acceptation**:
- Le funnel est calculable.
- Les abandons sont visibles.
- Les segments par persona ou format sont possibles.

---

## EPIC-22 - Collaboration et workflow équipe

**Type**: Epic  
**Priorité**: P2  
**Complexité**: L

### Stories

#### ST-090 - Ajouter commentaires sur les contenus

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-056, ST-015
- **Description**: Permettre la revue collaborative.
- **Critères d’acceptation**:
- Un membre autorisé peut commenter.
- Les commentaires sont horodatés et attribués.
- Les permissions sont respectées.

#### ST-091 - Implémenter assignation et demande de validation

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-090
- **Description**: Assigner un draft et demander review/approval.
- **Critères d’acceptation**:
- Un contenu peut être assigné.
- Un statut de validation existe.
- L’historique des changements de statut est conservé.

#### ST-092 - Ajouter verrouillage, duplication, archivage et traçabilité des modifications

- **Type**: Story
- **Priorité**: P2
- **Complexité**: M
- **Dépendances**: ST-057, ST-090
- **Description**: Encadrer le travail multi-utilisateur.
- **Critères d’acceptation**:
- Un contenu peut être verrouillé.
- La duplication conserve la source.
- Les actions sont visibles en audit.

---

## EPIC-23 - Back-office et administration

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-093 - Mettre en place l’admin Django métier

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: L
- **Dépendances**: ST-008, ST-014, ST-022, ST-069
- **Description**: Exposer utilisateurs, workspaces, contenus, crédits, billing et intégrations dans un back-office exploitable.
- **Critères d’acceptation**:
- Les objets clés sont consultables en admin.
- Les filtres et recherches essentiels existent.
- Les actions dangereuses sont protégées.

#### ST-094 - Ajouter gestion manuelle des crédits, suspension de comptes et support interne

- **Type**: Story
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-093
- **Description**: Donner aux admins les moyens de corriger ou modérer.
- **Critères d’acceptation**:
- L’admin peut créditer/débiter un wallet.
- Un compte peut être suspendu/réactivé.
- L’action est journalisée.

#### ST-095 - Ajouter feature flags et paramètres globaux

- **Type**: Story
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-093
- **Description**: Piloter le rollout de fonctionnalités et limites.
- **Critères d’acceptation**:
- Une feature peut être activée par environnement, plan ou workspace.
- Les changements sont auditables.
- Le frontend et backend lisent la même source de vérité.

#### ST-096 - Ajouter support A/B tests

- **Type**: Story
- **Priorité**: P3
- **Complexité**: M
- **Dépendances**: ST-095, ST-086
- **Description**: Tester templates, parcours ou features.
- **Critères d’acceptation**:
- Un utilisateur peut appartenir à une variante.
- Les résultats sont mesurables.
- Le test peut être désactivé proprement.

---

## EPIC-24 - Observabilité, sûreté de fonctionnement et exploitation

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-097 - Intégrer logging structuré et traçabilité des erreurs

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-002, ST-004
- **Description**: Uniformiser logs applicatifs et jobs asynchrones.
- **Critères d’acceptation**:
- Les logs sont structurés.
- Les erreurs critiques sont corrélables.
- Les jobs Celery sont identifiables.

#### ST-098 - Intégrer Sentry ou équivalent

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: S
- **Dépendances**: ST-097
- **Description**: Centraliser les erreurs front et back.
- **Critères d’acceptation**:
- Les erreurs serveur remontent.
- Les erreurs frontend remontent.
- Les environnements sont séparés.

#### ST-099 - Exposer health checks, readiness et monitoring basique

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: S
- **Dépendances**: ST-002, ST-004
- **Description**: Permettre à Coolify et à l’équipe d’observer l’état des services.
- **Critères d’acceptation**:
- Les services exposent un healthcheck.
- Les dépendances critiques sont vérifiées.
- La doc d’exploitation existe.

#### ST-100 - Mettre en place sauvegardes et restauration de base

- **Type**: Ops
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-006
- **Description**: Sécuriser la continuité de service.
- **Critères d’acceptation**:
- Une stratégie de backup est définie.
- Un test de restauration est documenté.
- La fréquence et la rétention sont claires.

#### ST-101 - Documenter déploiement VPS/Coolify et runbooks d’incident

- **Type**: Ops
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-006, ST-099
- **Description**: Formaliser les procédures d’exploitation.
- **Critères d’acceptation**:
- Le runbook couvre redéploiement, rollback et incident worker.
- Les variables d’environnement critiques sont listées.
- La procédure est testable.

---

## EPIC-25 - Sécurité, conformité et anti-abus

**Type**: Epic  
**Priorité**: P0  
**Complexité**: XL

### Stories

#### ST-102 - Chiffrer tokens X et secrets sensibles en base

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-079
- **Description**: Protéger les credentials stockés.
- **Critères d’acceptation**:
- Les champs sensibles ne sont pas stockés en clair.
- La rotation de clé est possible.
- La lecture est limitée au backend.

#### ST-103 - Ajouter rate limiting et protections anti-abus

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-004, ST-009
- **Description**: Encadrer login, génération, webhooks et endpoints sensibles.
- **Critères d’acceptation**:
- Les endpoints critiques sont limités.
- Les abus sont détectables.
- Les erreurs renvoyées restent explicites.

#### ST-104 - Gérer permissions fines backend/frontend

- **Type**: Tech
- **Priorité**: P0
- **Complexité**: M
- **Dépendances**: ST-015
- **Description**: Aligner contrôle d’accès API et UI.
- **Critères d’acceptation**:
- Les endpoints refusent les actions non autorisées.
- Le frontend masque les actions interdites.
- Les tests de permissions existent.

#### ST-105 - Journaliser les événements de sécurité et audit critique

- **Type**: Tech
- **Priorité**: P1
- **Complexité**: M
- **Dépendances**: ST-012, ST-103
- **Description**: Conserver une traçabilité exploitable.
- **Critères d’acceptation**:
- Les événements sensibles sont journalisés.
- L’admin peut les consulter.
- Les horodatages et acteurs sont conservés.

---

## EPIC-26 - Acquisition, viral loops et extensions produit

**Type**: Epic  
**Priorité**: P3  
**Complexité**: L

### Stories

#### ST-106 - Ajouter programme d’invitation avec récompenses crédits

- **Type**: Story
- **Priorité**: P3
- **Complexité**: M
- **Dépendances**: ST-072
- **Description**: Récompenser les recommandations.
- **Critères d’acceptation**:
- Chaque utilisateur possède un lien d’invitation.
- Le reward crédite le bon wallet.
- Les abus évidents sont évités.

#### ST-107 - Ajouter galerie publique d’exemples

- **Type**: Story
- **Priorité**: P3
- **Complexité**: M
- **Dépendances**: ST-053, ST-066
- **Description**: Montrer des cas d’usage et templates.
- **Critères d’acceptation**:
- Les contenus publics sont explicitement approuvés.
- La galerie est filtrable.
- Chaque exemple renvoie à un template ou format.

#### ST-108 - Ajouter bibliothèque communautaire / marketplace de templates

- **Type**: Story
- **Priorité**: P3
- **Complexité**: L
- **Dépendances**: ST-054, ST-107
- **Description**: Permettre partage ou vente de templates/styles.
- **Critères d’acceptation**:
- Un template peut être publié ou partagé.
- Les droits d’accès sont contrôlés.
- Le modèle économique peut être branché plus tard.

---

## 6. Backlog transversal non fonctionnel

## NFR-01 - Performance

- Temps de réponse UI acceptable sur navigation courante.
- Tâches lourdes traitées de manière asynchrone.
- Gestion des timeouts et annulations utilisateur.

## NFR-02 - Fiabilité

- Jobs IA et exports idempotents quand possible.
- Reprise sur erreur pour les opérations différées.
- Sauvegarde et restauration documentées.

## NFR-03 - Maintenabilité

- Découpage par apps métier côté Django.
- Séparation claire services, modèles, serializers, tâches.
- Typage frontend et conventions de code documentées.

## NFR-04 - Transparence coût

- Chaque action coûteuse doit être visible avant ou après exécution.
- Les coûts réels et estimés doivent être traçables.
- Les limitations dues à X ou aux LLM doivent être explicites.

## NFR-05 - Sécurité

- Aucun secret sensible dans le frontend.
- Tokens externes chiffrés.
- Vérification de signature sur webhooks.
- Contrôle d’accès strict sur workspaces et contenus.

---

## 7. Dépendances externes majeures

- LiteLLM et au moins un provider LLM actif
- Lemon Squeezy
- API X avec app développeur configurée
- PostgreSQL
- Redis
- Coolify/VPS
- Solution email transactionnel
- Outil d’erreurs et monitoring

---

## 8. Proposition d’ordre d’exécution concret

1. EPIC-01, EPIC-02, EPIC-03
2. EPIC-05, EPIC-06, EPIC-07
3. EPIC-09, EPIC-14, EPIC-15, EPIC-18, EPIC-23, EPIC-24, EPIC-25
4. EPIC-04, EPIC-08, EPIC-10, EPIC-11, EPIC-12, EPIC-13, EPIC-17
5. EPIC-19, EPIC-20, EPIC-21
6. EPIC-22, EPIC-26

---

## 9. Définition de done globale

Un item de backlog est considéré terminé si :

- le comportement est implémenté ;
- les permissions et impacts crédits sont gérés si applicables ;
- les erreurs sont traitées ;
- les logs ou événements utiles sont présents ;
- les tests essentiels existent ;
- la documentation minimale est mise à jour ;
- le front et le back sont cohérents ;
- l’item est exploitable depuis un compte réel ou un environnement de test.
