# Epics produit - ScribeThread AI

## 1. Objectif du document

Ce document définit les **epics produit** de ScribeThread AI en tenant compte de deux sources :

- la documentation produit et technique déjà rédigée ;
- le frontend MVP existant dans [`frontend`](/mnt/c/Users/jean/Documents/2026/Thread/frontend).

Le frontend existant constitue une **base UI très solide** et couvre déjà une grande partie des surfaces produit :

- authentification
- onboarding
- dashboard
- création de projet
- génération de thread
- édition
- repurposing
- quiz / PDF
- bibliothèque
- templates
- analytics
- crédits / billing
- publication
- intégration X
- workspace
- settings
- support
- admin

En revanche, l’analyse du code montre que cette base est aujourd’hui surtout un **frontend shell de pré-MVP** :

- la majorité des données sont mockées localement ;
- `react-query` est installé mais pas réellement utilisé ;
- il n’y a pas encore de vraie couche API ;
- il n’y a pas de guards d’authentification ni de RBAC ;
- les routes ne sont pas encore liées à des ressources métier (`/editor/:id`, `/projects/:id`, etc.) ;
- les actions principales restent visuelles plus que fonctionnelles.

L’objectif des epics ci-dessous est donc clair : **transformer cette maquette avancée en produit réellement exploitable**, sans refaire inutilement l’UI déjà produite.

---

## 2. Lecture stratégique

### Ce que le frontend nous fait gagner

- une cartographie produit déjà très claire ;
- un design system cohérent ;
- un shell d’application déjà structuré ;
- des parcours déjà visibles de bout en bout ;
- une excellente base pour brancher progressivement le backend.

### Ce qu’il ne faut pas supposer

- que le produit est déjà un MVP connecté ;
- que les flows existants sont déjà validés métier ;
- que les pages actuelles gèrent données, permissions, erreurs et persistance ;
- que les zones admin, analytics, billing ou X sont déjà opérationnelles.

### Principe de travail recommandé

Chaque epic doit réutiliser au maximum l’existant du frontend, puis ajouter :

- la couche API ;
- la persistance backend ;
- la logique métier ;
- les permissions ;
- les états réels (`loading`, `empty`, `error`, `success`) ;
- la traçabilité, la consommation de crédits et l’observabilité.

---

## 3. Synthèse de l’alignement du frontend actuel

## Alignement fort

- Auth / onboarding
- Dashboard
- New project
- Thread generator
- Editor
- Repurposing
- Credits / billing
- Publishing
- Integration X
- Workspace
- Settings

## Alignement partiel

- Library
- Templates
- Analytics
- Admin
- Support

## Faiblesses structurantes à traiter

- absence de couche data réelle ;
- absence d’auth guard et de gestion de session réelle ;
- absence de routing métier par identifiants ;
- absence de composants connectés à des entités réelles ;
- absence d’orchestration API / cache / mutations ;
- absence de validation technique du frontend dans l’environnement actuel sans installation des dépendances.

---

## 4. Epics

## EPIC-01 - Socle applicatif connecté

### Objectif

Transformer le frontend actuel en application réellement connectée, avec architecture de données, conventions de routing, gestion d’état serveur et intégration API.

### Pourquoi cet epic existe

Le frontend a déjà toutes les surfaces majeures, mais la plupart des pages reposent sur des tableaux inline, du state local simple et des boutons non branchés.

### Ce qui existe déjà dans le frontend

- shell global dans [`App.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/App.tsx)
- `QueryClientProvider` déjà en place dans [`App.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/App.tsx)
- layout et sidebar réutilisables dans [`AppLayout.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/components/layout/AppLayout.tsx) et [`AppSidebar.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/components/layout/AppSidebar.tsx)

### Ce qu’il faut construire

- couche `services/api`
- hooks `react-query` métier
- conventions de clés de cache
- routing avec paramètres métier
- layout protégé pour les zones authentifiées
- gestion des états `loading / empty / error`
- normalisation des formulaires et mutations

### Résultat attendu

Le frontend cesse d’être une maquette statique et devient une interface pilotée par des données réelles.

---

## EPIC-02 - Authentification, session et contrôle d’accès

### Objectif

Rendre réels les parcours d’authentification, les sessions, les redirections protégées et les permissions d’accès.

### Ce qui existe déjà dans le frontend

- page auth riche dans [`AuthPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AuthPage.tsx)
- onboarding structuré dans [`OnboardingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/OnboardingPage.tsx)
- route d’entrée `/auth`

### Ce qu’il faut construire

- signup / login réels
- forgot/reset password réels
- éventuellement Google OAuth et magic link
- session persistée
- route guards
- redirections selon état d’onboarding
- RBAC minimal pour pages sensibles
- protection de `/admin`

### Résultat attendu

