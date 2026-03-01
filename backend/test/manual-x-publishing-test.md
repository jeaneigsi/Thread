# Test Manuel - Intégration X et Publication

## Pré-requis

- Backend lancé sur `http://localhost:8000`
- Frontend lancé sur `http://localhost:8080`
- PostgreSQL accessible
- Variables X configurées dans `backend/.env` :

```env
APP_BASE_URL=http://localhost:8000
FRONTEND_BASE_URL=http://localhost:8080
X_CLIENT_ID=...
X_CLIENT_SECRET=...
X_REDIRECT_URI=http://localhost:8000/api/integrations/x/callback/
X_OAUTH_SCOPES=tweet.read,tweet.write,users.read,offline.access
```

- Compte de test frontend :

```text
email: admin@thread.local
mot de passe: Admin12345!
```

## Objectif

Valider le flux complet :

1. connexion à l'application
2. connexion OAuth X
3. génération d'un thread
4. édition d'un draft
5. planification
6. publication réelle sur X

## Étapes

### 1. Connexion frontend

- Ouvrir `http://localhost:8080/auth`
- Se connecter avec :
  - `admin@thread.local`
  - `Admin12345!`

Résultat attendu :
- accès au dashboard
- aucune redirection vers l'onboarding

### 2. Connexion X

- Ouvrir `http://localhost:8080/integration-x`
- Cliquer sur `Connecter X`
- Accepter l'autorisation côté X

Résultat attendu :
- retour sur `/integration-x`
- statut connecté visible
- vrai `@username` affiché
- scopes présents, notamment `tweet.write`

Si échec :
- noter le message affiché
- vérifier que la callback enregistrée côté X est exactement :

```text
http://localhost:8000/api/integrations/x/callback/
```

### 3. Génération de thread

- Ouvrir `http://localhost:8080/thread-generator`
- Saisir un sujet simple
- Cliquer `Générer le thread`

Exemple :

```text
Sujet: Les 5 erreurs fréquentes quand on débute sur X
Audience: Débutants
Tonalité: Pédagogique
```

Résultat attendu :
- aperçu du thread rempli
- historique de génération mis à jour
- bouton `Ouvrir dans l'éditeur` actif

### 4. Édition du draft

- Cliquer `Ouvrir dans l'éditeur`
- Modifier 1 ou 2 tweets
- Cliquer `Sauvegarder`
- Recharger la page

Résultat attendu :
- aucune erreur
- les modifications restent après refresh

### 5. Planification

- Ouvrir `http://localhost:8080/publishing`
- Sélectionner le draft si nécessaire
- Choisir une date avec le champ datetime
- Cliquer `Programmer`

Résultat attendu :
- message de succès
- le draft apparaît dans `Publications planifiées`
- le statut du draft devient planifié

### 6. Publication réelle sur X

- Depuis `Publishing`
- Cliquer `Publier maintenant`

Résultat attendu :
- message de succès
- le draft passe dans `Historique de publication`
- un lien `Voir sur X` apparaît
- le thread existe réellement sur le compte X connecté

## Vérifications minimales

- `Integration X` affiche le bon compte
- `Thread Generator` crée un draft exploitable
- `Editor` sauvegarde réellement
- `Publishing` programme le draft
- `Publishing` publie réellement sur X
- l'URL X publiée ouvre le thread attendu

## Si un test échoue

Me renvoyer uniquement :

- la page concernée
- l'action cliquée
- le message d'erreur affiché
- la requête réseau en échec si visible :
  - URL
  - méthode
  - status HTTP
