# User Stories - ScribeThread AI

## 1. Objectif

Ce document transforme le backlog fonctionnel en **user stories produit** prêtes à être reprises dans un outil de gestion de projet.

Format utilisé :

> En tant que `<persona>`, je veux `<besoin>` afin de `<valeur métier>`.

Chaque story inclut des critères d’acceptation synthétiques.

## 2. Personas

- **Créateur éducatif** : utilisateur principal qui transforme ses idées en contenus pédagogiques et marketing.
- **Coach / consultant** : utilisateur qui veut produire du contenu d’acquisition et de conversion.
- **Formateur / auteur** : utilisateur qui veut transformer un contenu en actifs pédagogiques.
- **Éditeur** : membre d’équipe qui prépare, améliore et organise les contenus.
- **Reviewer** : membre qui relit et valide.
- **Owner / Admin workspace** : responsable d’équipe, d’accès et de consommation.
- **Billing manager** : responsable des plans, paiements et crédits.
- **Admin plateforme** : administrateur interne du produit.

---

## 3. Authentification, compte et onboarding

### US-001 - Création de compte

En tant que **créateur éducatif**, je veux **créer un compte avec mon email et un mot de passe** afin de **commencer à utiliser la plateforme**.

Critères d’acceptation :

- Je peux soumettre un formulaire d’inscription valide.
- Mon compte est créé et je suis connecté ou invité à confirmer mon email.
- Les messages d’erreur sont clairs si les données sont invalides.

### US-002 - Connexion sécurisée

En tant que **utilisateur**, je veux **me connecter à mon compte** afin de **retrouver mon espace de travail et mes contenus**.

Critères d’acceptation :

- Je peux me connecter avec des identifiants valides.
- Je reçois un message explicite si la connexion échoue.
- Ma session est reconnue sur les pages protégées.

### US-003 - Réinitialisation du mot de passe

En tant que **utilisateur**, je veux **réinitialiser mon mot de passe** afin de **récupérer l’accès à mon compte**.

Critères d’acceptation :

- Je peux demander un lien de réinitialisation.
- Le lien expire après un délai défini.
- Je peux définir un nouveau mot de passe et me reconnecter.

### US-004 - Connexion par magic link

En tant que **utilisateur**, je veux **me connecter via un lien magique** afin de **accéder rapidement à mon compte sans mot de passe**.

Critères d’acceptation :

- Je peux demander un magic link par email.
- Le lien fonctionne une seule fois.
- Le lien expiré ou invalide est refusé proprement.

### US-005 - Connexion Google

En tant que **utilisateur**, je veux **me connecter avec Google** afin de **réduire la friction d’accès**.

Critères d’acceptation :

- Je peux initier la connexion Google.
- Mon compte est créé ou relié automatiquement.
- Je reviens dans l’application avec un état de connexion cohérent.

### US-006 - Gestion du profil

En tant que **utilisateur**, je veux **gérer mon profil** afin de **personnaliser mon expérience**.

Critères d’acceptation :

- Je peux modifier mon nom, avatar, langue et fuseau horaire.
- Les modifications sont sauvegardées.
- Mon profil mis à jour est utilisé dans l’interface.

### US-007 - Onboarding éditorial

En tant que **créateur éducatif**, je veux **renseigner mes sujets, ma tonalité, mon audience et mes objectifs** afin de **recevoir des générations adaptées à mon contexte**.

Critères d’acceptation :

- Je peux compléter un onboarding en plusieurs étapes.
- Je peux interrompre puis reprendre plus tard.
- Les réponses influencent les paramètres de génération.

### US-008 - Préférences éditoriales

En tant que **créateur éducatif**, je veux **définir mes CTA favoris, mon niveau de technicité et mes contraintes éditoriales** afin de **produire du contenu plus cohérent avec ma marque**.

Critères d’acceptation :

- Je peux enregistrer ces préférences.
- Je peux les modifier depuis les réglages.
- Elles sont réutilisées dans les prompts et templates.

---

## 4. Workspaces, membres et projets

### US-009 - Création d’un workspace

En tant que **nouvel utilisateur**, je veux **disposer d’un workspace personnel** afin de **organiser mes contenus dans un espace dédié**.

Critères d’acceptation :

