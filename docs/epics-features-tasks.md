# Epics -> Features -> Tasks Frontend/Backend

## 1. Objectif

Ce document traduit les epics produit en **features concrètes**, puis en **tasks d’implémentation frontend et backend**.

Il sert à :

- transformer la maquette frontend existante en application réelle ;
- aligner l’UI déjà produite avec la logique métier à construire ;
- préparer un découpage de travail exécutable par lot ;
- clarifier ce qui relève du frontend et du backend pour chaque capacité produit.

---

## 2. Convention de lecture

### Epic

Grand lot produit ou technique.

### Feature

Capacité fonctionnelle cohérente à livrer à l’utilisateur.

### Tasks Frontend

Travaux nécessaires dans `frontend` pour brancher, adapter ou compléter l’interface existante.

### Tasks Backend

Travaux nécessaires côté API, modèle métier, orchestration, sécurité, persistance, intégrations et jobs.

---

## 3. Principes de découpage

- On **réutilise le frontend existant** autant que possible.
- On évite de refaire les écrans déjà solides.
- On branche d’abord les parcours critiques.
- Chaque feature doit gérer :
- données réelles
- états `loading / error / empty / success`
- permissions
- consommation crédits si applicable
- traçabilité minimale

---

## EPIC-01 - Socle applicatif connecté

### FEAT-01.1 - Architecture data frontend

**Description**

Mettre en place la couche d’accès API et l’usage réel de `react-query`.

**Tasks Frontend**

- Créer une couche `services/api` centralisée.
- Créer un client HTTP partagé avec gestion base URL, auth et erreurs.
- Créer des hooks métier `useCurrentUser`, `useWorkspace`, `useProjects`, `useCredits`, etc.
- Définir une convention de query keys.
- Ajouter des composants d’état : skeleton, empty state, error state, retry state.
- Remplacer progressivement les données mockées par des hooks réels.

**Tasks Backend**

- Définir une convention d’API REST cohérente.
- Exposer un endpoint `healthcheck`.
- Documenter les schémas JSON attendus par le frontend.
- Standardiser les réponses d’erreur API.
- Ajouter pagination, filtres et tri sur les endpoints de listing.

### FEAT-01.2 - Routing applicatif métier

**Description**

Faire évoluer le routing plat vers un routing fondé sur de vraies ressources.

**Tasks Frontend**

- Introduire des routes métier de type `/projects/:projectId`, `/editor/:draftId`, `/library/:contentId`.
- Créer un layout authentifié partagé.
- Séparer routes publiques et routes protégées.
- Gérer les redirections selon auth / onboarding / rôles.

**Tasks Backend**

- Garantir des identifiants stables pour projets, drafts, outputs, templates.
- Exposer les endpoints de détail par ressource.
- Gérer les erreurs `404`, `403`, `409` de manière cohérente.

### FEAT-01.3 - Foundation UX applicative

**Description**

Uniformiser les comportements transverses de l’application.

**Tasks Frontend**

- Brancher la topbar aux données réelles utilisateur/workspace.
- Brancher sidebar, crédits et plan réels.
- Normaliser toasts et messages d’erreur.
- Ajouter des guards pour éviter l’accès aux pages non permises.

**Tasks Backend**

- Exposer un endpoint bootstrap/session pour charger utilisateur, workspace actif, plan et wallet.
- Exposer les permissions effectives du user dans le workspace courant.

---

## EPIC-02 - Authentification, session et contrôle d’accès

### FEAT-02.1 - Auth email/password

**Tasks Frontend**