Un utilisateur réel peut s’inscrire, se connecter, rester connecté, terminer son onboarding et accéder uniquement aux zones autorisées.

---

## EPIC-03 - Onboarding éditorial et profil utilisateur

### Objectif

Transformer l’onboarding actuel en source réelle de personnalisation produit.

### Ce qui existe déjà dans le frontend

- wizard 4 étapes dans [`OnboardingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/OnboardingPage.tsx)
- champs déjà cohérents avec le PRD

### Ce qu’il faut construire

- persistance des réponses
- modèle backend des préférences éditoriales
- reprise d’onboarding interrompu
- exploitation des préférences dans la génération
- synchronisation avec les paramètres utilisateur

### Résultat attendu

Les réponses d’onboarding ne sont plus décoratives ; elles alimentent réellement prompts, formats, recommandations et defaults du produit.

---

## EPIC-04 - Workspaces, membres, rôles et organisation des projets

### Objectif

Donner un cadre multi-workspace et multi-utilisateur réel au produit.

### Ce qui existe déjà dans le frontend

- page workspace dans [`WorkspacePage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/WorkspacePage.tsx)
- navigation globale par domaines métier dans [`AppSidebar.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/components/layout/AppSidebar.tsx)
- entrée projet via [`NewProjectPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/NewProjectPage.tsx)

### Ce qu’il faut construire

- modèle workspace
- invitations membres
- rôles owner/admin/editor/viewer/billing manager
- permissions par ressource
- modèle projet
- sélection active de workspace
- activity feed réel

### Résultat attendu

Le produit peut fonctionner en solo puis en équipe, avec isolation des données, des crédits, des projets et des permissions.

---

## EPIC-05 - Ingestion de contenu source et création de projet

### Objectif

Rendre réelle la création de projet à partir de différents types d’entrées.

### Ce qui existe déjà dans le frontend

- page de création très bien cadrée dans [`NewProjectPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/NewProjectPage.tsx)
- plusieurs modes d’entrée déjà exposés en UI

### Ce qu’il faut construire

- création de projet persistée
- ingestion texte, Markdown, URL, PDF, transcription, thread existant
- normalisation et stockage des sources
- extraction de points clés
- estimation et consommation crédits

### Résultat attendu

Chaque mode de démarrage du frontend correspond à un vrai pipeline d’ingestion côté backend.

---

## EPIC-06 - Génération de thread

### Objectif

Rendre opérationnel le cœur produit : transformer une source en thread X généré avec contrôle des paramètres.

### Ce qui existe déjà dans le frontend

- excellent squelette dans [`ThreadGeneratorPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/ThreadGeneratorPage.tsx)
- configuration, template, preview, variantes, coût estimé déjà visibles

### Ce qu’il faut construire

- appel réel au backend de génération
- orchestration asynchrone
- gestion d’état de job
- stockage draft / output
- variantes réelles
- consommation de crédits
- gestion d’erreurs provider

### Résultat attendu

Le générateur de thread devient la première fonctionnalité réellement monétisable et utilisable du produit.

---

## EPIC-07 - Editeur avancé, versioning et itérations IA

### Objectif

Transformer l’éditeur actuel en véritable poste de travail éditorial.

### Ce qui existe déjà dans le frontend

- très bon shell d’édition dans [`EditorPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/EditorPage.tsx)
- structure, zone centrale, outils IA, statistiques, historique et comparaison déjà visibles

### Ce qu’il faut construire

- modèle de versions
- sauvegarde réelle
- comparaison entre versions
- régénération partielle
- blocage de sections
- suggestions IA ciblées
- association de l’éditeur à une ressource réelle (`editor/:draftId`)

### Résultat attendu

L’éditeur devient le centre d’itération entre génération brute et contenu prêt à publier.

---

## EPIC-08 - Repurposing pédagogique multi-format

### Objectif

Activer la différenciation produit principale : transformer un contenu en actifs pédagogiques et marketing multiples.

### Ce qui existe déjà dans le frontend

- page claire et bien orientée conversion dans [`RepurposingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/RepurposingPage.tsx)
- formats déjà exposés

### Ce qu’il faut construire

- génération réelle de fiche PDF
- génération réelle de quiz
- résumé premium
- email
- FAQ
- mini-cours
- carrousel textuel
- batch repurposing
- suivi des outputs dérivés

### Résultat attendu

Le produit ne sert plus seulement à “générer un thread”, mais à capitaliser un savoir en plusieurs actifs exploitables.

---

## EPIC-09 - Templates, profils de voix et personnalisation éditoriale

### Objectif

Permettre une personnalisation forte de la production, côté structure et côté style.

### Ce qui existe déjà dans le frontend

- galerie de templates dans [`TemplatesPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/TemplatesPage.tsx)
- préférences IA visibles dans [`SettingsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/SettingsPage.tsx)

### Ce qu’il faut construire