- Un workspace personnel existe à la création du compte.
- Je peux le renommer.
- Les contenus créés y sont rattachés.

### US-010 - Gestion des membres

En tant que **owner de workspace**, je veux **inviter des membres dans mon espace** afin de **travailler en équipe**.

Critères d’acceptation :

- Je peux envoyer une invitation à un membre.
- Le membre rejoint le bon workspace.
- L’invitation garde une trace de son statut.

### US-011 - Attribution des rôles

En tant que **owner de workspace**, je veux **attribuer des rôles aux membres** afin de **contrôler les permissions de chacun**.

Critères d’acceptation :

- Je peux attribuer les rôles owner, admin, editor, viewer et billing manager.
- Les permissions changent selon le rôle.
- Les actions non autorisées sont bloquées.

### US-012 - Création d’un projet éditorial

En tant que **créateur éducatif**, je veux **créer un projet** afin de **regrouper sources, brouillons, outputs et exports liés à un même sujet ou une campagne**.

Critères d’acceptation :

- Je peux créer un projet avec un nom et un thème.
- Le projet apparaît dans la liste du workspace.
- Je peux l’ouvrir et y ajouter des contenus.

### US-013 - Organisation des projets

En tant que **créateur éducatif**, je veux **archiver, filtrer et retrouver mes projets** afin de **garder un espace de travail propre et navigable**.

Critères d’acceptation :

- Je peux filtrer les projets par statut ou date.
- Je peux archiver un projet.
- Les projets archivés restent consultables.

---

## 5. Ingestion de contenu source

### US-014 - Création depuis un sujet simple

En tant que **créateur éducatif**, je veux **partir d’un simple sujet ou angle** afin de **générer rapidement un premier contenu**.

Critères d’acceptation :

- Je peux saisir un sujet libre.
- La plateforme l’enregistre comme source.
- Je peux lancer une génération à partir de cette source.

### US-015 - Import d’un texte long

En tant que **créateur éducatif**, je veux **coller un texte long ou une note Markdown** afin de **le transformer en plusieurs contenus plus courts et plus utiles**.

Critères d’acceptation :

- Je peux importer du texte brut ou Markdown.
- Le contenu est nettoyé et stocké.
- Je peux lancer des transformations depuis cette source.

### US-016 - Import PDF

En tant que **formateur**, je veux **importer un PDF** afin de **en extraire les points clés puis produire un thread, une fiche ou un quiz**.

Critères d’acceptation :

- Je peux téléverser un fichier PDF.
- Le texte principal est extrait.
- Les points clés sont générés et modifiables.

### US-017 - Import d’un thread existant

En tant que **créateur éducatif**, je veux **coller un thread déjà publié** afin de **le réécrire, l’enrichir ou le repurposer**.

Critères d’acceptation :

- Le thread est découpé en posts.
- La structure du fil est conservée.
- Je peux lancer une version enrichie ou dérivée.

### US-018 - Import par URL

En tant que **créateur éducatif**, je veux **fournir le lien d’un article** afin de **l’utiliser comme base de création**.

Critères d’acceptation :

- Je peux coller une URL.
- Le contenu principal est récupéré quand c’est possible.
- Les erreurs d’extraction sont expliquées clairement.

### US-019 - Import d’une transcription

En tant que **coach**, je veux **importer une transcription de note vocale ou vidéo** afin de **la transformer en contenu publiable**.

Critères d’acceptation :

- Je peux coller une transcription textuelle.
- Le texte est structuré en sections exploitables.
- Les idées clés sont détectées.

---

## 6. Idéation et génération de contenu

### US-020 - Génération d’idées

En tant que **créateur éducatif**, je veux **générer des idées de threads** afin de **ne pas partir d’une page blanche**.

Critères d’acceptation :

- Je peux demander plusieurs idées sur un sujet.
- Chaque idée peut être sauvegardée.
- Je peux transformer une idée en projet ou en draft.

### US-021 - Génération de hooks et angles

En tant que **créateur éducatif**, je veux **obtenir des hooks, angles et contre-angles** afin de **choisir la meilleure entrée narrative**.

Critères d’acceptation :

- Je peux sélectionner un mode hook ou angle.
- Les propositions sont différenciées.
- Je peux en choisir une pour lancer la suite.

### US-022 - Variantes par niveau