- Brancher le formulaire de [`AuthPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AuthPage.tsx).
- Gérer validation, erreurs serveur et états de soumission.
- Stocker/rafraîchir l’état de session.
- Rediriger selon onboarding complété ou non.

**Tasks Backend**

- Créer endpoints signup/login/logout/me.
- Gérer hash de mot de passe.
- Gérer session/JWT selon stratégie retenue.
- Ajouter throttling sur login/signup.
- Tracer les événements d’auth importants.

### FEAT-02.2 - Reset password

**Tasks Frontend**

- Brancher le flow forgot password.
- Gérer succès, erreur, lien expiré, mot de passe invalide.

**Tasks Backend**

- Créer demande de reset.
- Générer token expirant.
- Créer endpoint de confirmation de reset.
- Tracer les demandes et rejets.

### FEAT-02.3 - Auth fédérée

**Tasks Frontend**

- Brancher boutons Google et éventuellement magic link/X login.
- Gérer redirection de retour et états d’échec.

**Tasks Backend**

- Ajouter Google OAuth.
- Ajouter magic link si retenu.
- Gérer liaison compte existant / nouveau compte.

### FEAT-02.4 - RBAC et protection des pages

**Tasks Frontend**

- Bloquer l’accès à `admin`, `workspace`, `billing` selon rôle.
- Masquer actions interdites dans l’UI.

**Tasks Backend**

- Implémenter les permissions par rôle.
- Ajouter contrôles d’accès sur les endpoints.
- Exposer les rôles effectifs au frontend.

---

## EPIC-03 - Onboarding éditorial et profil utilisateur

### FEAT-03.1 - Wizard d’onboarding connecté

**Tasks Frontend**

- Brancher chaque étape de [`OnboardingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/OnboardingPage.tsx).
- Sauvegarder l’état intermédiaire.
- Permettre reprise du wizard.
- Ajouter validation des champs principaux.

**Tasks Backend**

- Créer le modèle de préférences initiales.
- Créer endpoints lecture/écriture onboarding.
- Marquer l’onboarding comme terminé.

### FEAT-03.2 - Préférences éditoriales persistées

**Tasks Frontend**

- Réutiliser les préférences dans settings et génération.
- Préremplir certains champs dans création/génération.

**Tasks Backend**

- Stocker tonalité, audience, objectifs, formats préférés, CTA favoris.
- Exposer ces préférences dans `me/settings`.

---

## EPIC-04 - Workspaces, membres, rôles et projets

### FEAT-04.1 - Workspace actif

**Tasks Frontend**

- Ajouter état de workspace actif.
- Brancher données réelles dans sidebar, dashboard, crédits, billing.
- Gérer changement de workspace.

**Tasks Backend**

- Créer modèles workspace et membership.
- Créer endpoint listing/select workspace.
- Isoler toutes les données par workspace.

### FEAT-04.2 - Membres et invitations

**Tasks Frontend**

- Brancher [`WorkspacePage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/WorkspacePage.tsx).
- Gérer invitation, liste membres, changement de rôle, suppression.
- Gérer états pending/accepted/revoked.

**Tasks Backend**

- Créer modèle d’invitation.
- Créer endpoints invite/list/update-role/remove-member.
- Ajouter audit des changements de membership.

### FEAT-04.3 - Projets éditoriaux

**Tasks Frontend**

- Brancher création projet depuis [`NewProjectPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/NewProjectPage.tsx).
- Ajouter page détail projet.
- Ajouter listing projets sur dashboard et bibliothèque.

**Tasks Backend**

- Créer modèle project.
- Créer endpoints create/list/retrieve/update/archive.
- Ajouter métadonnées : sujet, campagne, statut, owner.

---

## EPIC-05 - Ingestion de contenu source et création de projet

### FEAT-05.1 - Sujet / idée simple

**Tasks Frontend**

- Brancher mode texte simple de `NewProjectPage`.
- Gérer création de source et lancement de génération.

**Tasks Backend**

- Créer modèle source.
- Créer endpoint de création source texte.
- Normaliser et stocker l’entrée.

### FEAT-05.2 - Texte long / Markdown

**Tasks Frontend**

- Gérer import texte et Markdown.
- Afficher aperçu source importée.

**Tasks Backend**

- Parser et nettoyer Markdown.
- Stocker contenu brut et normalisé.

### FEAT-05.3 - PDF / document

**Tasks Frontend**

- Gérer upload fichier.
- Afficher statut d’analyse.

**Tasks Backend**

- Stocker le fichier.
- Extraire le texte.
- Lancer tâche asynchrone d’analyse.
- Générer points clés initiaux.

### FEAT-05.4 - URL / lien

**Tasks Frontend**

- Gérer formulaire URL.
- Afficher réussite/échec extraction.

**Tasks Backend**

- Récupérer contenu principal.
- Nettoyer HTML.
- Gérer erreurs de récupération.

### FEAT-05.5 - Thread existant / transcription

**Tasks Frontend**

- Brancher modes thread existant et transcription.
- Afficher la structure détectée.

**Tasks Backend**

- Parser thread texte en posts.
- Structurer transcription en sections.
- Générer un résumé source exploitable.