- modèle template système et template custom
- duplication de template
- templates workspace
- profils de voix
- mémoire éditoriale
- liaison template + voice profile + génération

### Résultat attendu

Le produit produit des sorties moins génériques, plus cohérentes, et plus réutilisables à l’échelle d’un créateur ou d’une équipe.

---

## EPIC-10 - Bibliothèque de contenus et filiation des actifs

### Objectif

Faire de la bibliothèque un vrai système de capitalisation du savoir produit.

### Ce qui existe déjà dans le frontend

- page bibliothèque structurée dans [`LibraryPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/LibraryPage.tsx)
- recherche, filtres, tags, statuts, pagination déjà maqués

### Ce qu’il faut construire

- listing réel des contenus
- recherche serveur
- filtres combinés
- dossiers et tags réels
- relations source -> dérivés
- ouverture d’un contenu réel
- états vides et états de chargement

### Résultat attendu

Chaque source et chaque actif dérivé peuvent être retrouvés, filtrés, reliés et réutilisés.

---

## EPIC-11 - Exports et génération de documents

### Objectif

Rendre les exports réellement téléchargeables et exploitables.

### Ce qui existe déjà dans le frontend

- surfaces PDF et export déjà prévues dans le flux global
- points d’entrée visibles depuis générateur, repurposing, bibliothèque et dashboard

### Ce qu’il faut construire

- export texte / Markdown
- génération PDF asynchrone
- stockage d’assets
- bundles exportables
- historisation des exports

### Résultat attendu

Les contenus peuvent être sortis du produit sous des formats cohérents, distribuables ou monétisables.

---

## EPIC-12 - Publication et scheduling

### Objectif

Transformer la surface de publication en workflow de diffusion réel.

### Ce qui existe déjà dans le frontend

- très bon flow visuel dans [`PublishingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/PublishingPage.tsx)
- preview, planification, historique déjà présents

### Ce qu’il faut construire

- publication manuelle assistée
- publication via backend
- scheduling réel
- suivi de statut par publication
- gestion des erreurs partielles sur thread
- lien entre contenu interne et diffusion externe

### Résultat attendu

Le produit peut effectivement diffuser ce qu’il produit, sans dépendre uniquement du copier-coller.

---

## EPIC-13 - Intégration X

### Objectif

Rendre réelle l’intégration X tout en respectant les contraintes API, OAuth et coût.

### Ce qui existe déjà dans le frontend

- page d’intégration crédible dans [`IntegrationXPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/IntegrationXPage.tsx)
- statut, scopes, sync, déconnexion déjà visibles

### Ce qu’il faut construire

- flow OAuth PKCE réel
- statut connecté / non connecté réel
- refresh token si activé
- resync compte
- stockage tokens côté backend
- scopes progressifs
- import simple de posts/profil

### Résultat attendu

La page X passe d’un état “compte déjà connecté” simulé à une vraie interface OAuth pilotée par l’état backend.

---

## EPIC-14 - Crédits, quotas et transparence de consommation

### Objectif

Faire des crédits un vrai mécanisme produit et non seulement un indicateur UI.

### Ce qui existe déjà dans le frontend

- page crédits très bien cadrée dans [`CreditsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/CreditsPage.tsx)
- informations de wallet, historique, projection, coût par action

### Ce qu’il faut construire

- wallet réel
- ledger
- coûts par action
- réserve / débit / remboursement
- quotas journaliers / mensuels
- blocages et messages produit
- visibilité réelle dans la sidebar et le dashboard

### Résultat attendu

Chaque action coûteuse du produit devient traçable, explicable et contrôlable.

---

## EPIC-15 - Billing, plans et entitlements

### Objectif

Rendre réelle la monétisation et le contrôle des droits produit.

### Ce qui existe déjà dans le frontend

- page billing déjà très branchable dans [`BillingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/BillingPage.tsx)
- plans, packs, historique, coupon, upgrade déjà visibles

### Ce qu’il faut construire

- liaison Lemon Squeezy
- checkout
- webhooks
- statut d’abonnement
- entitlements par plan
- packs de crédits
- affichage réel des factures et limitations

### Résultat attendu

Le produit devient commercialisable avec une source de vérité billing robuste.

---

## EPIC-16 - Analytics produit et analytics diffusion

### Objectif

Transformer les analytics UI en un vrai système de pilotage produit et contenu.

### Ce qui existe déjà dans le frontend

- page analytics dans [`AnalyticsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AnalyticsPage.tsx)
- dashboard avec KPI dans [`Dashboard.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/Dashboard.tsx)

### Ce qu’il faut construire

- événements produit
- métriques de génération / export / publication
- coût par action
- top contenus réels
- analytics par format
- analytics connectées X quand possible
- dates de fraîcheur des données

### Résultat attendu

Les analytics cessent d’être décoratives et deviennent une base de décision produit et utilisateur.

---

## EPIC-17 - Paramètres, préférences et notifications

### Objectif

Rendre opérationnelles les zones de configuration compte et produit.

### Ce qui existe déjà dans le frontend

- page settings très exploitable dans [`SettingsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/SettingsPage.tsx)
- page notifications dédiée dans [`NotificationsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/NotificationsPage.tsx)

### Ce qu’il faut construire

- sauvegarde réelle du profil
- sécurité compte
- préférences IA
- notifications utilisateur
- préférences email / produit
- synchronisation topbar/sidebar

### Résultat attendu

Les paramètres influencent réellement le comportement du produit et non seulement l’apparence des formulaires.

---

## EPIC-18 - Administration et back-office interne

### Objectif

Faire du back-office une vraie interface d’exploitation du produit.

### Ce qui existe déjà dans le frontend

- page admin visible dans [`AdminPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AdminPage.tsx)
- tables et métriques déjà mises en scène