En tant que **créateur éducatif**, je veux **demander des variantes débutant, intermédiaire ou avancé** afin de **m’adapter à mon audience**.

Critères d’acceptation :

- Je peux choisir le niveau cible.
- Les sorties changent réellement selon le niveau.
- Le niveau choisi est visible dans le draft généré.

### US-023 - Génération d’un thread complet

En tant que **créateur éducatif**, je veux **générer un thread complet à partir d’une source** afin de **obtenir un contenu publiable rapidement**.

Critères d’acceptation :

- Je peux lancer la génération depuis une source.
- Le système m’indique l’état de progression.
- Le thread généré est sauvegardé dans le projet.

### US-024 - Contrôle des paramètres de génération

En tant que **créateur éducatif**, je veux **régler le ton, la longueur, le niveau technique, le nombre de posts et la présence de CTA** afin de **contrôler précisément le résultat**.

Critères d’acceptation :

- Je peux définir ces paramètres avant la génération.
- Les paramètres sont réutilisables si je relance une variante.
- Le résultat reflète les réglages choisis.

### US-025 - Génération de variantes de thread

En tant que **créateur éducatif**, je veux **obtenir plusieurs variantes d’un même thread** afin de **choisir la version la plus adaptée à mon objectif**.

Critères d’acceptation :

- Je peux demander une version courte, longue, humanisée, authoritative, virale ou teaching-first.
- Les variantes sont comparables.
- Chaque variante est sauvegardée séparément.

### US-026 - Régénération partielle

En tant que **créateur éducatif**, je veux **régénérer uniquement un hook, une transition, une conclusion ou un post précis** afin de **améliorer un draft sans repartir de zéro**.

Critères d’acceptation :

- Je peux cibler une partie du contenu.
- Le reste du contenu n’est pas écrasé.
- Une nouvelle version est enregistrée.

---

## 7. Profils de voix et mémoire éditoriale

### US-027 - Création d’un profil de voix

En tant que **créateur éducatif**, je veux **créer plusieurs profils de voix** afin de **adapter mon style à différents contextes ou offres**.

Critères d’acceptation :

- Je peux créer, renommer et supprimer un profil de voix.
- Je peux le sélectionner au moment de générer.
- Le profil est persistant.

### US-028 - Paramétrage de la mémoire éditoriale

En tant que **créateur éducatif**, je veux **définir mes tournures préférées, mes expressions à éviter et mes structures favorites** afin de **garder une voix reconnaissable**.

Critères d’acceptation :

- Je peux enregistrer ces éléments dans un profil.
- Les éléments interdits sont évités dans les générations.
- Les CTA habituels peuvent être attachés au profil.

### US-029 - Génération alignée sur la voix

En tant que **créateur éducatif**, je veux **générer du contenu aligné sur mon profil de voix** afin de **éviter les sorties génériques**.

Critères d’acceptation :

- Le profil de voix influence clairement le rendu.
- Je peux comparer deux résultats produits avec deux voix différentes.
- Les paramètres de voix sont visibles dans le contexte de génération.

### US-030 - Import d’exemples pour calibrer la voix

En tant que **créateur éducatif**, je veux **importer mes anciens contenus** afin de **aider la plateforme à mieux comprendre mon style**.

Critères d’acceptation :

- Je peux attacher des exemples à un profil de voix.
- Les exemples sont stockés et consultables.
- Les futures générations peuvent utiliser ce corpus comme référence.

---

## 8. Enrichissement pédagogique

### US-031 - Fiche de synthèse

En tant que **formateur**, je veux **générer une fiche de synthèse** afin de **résumer clairement les points essentiels d’un sujet**.

Critères d’acceptation :

- Je peux générer une fiche depuis une source ou un thread.
- La fiche possède une structure lisible.
- Je peux l’éditer puis l’exporter.

### US-032 - Résumé ultra-court

En tant que **créateur éducatif**, je veux **produire un résumé ultra-court** afin de **réutiliser rapidement une idée sur d’autres formats**.

Critères d’acceptation :

- Le résumé peut être généré en une action.
- Il est distinct de la fiche complète.
- Il peut être copié ou exporté.

### US-033 - Glossaire et définitions simplifiées

