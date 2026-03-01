# Étape 1 - Test E2E Publication X

## Pré-requis

- backend lancé sur `http://localhost:8000`
- frontend lancé sur `http://localhost:8080`
- compte de test :

```text
email: admin@thread.local
mot de passe: Admin12345!
```

- connexion X déjà fonctionnelle dans `Integration X`

## Parcours à tester

### 1. Génération

- ouvrir `http://localhost:8080/thread-generator`
- saisir un sujet simple
- cliquer `Générer le thread`

Exemple :

```text
Les 5 erreurs que font les débutants sur X
```

Résultat attendu :
- aperçu du thread rempli
- bouton `Ouvrir dans l'éditeur` actif

### 2. Édition

- cliquer `Ouvrir dans l'éditeur`
- modifier 1 ou 2 tweets
- cliquer `Sauvegarder`
- recharger la page

Résultat attendu :
- les modifications restent après refresh

### 3. Publication

- ouvrir `http://localhost:8080/publishing`
- vérifier que le draft apparaît
- cliquer `Publier maintenant`

Résultat attendu :
- pas d'erreur affichée
- le draft passe dans l'historique
- un lien `Voir sur X` apparaît
- le thread existe réellement sur le compte X connecté

## Si ça casse

Me renvoyer seulement :

- la page exacte
- le bouton cliqué
- le message affiché
- la requête réseau en échec :
  - URL
  - méthode
  - status