### Ce qu’il faut construire

- vues admin réelles
- recherche utilisateur réelle
- actions sur crédits
- suspension comptes
- vision billing
- vision intégrations
- feature flags
- audit et support interne

### Résultat attendu

L’équipe peut piloter la plateforme sans dépendre uniquement de l’admin Django brut, ou en complément de celui-ci.

---

## EPIC-19 - Support, aide produit et confiance utilisateur

### Objectif

Transformer les écrans d’aide en dispositif réel de support et d’accompagnement.

### Ce qui existe déjà dans le frontend

- support page présente dans [`SupportPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/SupportPage.tsx)
- contenu d’aide de base déjà visible

### Ce qu’il faut construire

- centre d’aide branché
- guides reliés aux zones produit
- contact support
- messages d’erreur exploitables
- aides contextuelles pour crédits, X et génération

### Résultat attendu

Le produit est plus compréhensible, plus supportable, et plus crédible dans ses flows sensibles.

---

## EPIC-20 - Qualité, validation technique et hardening frontend

### Objectif

Fiabiliser techniquement la base frontend existante avant et pendant son branchement au backend.

### Pourquoi cet epic est nécessaire

Le frontend n’a pas encore pu être validé par `build` ou `test` dans l’environnement courant, car les dépendances ne sont pas installées. Le niveau de robustesse technique ne doit donc pas être présumé.

### Ce qu’il faut construire

- installation reproductible des dépendances
- validation build
- base de tests utile
- nettoyage des reliquats non utilisés
- rationalisation du routing
- gestion des erreurs et states asynchrones
- revue responsive et accessibilité réelle

### Résultat attendu

La base frontend est techniquement fiable, vérifiable et prête à évoluer vite sans casser.

---

## 5. Ordre recommandé d’exécution

## Phase 1 - Transformer la maquette en application branchable

- EPIC-01 - Socle applicatif connecté
- EPIC-02 - Authentification, session et contrôle d’accès
- EPIC-03 - Onboarding éditorial et profil utilisateur
- EPIC-20 - Qualité, validation technique et hardening frontend

## Phase 2 - Activer le cœur de valeur

- EPIC-04 - Workspaces, membres, rôles et organisation des projets
- EPIC-05 - Ingestion de contenu source et création de projet
- EPIC-06 - Génération de thread
- EPIC-07 - Editeur avancé, versioning et itérations IA

## Phase 3 - Activer la différenciation produit

- EPIC-08 - Repurposing pédagogique multi-format
- EPIC-09 - Templates, profils de voix et personnalisation éditoriale
- EPIC-10 - Bibliothèque de contenus et filiation des actifs
- EPIC-11 - Exports et génération de documents

## Phase 4 - Activer la distribution et la monétisation

- EPIC-12 - Publication et scheduling
- EPIC-13 - Intégration X
- EPIC-14 - Crédits, quotas et transparence de consommation
- EPIC-15 - Billing, plans et entitlements

## Phase 5 - Industrialiser le produit

- EPIC-16 - Analytics produit et analytics diffusion
- EPIC-17 - Paramètres, préférences et notifications
- EPIC-18 - Administration et back-office interne
- EPIC-19 - Support, aide produit et confiance utilisateur

---

## 6. Conclusion opérationnelle

Le frontend existant est **très bien aligné avec le produit cible au niveau des surfaces et des parcours**. Il nous fait gagner un temps considérable.

Mais il faut être précis sur le diagnostic :

- ce n’est pas encore un MVP métier connecté ;
- c’est une excellente base de shell produit ;
- la prochaine étape n’est pas de redesign l’application ;
- la prochaine étape est de **brancher, structurer, persister et sécuriser** ce qui est déjà là.

Autrement dit : le frontend a déjà fait une grande partie du travail de clarification produit. Les epics ci-dessus servent maintenant à convertir cette avance UX en produit SaaS réellement opérable.