---

## EPIC-06 - Génération de thread

### FEAT-06.1 - Paramétrage de génération

**Tasks Frontend**

- Brancher champs de [`ThreadGeneratorPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/ThreadGeneratorPage.tsx).
- Ajouter valeurs par défaut issues des préférences.
- Gérer validation avant soumission.

**Tasks Backend**

- Créer payload standard de génération.
- Valider les paramètres reçus.
- Traduire paramètres vers couche LLM.

### FEAT-06.2 - Job de génération asynchrone

**Tasks Frontend**

- Afficher état de génération.
- Polling ou refetch du résultat.
- Gérer succès, erreur, annulation, retry.

**Tasks Backend**

- Créer endpoint `start generation`.
- Lancer job Celery.
- Stocker draft/output généré.
- Exposer endpoint de statut de job.

### FEAT-06.3 - Variantes de thread

**Tasks Frontend**

- Brancher variantes A/B, version courte/longue, etc.
- Permettre comparaison rapide des variantes.

**Tasks Backend**

- Générer plusieurs variantes selon paramètres.
- Stocker chaque variante comme ressource distincte.
- Lier les variantes à la même source.

### FEAT-06.4 - Coût et crédits

**Tasks Frontend**

- Afficher coût estimé puis coût réel.
- Bloquer le lancement si crédits insuffisants.

**Tasks Backend**

- Calculer coût estimé.
- Réserver/débiter les crédits.
- Tracer l’opération dans le ledger.

---

## EPIC-07 - Editeur avancé, versioning et itérations IA

### FEAT-07.1 - Editeur connecté à un draft réel

**Tasks Frontend**

- Faire évoluer `/editor` vers `/editor/:draftId`.
- Charger un draft réel.
- Gérer autosave ou save manuel.

**Tasks Backend**

- Exposer endpoint retrieve/update draft.
- Gérer verrouillage optimiste si nécessaire.

### FEAT-07.2 - Versioning

**Tasks Frontend**

- Brancher historique et restauration dans [`EditorPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/EditorPage.tsx).
- Afficher version active et comparaison.

**Tasks Backend**

- Créer modèle draft_version.
- Sauvegarder une version à chaque changement majeur.
- Exposer listing/restore versions.

### FEAT-07.3 - Régénération ciblée

**Tasks Frontend**

- Permettre sélection d’un bloc/post.
- Lancer action “améliorer”, “simplifier”, “plus humain”, etc.
- Gérer accept/reject suggestion.

**Tasks Backend**

- Exposer endpoint de régénération partielle.
- Respecter sections figées.
- Stocker suggestion et nouvelle version.

### FEAT-07.4 - Diff et comparaison

**Tasks Frontend**

- Afficher diff visuel entre deux versions.
- Afficher version courante vs suggestion.

**Tasks Backend**

- Exposer les versions comparables.
- Ajouter métadonnées de provenance de version.

---

## EPIC-08 - Repurposing pédagogique multi-format

### FEAT-08.1 - Fiche PDF

**Tasks Frontend**

- Brancher génération depuis `RepurposingPage` et `PdfGeneratorPage`.
- Afficher état de génération et export.

**Tasks Backend**

- Créer job de génération fiche.
- Produire contenu structuré.
- Préparer rendu exportable.

### FEAT-08.2 - Quiz pédagogique

**Tasks Frontend**

- Brancher [`QuizGeneratorPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/QuizGeneratorPage.tsx).
- Afficher questions, réponses, corrections.

**Tasks Backend**

- Générer quiz à partir de la source/draft.
- Stocker questions/options/explications.

### FEAT-08.3 - Résumé premium, email, FAQ

**Tasks Frontend**

- Brancher les cartes correspondantes dans `RepurposingPage`.
- Ajouter preview par format.

**Tasks Backend**

- Créer pipelines de génération par format.
- Stocker chaque output avec son type.

### FEAT-08.4 - Plan mini-cours, carrousel, bundle

**Tasks Frontend**

- Permettre batch generation multi-format.
- Afficher bundle généré et coûts agrégés.

**Tasks Backend**

- Gérer jobs batch.
- Produire plusieurs outputs dérivés.
- Relier les outputs au même contenu source.

---

## EPIC-09 - Templates, profils de voix et personnalisation éditoriale

### FEAT-09.1 - Bibliothèque de templates réelle

**Tasks Frontend**

- Brancher [`TemplatesPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/TemplatesPage.tsx).
- Rendre les tabs réellement filtrantes.
- Ajouter aperçu réel d’un template.