En tant que **formateur**, je veux **générer un glossaire et des définitions simplifiées** afin de **rendre un sujet plus accessible**.

Critères d’acceptation :

- Les concepts clés sont identifiés.
- Chaque définition est modifiable.
- Le glossaire peut être exporté avec d’autres actifs.

### US-034 - Analogies pédagogiques

En tant que **créateur éducatif**, je veux **obtenir des analogies pédagogiques** afin de **mieux faire comprendre des notions complexes**.

Critères d’acceptation :

- Je peux demander plusieurs analogies.
- Elles sont présentées séparément du texte principal.
- Je peux en insérer une dans un draft.

### US-035 - Quiz pédagogique

En tant que **formateur**, je veux **générer un mini-quiz avec réponses expliquées** afin de **transformer un contenu passif en outil d’apprentissage actif**.

Critères d’acceptation :

- Le quiz contient questions, choix et bonne réponse.
- Une explication accompagne chaque réponse.
- Le quiz peut être exporté ou réutilisé.

### US-036 - Erreurs fréquentes et points à retenir

En tant que **formateur**, je veux **générer des erreurs fréquentes et des points à retenir** afin de **renforcer la valeur pédagogique du contenu**.

Critères d’acceptation :

- Les deux sections sont distinctes.
- Elles peuvent être éditées.
- Elles peuvent être intégrées à une fiche ou un PDF.

### US-037 - Découpage en séquence d’apprentissage

En tant que **formateur**, je veux **transformer un sujet en étapes ou modules d’apprentissage** afin de **construire une mini-formation**.

Critères d’acceptation :

- Le plan est découpé en sections logiques.
- La progression peut être débutante à avancée.
- Le plan reste lié à la source initiale.

---

## 9. Repurposing multi-format

### US-038 - Post court

En tant que **créateur éducatif**, je veux **transformer une source en post court** afin de **multiplier les formats sans réécrire à la main**.

Critères d’acceptation :

- Je peux générer un post court depuis une source ou un thread.
- Le résultat suit un format spécifique.
- Il est sauvegardé comme output distinct.

### US-039 - Note pédagogique

En tant que **créateur éducatif**, je veux **générer une note pédagogique** afin de **créer un actif de valeur plus structuré qu’un post social**.

Critères d’acceptation :

- La note suit un template dédié.
- Elle peut être éditée et exportée.
- Elle reste reliée au contenu source.

### US-040 - Email court

En tant que **coach ou consultant**, je veux **transformer une idée en email court** afin de **nourrir ma relation audience hors X**.

Critères d’acceptation :

- Le ton de l’email peut être paramétré.
- Le CTA est personnalisable.
- L’email est exportable.

### US-041 - Lead magnet

En tant que **coach ou consultant**, je veux **générer un lead magnet à partir d’un contenu** afin de **monétiser ou capter des leads plus efficacement**.

Critères d’acceptation :

- Le lead magnet possède une structure distincte.
- Il peut être combiné à un PDF.
- Il peut être intégré à un bundle de campagne.

### US-042 - FAQ et page de vente courte

En tant que **créateur éducatif**, je veux **transformer un sujet en FAQ ou page de vente courte** afin de **préparer des assets de conversion**.

Critères d’acceptation :

- Je peux choisir le format FAQ ou page courte.
- Les objections ou bénéfices sont structurés.
- Le résultat peut être édité puis exporté.

### US-043 - Script vidéo court

En tant que **créateur éducatif**, je veux **générer un script vidéo court** afin de **réutiliser mes idées sur un autre canal**.

Critères d’acceptation :

- Le script a une structure adaptée au format vidéo.
- Il peut être généré depuis un thread ou une source.
- Il reste modifiable.

### US-044 - Bundle de campagne

En tant que **créateur éducatif**, je veux **générer un bundle de diffusion regroupant thread, email, PDF et CTA** afin de **produire une campagne cohérente en une seule opération**.

Critères d’acceptation :

- Je peux lancer la génération d’un bundle.
- Les actifs créés sont reliés entre eux.
- Je peux exporter le bundle.

---

## 10. Templates et réutilisation

### US-045 - Sélection d’un template

En tant que **créateur éducatif**, je veux **choisir un template de contenu** afin de **appliquer rapidement une structure éprouvée**.

Critères d’acceptation :