**Tasks Backend**

- Créer modèle template.
- Exposer templates système et templates custom.
- Filtrer par catégorie, plan, visibilité.

### FEAT-09.2 - Duplication et personnalisation

**Tasks Frontend**

- Ajouter action “dupliquer / éditer template”.
- Gérer templates workspace.

**Tasks Backend**

- Créer duplication template.
- Gérer ownership user/workspace.

### FEAT-09.3 - Profils de voix

**Tasks Frontend**

- Ajouter UI de profils de voix dans settings ou section dédiée.
- Permettre sélection du profil lors de la génération.

**Tasks Backend**

- Créer modèle voice_profile.
- Stocker préférences de style, expressions, CTA, exclusions.
- Injecter le profil dans les pipelines de génération.

---

## EPIC-10 - Bibliothèque de contenus et filiation

### FEAT-10.1 - Liste réelle des contenus

**Tasks Frontend**

- Remplacer `contentItems` mockés dans [`LibraryPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/LibraryPage.tsx).
- Gérer pagination, loading, empty state.

**Tasks Backend**

- Exposer listing contenus avec pagination.
- Retourner type, statut, date, tags, métriques de base.

### FEAT-10.2 - Recherche, filtres et tri

**Tasks Frontend**

- Brancher recherche, filtres, vue grille/liste, tri.
- Synchroniser l’état des filtres avec l’URL si utile.

**Tasks Backend**

- Ajouter recherche et filtres serveur.
- Ajouter tri par date, statut, format, performance.

### FEAT-10.3 - Filiation source -> dérivés

**Tasks Frontend**

- Ajouter vue relationnelle depuis un contenu.
- Afficher outputs dérivés.

**Tasks Backend**

- Exposer relations source/drafts/outputs/exports.
- Garantir la traçabilité des dérivés.

---

## EPIC-11 - Exports et génération de documents

### FEAT-11.1 - Export texte / Markdown

**Tasks Frontend**

- Ajouter actions export/copie propres.
- Gérer feedback succès/erreur.

**Tasks Backend**

- Générer payload exportable standardisé.
- Journaliser l’export.

### FEAT-11.2 - Export PDF

**Tasks Frontend**

- Afficher statut “en cours / prêt”.
- Fournir téléchargement du fichier.

**Tasks Backend**

- Générer HTML puis PDF.
- Stocker le fichier généré.
- Créer ressource export consultable.

### FEAT-11.3 - Bundles d’exports

**Tasks Frontend**

- Permettre téléchargement groupé.
- Afficher la composition du bundle.

**Tasks Backend**

- Assembler plusieurs exports.
- Produire archive ou bundle logique.

---

## EPIC-12 - Publication et scheduling

### FEAT-12.1 - Publication assistée

**Tasks Frontend**

- Brancher CTA de publication dans éditeur et publishing.
- Ajouter prévisualisation finale.

**Tasks Backend**

- Créer enregistrement de tentative de publication.
- Gérer publication simple ou thread.

### FEAT-12.2 - Scheduling

**Tasks Frontend**

- Brancher choix date/heure.
- Afficher file de contenus planifiés.

**Tasks Backend**

- Créer modèle scheduled_publication.
- Planifier jobs Celery.
- Mettre à jour états scheduled/published/failed.

### FEAT-12.3 - Historique de publication

**Tasks Frontend**

- Brancher historique affiché dans [`PublishingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/PublishingPage.tsx).

**Tasks Backend**

- Exposer listing historique de publication.
- Conserver IDs externes, timestamps, statuts et erreurs.

---

## EPIC-13 - Intégration X

### FEAT-13.1 - Connexion OAuth X

**Tasks Frontend**

- Gérer état connecté / non connecté.
- Brancher bouton “Connecter X”.
- Gérer retour OAuth et message utilisateur.

**Tasks Backend**

- Implémenter endpoints connect/callback/status/disconnect.
- Gérer state, PKCE, échange de token.
- Stocker tokens chiffrés.

### FEAT-13.2 - Sync compte et scopes

**Tasks Frontend**

- Afficher vraies permissions accordées.
- Afficher vrai statut de token et dernière sync.

**Tasks Backend**