- Je peux parcourir la bibliothèque de templates.
- Les templates sont classés par type de contenu.
- Le template choisi influence le résultat généré.

### US-046 - Duplication d’un template

En tant que **créateur éducatif**, je veux **cloner un template système** afin de **le personnaliser à ma méthode**.

Critères d’acceptation :

- Je peux dupliquer un template existant.
- Ma copie devient modifiable.
- Le template source reste intact.

### US-047 - Templates au niveau workspace

En tant que **owner de workspace**, je veux **partager des templates personnalisés avec mon équipe** afin de **standardiser la production**.

Critères d’acceptation :

- Un template peut être visible par tout le workspace.
- Les membres autorisés peuvent l’utiliser.
- Les droits d’édition sont respectés.

---

## 11. Éditeur, versions et comparaison

### US-048 - Édition manuelle d’un contenu

En tant que **créateur éducatif**, je veux **modifier manuellement un contenu généré** afin de **le finaliser selon mon jugement**.

Critères d’acceptation :

- Je peux éditer le texte directement.
- Les modifications sont sauvegardées.
- Le contenu reste associé au bon projet.

### US-049 - Historique de versions

En tant que **créateur éducatif**, je veux **consulter les versions précédentes d’un contenu** afin de **revenir à une meilleure version si nécessaire**.

Critères d’acceptation :

- Chaque version possède un horodatage.
- Je peux voir la liste des versions.
- Je peux restaurer une version antérieure.

### US-050 - Diff entre versions

En tant que **créateur éducatif**, je veux **comparer deux versions d’un contenu** afin de **comprendre ce qui a changé**.

Critères d’acceptation :

- Les ajouts et suppressions sont visibles.
- Je peux choisir les versions à comparer.
- Le diff reste lisible sur les threads.

### US-051 - Suggestions IA ciblées

En tant que **créateur éducatif**, je veux **sélectionner une zone et demander une amélioration ciblée** afin de **itérer plus finement**.

Critères d’acceptation :

- Je peux sélectionner un passage.
- La suggestion porte sur la zone choisie.
- Je peux accepter ou rejeter la proposition.

### US-052 - Verrouillage de blocs

En tant que **créateur éducatif**, je veux **figer certaines parties d’un contenu** afin de **éviter qu’elles soient modifiées par erreur lors de régénérations**.

Critères d’acceptation :

- Je peux marquer un bloc comme figé.
- Une régénération n’altère pas ce bloc.
- Le statut figé est visible dans l’éditeur.

---

## 12. Export, bibliothèque et recherche

### US-053 - Copie et export texte

En tant que **créateur éducatif**, je veux **copier ou exporter facilement mon contenu** afin de **le publier ou le retravailler ailleurs**.

Critères d’acceptation :

- Je peux copier un thread avec une segmentation propre.
- Je peux exporter en texte ou Markdown.
- Les exports conservent la structure utile.

### US-054 - Export PDF

En tant que **formateur**, je veux **générer un PDF téléchargeable** afin de **distribuer un actif pédagogique prêt à l’emploi**.

Critères d’acceptation :

- Je peux lancer un export PDF.
- Le PDF respecte un template de rendu.
- Le fichier généré est téléchargeable depuis le projet.

### US-055 - Bibliothèque de contenus

En tant que **créateur éducatif**, je veux **retrouver toutes mes sources, drafts, outputs et exports dans une bibliothèque** afin de **capitaliser sur mon travail passé**.

Critères d’acceptation :

- Tous les contenus apparaissent dans une vue dédiée.
- Chaque élément affiche son type et son statut.
- Je peux ouvrir un contenu depuis la bibliothèque.

### US-056 - Recherche et filtres

En tant que **créateur éducatif**, je veux **rechercher et filtrer mes contenus** afin de **retrouver rapidement le bon actif**.

Critères d’acceptation :

- Je peux filtrer par sujet, format, date, statut ou campagne.
- Les résultats reflètent le workspace courant.
- Les filtres sont combinables.

### US-057 - Filiation source -> dérivés

En tant que **créateur éducatif**, je veux **visualiser tous les dérivés d’une source** afin de **mesurer sa réutilisation**.

Critères d’acceptation :

- Une source liste ses threads, fiches, quiz, exports et autres dérivés.
- Je peux naviguer entre eux.
- La relation est compréhensible visuellement.