- Exposer scopes, expiration, username, user_id, last_sync.
- Ajouter refresh token si activé.

### FEAT-13.3 - Publication X

**Tasks Frontend**

- Gérer succès/échec de publication depuis éditeur/publishing.

**Tasks Backend**

- Publier un post simple.
- Publier un thread chaîné.
- Gérer reprises, erreurs et journalisation.

---

## EPIC-14 - Crédits, quotas et transparence de consommation

### FEAT-14.1 - Wallet réel

**Tasks Frontend**

- Brancher la page [`CreditsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/CreditsPage.tsx).
- Afficher solde réel dans dashboard et sidebar.

**Tasks Backend**

- Créer wallet par workspace.
- Calculer solde.
- Exposer solde courant et cycle.

### FEAT-14.2 - Ledger et historique

**Tasks Frontend**

- Afficher historique réel des consommations.
- Ajouter filtres réels par type d’action.

**Tasks Backend**

- Créer ledger des mouvements.
- Ajouter types : debit, credit, bonus, refund, expiry.
- Exposer listing filtrable.

### FEAT-14.3 - Quotas et garde-fous

**Tasks Frontend**

- Afficher messages de limite atteinte.
- Bloquer ou désactiver actions selon quota.

**Tasks Backend**

- Vérifier quotas horaires/journaliers/mensuels.
- Bloquer ou dégrader l’action selon règles.

---

## EPIC-15 - Billing, plans et entitlements

### FEAT-15.1 - Plans et droits produit

**Tasks Frontend**

- Brancher affichage plan courant, limitations et CTA d’upgrade dans [`BillingPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/BillingPage.tsx).

**Tasks Backend**

- Créer modèles `plan`, `plan_feature`, `entitlement`.
- Calculer droits effectifs par workspace.

### FEAT-15.2 - Checkout et abonnement

**Tasks Frontend**

- Brancher boutons de souscription/upgrade.
- Gérer retour de checkout.

**Tasks Backend**

- Intégrer Lemon Squeezy.
- Créer checkout.
- Lier customer interne et abonnement externe.

### FEAT-15.3 - Webhooks billing

**Tasks Frontend**

- Recharger correctement l’état après changement de plan.

**Tasks Backend**

- Vérifier signature webhook.
- Gérer idempotence.
- Mettre à jour abonnement, cycle et crédits.

### FEAT-15.4 - Packs de crédits et coupon

**Tasks Frontend**

- Brancher achat de packs et application de coupon.

**Tasks Backend**

- Ajouter support packs de crédits.
- Répercuter le mouvement dans le wallet.

---

## EPIC-16 - Analytics produit et analytics diffusion

### FEAT-16.1 - Événements produit

**Tasks Frontend**

- Envoyer événements utiles de navigation et d’usage si requis.
- Afficher analytics réelles dans dashboard et analytics.

**Tasks Backend**

- Créer table events.
- Tracer génération, export, publication, échec, coût, usage.

### FEAT-16.2 - Analytics internes

**Tasks Frontend**

- Remplacer KPIs mockés dans [`Dashboard.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/Dashboard.tsx) et [`AnalyticsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AnalyticsPage.tsx).
- Brancher période et filtres.

**Tasks Backend**

- Calculer contenus créés, formats utilisés, coûts, temps gagné, exports.
- Exposer agrégats par période.

### FEAT-16.3 - Analytics X connectées

**Tasks Frontend**

- Afficher métriques de contenu publié.
- Afficher date de dernière synchronisation.

**Tasks Backend**

- Synchroniser métriques disponibles via X.
- Lier métriques aux contenus internes.

---

## EPIC-17 - Paramètres, préférences et notifications

### FEAT-17.1 - Profil et sécurité

**Tasks Frontend**

- Brancher onglets profil/sécurité dans [`SettingsPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/SettingsPage.tsx).
- Gérer validation et retours utilisateur.

**Tasks Backend**

- Exposer endpoints update profile / change password.
- Gérer journal de sécurité minimal.

### FEAT-17.2 - Préférences IA

**Tasks Frontend**

- Sauvegarder les defaults de ton, format, longueur et CTA.

**Tasks Backend**

- Stocker préférences de génération.
- Les réinjecter dans les endpoints de création.

### FEAT-17.3 - Notifications

**Tasks Frontend**

- Brancher toggles de notifications.
- Brancher page `NotificationsPage`.

**Tasks Backend**

- Stocker préférences de notifications.
- Créer modèle notification utilisateur.
- Créer feed des événements visibles.

---

## EPIC-18 - Administration et back-office

### FEAT-18.1 - Vue utilisateurs/workspaces

**Tasks Frontend**

- Brancher table utilisateurs dans [`AdminPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/AdminPage.tsx).
- Ajouter navigation vers détail admin d’un user/workspace.