---

## 13. Qualité et scoring

### US-058 - Score de qualité éditoriale

En tant que **créateur éducatif**, je veux **obtenir un score de clarté, structure, pédagogie et lisibilité** afin de **évaluer rapidement la qualité d’un draft**.

Critères d’acceptation :

- Les scores sont visibles sur le contenu.
- Chaque dimension est distincte.
- Les scores peuvent être recalculés après édition.

### US-059 - Suggestions d’amélioration

En tant que **créateur éducatif**, je veux **recevoir des recommandations concrètes d’amélioration** afin de **savoir quoi corriger avant publication**.

Critères d’acceptation :

- Chaque recommandation est compréhensible.
- Elle est liée à un problème détecté.
- Elle peut déclencher une action ou une régénération ciblée.

### US-060 - Scores orientés engagement et conversion

En tant que **créateur éducatif**, je veux **voir des scores d’engagement, de conversion et de cohérence de ton** afin de **arbitrer entre plusieurs variantes**.

Critères d’acceptation :

- Les dimensions marketing sont séparées des dimensions pédagogiques.
- Les scores sont disponibles sur plusieurs variantes.
- Je peux comparer plusieurs outputs.

---

## 14. Crédits, quotas et monétisation

### US-061 - Visibilité du solde de crédits

En tant que **utilisateur payant ou bêta**, je veux **voir mon solde de crédits** afin de **comprendre ce qu’il me reste avant de lancer une action**.

Critères d’acceptation :

- Le solde est visible dans l’interface.
- Il est mis à jour après chaque action.
- Le chiffre est cohérent avec l’historique.

### US-062 - Historique de consommation

En tant que **utilisateur**, je veux **consulter l’historique de mes consommations** afin de **comprendre où partent mes crédits**.

Critères d’acceptation :

- Chaque consommation apparaît avec date, type d’action et coût.
- Les crédits bonus et remboursés sont distingués.
- Je peux filtrer l’historique.

### US-063 - Blocage en cas de solde insuffisant

En tant que **utilisateur**, je veux **être averti avant de lancer une action si mon solde est insuffisant** afin de **éviter les échecs incompréhensibles**.

Critères d’acceptation :

- Une action coûteuse est refusée si nécessaire.
- Le message explique pourquoi.
- Le message peut proposer une action de recharge ou upgrade.

### US-064 - Achat d’un abonnement

En tant que **billing manager**, je veux **souscrire à un plan payant** afin de **débloquer plus de crédits et de fonctionnalités**.

Critères d’acceptation :

- Je peux lancer un checkout.
- Le bon plan est affiché.
- Le changement de plan est reflété dans le workspace.

### US-065 - Gestion du plan et du statut d’abonnement

En tant que **billing manager**, je veux **voir le plan actif, son statut et ses limites** afin de **gérer l’usage du workspace**.

Critères d’acceptation :

- Le plan actif est visible.
- Le statut d’abonnement est à jour.
- Les limites de crédits et fonctionnalités sont explicites.

### US-066 - Achat de packs de crédits

En tant que **billing manager**, je veux **acheter des packs de crédits** afin de **augmenter temporairement la capacité du workspace**.

Critères d’acceptation :

- Je peux sélectionner un pack.
- Les crédits sont ajoutés au bon wallet.
- L’achat est visible dans l’historique.

---

## 15. Intégration X et distribution

### US-067 - Connexion du compte X

En tant que **créateur éducatif**, je veux **connecter mon compte X** afin de **publier ou importer du contenu depuis la plateforme**.

Critères d’acceptation :

- Je peux initier la connexion X.
- Je donne mon consentement via OAuth.
- Le compte connecté apparaît dans l’application.

### US-068 - Vérification du statut de connexion X

En tant que **créateur éducatif**, je veux **savoir si mon compte X est bien connecté** afin de **comprendre si la publication est disponible**.

Critères d’acceptation :

- Le statut de connexion est visible.
- Les erreurs de connexion sont explicites.
- Je peux déconnecter mon compte si besoin.

### US-069 - Publication d’un post simple sur X

En tant que **créateur éducatif**, je veux **publier un post simple sur X depuis la plateforme** afin de **gagner du temps de publication**.

Critères d’acceptation :

- Je peux confirmer la publication depuis l’UI.
- Le backend publie au nom de mon compte connecté.
- Je reçois un retour de succès ou d’échec.

### US-070 - Publication d’un thread

En tant que **créateur éducatif**, je veux **publier un thread complet sur X** afin de **diffuser directement un fil validé**.

Critères d’acceptation :

- Les posts sont envoyés dans le bon ordre.
- L’état de publication est visible.
- Les erreurs partielles sont signalées proprement.

### US-071 - Scheduling de publication

En tant que **créateur éducatif**, je veux **programmer une publication X** afin de **planifier ma diffusion à l’avance**.

Critères d’acceptation :

- Je peux choisir une date et une heure.
- La tâche planifiée est visible.
- Une erreur de publication différée est remontée.

### US-072 - Import de posts X comme source

En tant que **créateur éducatif**, je veux **importer mes posts X passés** afin de **les analyser ou les repurposer**.

Critères d’acceptation :

- Je peux sélectionner ou récupérer des posts.
- Les posts importés deviennent des sources.
- Ils peuvent être transformés comme n’importe quelle autre source.

---

## 16. Analytics et performance

### US-073 - Analytics produit

En tant que **owner de workspace**, je veux **voir combien de contenus sont générés, exportés et réutilisés** afin de **mesurer l’adoption réelle de la plateforme**.

Critères d’acceptation :

- Les métriques clés sont visibles par période.
- Elles sont agrégées au niveau workspace.
- Les chiffres reflètent les événements du produit.

### US-074 - Analytics de coût

En tant que **owner de workspace**, je veux **voir le coût par type d’action** afin de **identifier les usages les plus coûteux**.

Critères d’acceptation :

- Les coûts sont regroupés par type d’action.
- Les actions les plus coûteuses sont visibles.
- Je peux croiser coût et usage.

### US-075 - Analytics de diffusion connectée

En tant que **créateur éducatif**, je veux **voir les performances de mes contenus publiés sur X** afin de **comprendre ce qui fonctionne le mieux**.

Critères d’acceptation :

- Les métriques disponibles sont reliées aux contenus publiés.
- Je peux comparer plusieurs contenus.
- Les données sont rafraîchies sans ambiguïté sur leur date de mise à jour.

### US-076 - Funnel génération -> export -> publication

En tant que **owner de workspace**, je veux **mesurer le passage de la génération à l’export puis à la publication** afin de **repérer les points de friction du workflow**.

Critères d’acceptation :

- Le funnel est calculé à partir des événements produit.
- Les étapes d’abandon sont visibles.
- Les résultats peuvent être filtrés.

---

## 17. Collaboration

### US-077 - Commentaires sur un contenu

En tant que **reviewer**, je veux **commenter un contenu** afin de **faire un retour précis à l’auteur**.

Critères d’acceptation :

- Je peux ajouter un commentaire sur un contenu.
- Le commentaire est attribué et horodaté.
- L’auteur peut le consulter.

### US-078 - Assignation d’un draft

En tant que **owner ou admin**, je veux **assigner un draft à un membre** afin de **organiser le travail éditorial**.

Critères d’acceptation :

- Je peux désigner un responsable.
- Le membre assigné voit le contenu dans sa file.
- L’assignation reste tracée.

### US-079 - Workflow de validation

En tant que **reviewer**, je veux **valider ou demander des changements sur un contenu** afin de **formaliser le passage en état prêt à publier**.

Critères d’acceptation :

- Un contenu peut changer de statut de validation.
- Les décisions de review sont tracées.
- L’auteur voit le résultat de la review.

### US-080 - Verrouillage et archivage

En tant que **owner ou editor**, je veux **verrouiller ou archiver un contenu** afin de **éviter les modifications non souhaitées**.

Critères d’acceptation :

- Un contenu verrouillé ne peut pas être modifié par les rôles non autorisés.
- Un contenu archivé reste consultable.
- Le statut est visible dans l’interface.

---

## 18. Administration plateforme

### US-081 - Consultation des utilisateurs et workspaces

En tant que **admin plateforme**, je veux **consulter les utilisateurs et workspaces** afin de **superviser l’activité globale du produit**.

Critères d’acceptation :