**Tasks Backend**

- Exposer endpoints admin sécurisés.
- Ajouter filtres par plan, statut, consommation.

### FEAT-18.2 - Actions admin

**Tasks Frontend**

- Ajouter actions : suspendre, créditer, modifier plan, voir historique.

**Tasks Backend**

- Implémenter actions admin auditables.
- Appliquer contrôles forts de permission.

### FEAT-18.3 - Pilotage produit

**Tasks Frontend**

- Ajouter vues feature flags, coûts, consommation provider, intégrations.

**Tasks Backend**

- Exposer métriques d’exploitation.
- Gérer flags et paramètres globaux.

---

## EPIC-19 - Support et aide produit

### FEAT-19.1 - Centre d’aide

**Tasks Frontend**

- Brancher contenu réel de [`SupportPage.tsx`](/mnt/c/Users/jean/Documents/2026/Thread/frontend/src/pages/SupportPage.tsx).
- Ajouter recherche d’aide réelle si retenue.

**Tasks Backend**

- Exposer base d’articles ou config de centre d’aide.

### FEAT-19.2 - Contact support

**Tasks Frontend**

- Ajouter formulaire/contact support branché.

**Tasks Backend**

- Créer endpoint support request.
- Journaliser les demandes.

### FEAT-19.3 - Aide contextuelle

**Tasks Frontend**

- Ajouter liens d’aide contextuelle sur X, crédits, génération, billing.

**Tasks Backend**

- Exposer contenu d’aide contextualisé si nécessaire.

---

## EPIC-20 - Qualité, validation technique et hardening frontend

### FEAT-20.1 - Mise en route reproductible

**Tasks Frontend**

- Vérifier installation locale.
- Valider `npm install`, `npm run build`, `npm test`.
- Corriger les problèmes de configuration éventuels.

**Tasks Backend**

- Aucun backend métier direct, sauf documentation d’intégration API si nécessaire.

### FEAT-20.2 - Nettoyage et rationalisation

**Tasks Frontend**

- Supprimer ou intégrer les reliquats non utilisés.
- Nettoyer routes orphelines comme `Index.tsx` si inutile.
- Réduire la duplication de données mockées.

**Tasks Backend**

- N/A direct.

### FEAT-20.3 - Tests utiles

**Tasks Frontend**

- Ajouter tests sur routing protégé, auth, formulaires critiques, composants branchés.

**Tasks Backend**

- Ajouter tests API correspondants sur auth, projets, génération, crédits, billing, X.

### FEAT-20.4 - Accessibilité et responsive réel

**Tasks Frontend**

- Vérifier mobile/tablette/desktop sur pages critiques.
- Corriger focus, labels, contrastes et navigation clavier.

**Tasks Backend**

- N/A direct.

---

## 4. Ordre d’exécution recommandé

### Lot 1 - Rendre l’application branchable

- EPIC-01
- EPIC-02
- EPIC-03
- EPIC-20

### Lot 2 - Activer le cœur métier

- EPIC-04
- EPIC-05
- EPIC-06
- EPIC-07

### Lot 3 - Activer la différenciation

- EPIC-08
- EPIC-09
- EPIC-10
- EPIC-11

### Lot 4 - Monétisation et distribution

- EPIC-12
- EPIC-13
- EPIC-14
- EPIC-15

### Lot 5 - Industrialisation produit

- EPIC-16
- EPIC-17
- EPIC-18
- EPIC-19

---

## 5. Résultat attendu de ce document

À partir de ce document, on peut désormais travailler à trois niveaux :

- **niveau produit** : epic et feature ;
- **niveau delivery** : tasks frontend/backend ;
- **niveau exécution** : tickets, sprints, ownership.

Le point important est que le frontend existant n’est pas à jeter. Il constitue déjà la majeure partie du travail de clarification UX. Le rôle du backend et du branchement frontend est maintenant de donner une réalité métier, sécurisée et monétisable, à cette base.