- Je peux rechercher un utilisateur ou un workspace.
- Je peux consulter son plan, ses crédits et ses intégrations.
- Les vues admin restent réservées au personnel autorisé.

### US-082 - Ajustement manuel des crédits

En tant que **admin plateforme**, je veux **ajouter ou retirer des crédits manuellement** afin de **gérer support, compensation ou opérations bêta**.

Critères d’acceptation :

- Je peux ajuster le wallet d’un workspace.
- La raison de l’ajustement est tracée.
- Le mouvement apparaît dans le ledger.

### US-083 - Suspension de compte

En tant que **admin plateforme**, je veux **suspendre un compte ou un workspace** afin de **gérer abus, fraude ou non-respect des règles**.

Critères d’acceptation :

- Je peux activer une suspension.
- Le compte suspendu ne peut plus utiliser les fonctionnalités protégées.
- La suspension est journalisée.

### US-084 - Gestion des templates et features

En tant que **admin plateforme**, je veux **activer, désactiver ou piloter des templates et fonctionnalités** afin de **contrôler le rollout produit**.

Critères d’acceptation :

- Je peux activer une feature par environnement, plan ou workspace.
- Les changements prennent effet proprement.
- Les actions sont auditables.

### US-085 - Suivi des coûts LLM et intégrations

En tant que **admin plateforme**, je veux **analyser les coûts techniques par provider et par feature** afin de **garder un modèle économique soutenable**.

Critères d’acceptation :

- Je peux consulter les coûts agrégés.
- Je peux identifier les fonctionnalités les plus coûteuses.
- Les données sont corrélées avec la consommation utilisateur.

---

## 19. Stories transverses de confiance produit

### US-086 - Transparence sur la consommation

En tant que **utilisateur**, je veux **comprendre ce qu’une action va consommer ou a consommé** afin de **utiliser la plateforme en confiance**.

Critères d’acceptation :

- Les actions coûteuses affichent un coût ou une estimation.
- Après exécution, la consommation réelle est visible.
- Les écarts importants sont explicables.

### US-087 - Résilience en cas d’erreur fournisseur

En tant que **utilisateur**, je veux **recevoir des erreurs claires si un provider IA ou X échoue** afin de **savoir quoi faire ensuite**.

Critères d’acceptation :

- Les échecs ne produisent pas de message vague.
- Le système indique si une relance est possible.
- L’état final de l’action reste cohérent.

### US-088 - Historique fiable

En tant que **utilisateur**, je veux **retrouver l’historique de mes actions et contenus** afin de **ne pas perdre mon travail**.

Critères d’acceptation :

- Les générations et exports importants sont historisés.
- Les contenus restent accessibles après reconnexion.
- Les événements clés peuvent être retrouvés.

### US-089 - Expérience claire sur l’état des tâches

En tant que **utilisateur**, je veux **voir quand une génération, un export ou une publication est en cours, réussie ou en échec** afin de **éviter toute ambiguïté dans le workflow**.

Critères d’acceptation :

- Les tâches longues affichent un statut.
- Le statut est mis à jour après traitement.
- L’utilisateur peut distinguer succès, attente et échec.

---

## 20. Découpage MVP recommandé

### MVP strict

- US-001 à US-003
- US-006 à US-015
- US-023 à US-026
- US-048 à US-055
- US-058 à US-063
- US-081 à US-083
- US-086 à US-089

### V1 commerciale

- US-004, US-005
- US-016 à US-018
- US-020 à US-045
- US-056, US-057
- US-064 à US-066
- US-067 à US-070
- US-073 à US-076
- US-084, US-085

### V2 avancée

- US-019
- US-030
- US-036, US-037
- US-041 à US-047
- US-071, US-072
- US-077 à US-080

---

## 21. Définition de ready

Une user story est prête à être développée si :

- la persona est claire ;
- la valeur métier est comprise ;
- les critères d’acceptation sont testables ;
- les dépendances principales sont identifiées ;
- la story peut être découpée en tâches techniques.

## 22. Définition de done

Une user story est terminée si :

- le comportement attendu est livré ;
- les cas d’erreur principaux sont gérés ;
- les permissions et impacts crédits sont couverts si applicables ;
- les tests essentiels sont en place ;
- la story est utilisable dans un environnement de test ou réel.
