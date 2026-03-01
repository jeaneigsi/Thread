Guide technique d’intégration X
Publier sur X depuis la plateforme ScribeThread AI
1. But du document

L’objectif de ce document est d’expliquer à une équipe backend/frontend comment intégrer X dans l’application afin qu’un utilisateur puisse :

se connecter avec son compte X,
autoriser l’application à agir en son nom,
enregistrer cette autorisation côté backend,
puis publier un post depuis la plateforme via l’API X.

Le point crucial à comprendre dès le début est le suivant : on ne publie pas “avec le compte développeur”, on publie au nom de l’utilisateur final, après qu’il ait explicitement donné son consentement via OAuth 2.0 Authorization Code Flow with PKCE. X recommande précisément ce flow pour agir au nom d’un utilisateur.

2. Vision d’ensemble du flux

Le flux complet se déroule en six étapes.

D’abord, l’équipe crée et configure une application dans le Developer Console X. Ensuite, l’utilisateur clique sur “Connecter X” dans notre interface. Il est redirigé vers X, où il voit un écran de consentement. S’il accepte, X redirige vers notre backend avec un code d’autorisation. Le backend échange ce code contre un access_token utilisateur, et éventuellement un refresh_token si offline.access a été demandé. À partir de là, notre backend peut appeler POST /2/tweets avec le token utilisateur pour publier un post en son nom.

3. Ce qu’il faut bien comprendre avant de coder

Il y a trois idées que les développeurs doivent avoir bien claires.

Premièrement, l’authentification de l’utilisateur et la capacité commerciale de l’API X sont deux sujets différents. Le fait que l’utilisateur se connecte avec X ne veut pas dire que toutes les opérations sont “gratuites” ou sans contraintes côté plateforme.

Deuxièmement, pour publier, il faut un token utilisateur obtenu via un flow user-context, pas un simple bearer token app-only. X précise que les opérations effectuées au nom d’un utilisateur nécessitent OAuth 1.0a user context ou OAuth 2.0 Authorization Code with PKCE.

Troisièmement, publier un post nécessite des scopes précis. Le mapping officiel X indique que pour créer un post via POST /2/tweets, il faut notamment tweet.read, tweet.write et users.read.

4. Étape 1 : créer l’application dans le Developer Console X

Les développeurs doivent commencer dans le Developer Console X. Ce portail sert à créer et gérer les apps, récupérer les credentials, configurer l’authentification, les permissions, les callback URLs et surveiller l’usage. X le documente explicitement comme le hub central de gestion des applications.

Concrètement, l’équipe doit :

créer une app,
activer OAuth 2.0 dans les paramètres d’authentification,
déclarer l’URL de callback de l’application,
récupérer au minimum le Client ID,
et selon le type de client, éventuellement le Client Secret.

Pour notre architecture web avec backend Django, on peut travailler soit en mode public client avec PKCE, soit en mode confidentiel selon le design retenu. Mais pour un produit web moderne, le point de départ le plus clair est : Authorization Code Flow with PKCE. X le documente comme le flow standard pour les apps agissant au nom d’un utilisateur.

5. Étape 2 : définir les callback URLs et les environnements

Le backend doit définir des URLs de redirection exactes, et elles doivent correspondre à celles enregistrées dans l’application X. X insiste sur le fait que la callback URL utilisée doit correspondre à celle déclarée dans les settings d’authentification de l’app.

Exemple d’URLs utiles :

en local : http://localhost:8000/api/integrations/x/callback/
en staging : https://staging-api.mondomaine.com/api/integrations/x/callback/
en prod : https://api.mondomaine.com/api/integrations/x/callback/

Le frontend React ne doit pas recevoir directement le token X final. Le plus propre est que le frontend déclenche la connexion, puis que le backend Django gère l’échange de code et le stockage des tokens. Cela réduit le risque d’exposition de secrets et garde la logique OAuth côté serveur. Cette recommandation découle directement du fait que le backend sera celui qui appellera ensuite POST /2/tweets.

6. Étape 3 : choisir les scopes dès le départ

Pour publier un post, ne demandez pas des scopes “au hasard”. Demandez seulement ceux qui sont réellement nécessaires.

Pour une intégration de publication simple, les scopes minimaux réalistes sont :

tweet.read
tweet.write
users.read

Si l’application doit republier plus tard sans forcer l’utilisateur à se reconnecter souvent, il faut ajouter offline.access afin d’obtenir un refresh token utilisable pour renouveler la session. X documente ce mécanisme dans le flow OAuth 2.0 user access token.

Un bon réflexe produit est de commencer petit. Si vous ne faites au début que connexion + publication, vous n’avez pas besoin d’un scope plus large que ça. Les permissions doivent rester minimales pour simplifier le consentement utilisateur et la sécurité. X documente précisément une logique de scopes fins avec OAuth 2.0.

7. Étape 4 : comprendre le flux OAuth 2.0 PKCE

Le flow PKCE fonctionne comme ceci.

L’application génère un code_verifier aléatoire, puis calcule un code_challenge. Ensuite elle redirige l’utilisateur vers l’URL d’autorisation X avec le client_id, la redirect_uri, les scopes, un state, et le code_challenge. Si l’utilisateur accepte, X redirige vers notre callback avec un code. Le backend échange alors ce code contre un token d’accès via l’endpoint token. C’est exactement le fonctionnement décrit dans la documentation X sur Authorization Code Flow with PKCE.

Les deux URLs fondamentales à retenir sont :

auth URL : https://x.com/i/oauth2/authorize
token URL : https://api.x.com/2/oauth2/token

X les documente dans ses guides OAuth et dans son guide Postman.

8. Étape 5 : ce que le frontend React doit faire

Le frontend ne doit pas implémenter toute la sécurité OAuth lui-même. Son rôle est surtout d’initier la connexion.

Le plus propre est le suivant : quand l’utilisateur clique sur “Connecter X”, le frontend appelle un endpoint backend comme /api/integrations/x/connect/. Le backend génère le state, le code_verifier, le code_challenge, stocke ce qu’il faut côté serveur ou session sécurisée, puis retourne l’URL d’autorisation à ouvrir. Le frontend redirige l’utilisateur vers X. Cette approche centralise les détails sensibles et simplifie le front. Elle est cohérente avec la mécanique OAuth X documentée.

Le frontend doit ensuite gérer trois cas UX :

connexion en cours,
connexion réussie,
connexion refusée ou échouée.

Quand l’utilisateur revient dans l’app après consentement, le backend aura déjà traité ou pourra traiter le callback, puis le frontend affichera l’état “Compte X connecté”.

9. Étape 6 : ce que le backend Django doit faire pour lancer la connexion

Le backend doit avoir un endpoint, par exemple :

GET /api/integrations/x/connect/

Ce endpoint :

génère un state anti-CSRF,
génère un code_verifier,
calcule le code_challenge,
associe ces valeurs à l’utilisateur courant ou à une session de connexion temporaire,
construit l’URL d’autorisation X.

Le state est indispensable pour éviter les attaques de type CSRF. Le code_verifier doit être conservé pour l’échange final du token. Tout cela fait partie du flow PKCE documenté par X.

10. Étape 7 : callback côté backend

Le backend doit exposer un endpoint callback, par exemple :

GET /api/integrations/x/callback/

Quand X redirige vers ce callback, il envoie notamment le code d’autorisation, et éventuellement une indication de refus si l’utilisateur n’a pas accepté. X documente bien que l’app doit pouvoir soit échanger le code contre un token, soit gérer un rejet utilisateur.

À la réception du callback, le backend doit :

vérifier que le state reçu correspond bien à celui qu’il avait émis,
récupérer le code_verifier associé,
échanger le code contre un token via POST https://api.x.com/2/oauth2/token,
stocker proprement la réponse si elle réussit.

Si le state ne correspond pas, il faut immédiatement rejeter la requête.

11. Étape 8 : échange du code contre un token

L’échange final se fait contre l’endpoint token X. X documente explicitement cette étape dans le guide “How to connect to endpoints using OAuth 2.0 Authorization Code with PKCE”.

La réponse peut contenir :

access_token
token_type
expires_in
scope
refresh_token si offline.access a été demandé

Ce token d’accès est ensuite utilisé comme bearer token pour appeler les endpoints au nom de l’utilisateur. C’est exactement le modèle utilisé pour publier un post avec l’endpoint POST /2/tweets.

12. Étape 9 : stockage des tokens côté application

Les développeurs ne doivent jamais stocker le token X côté frontend comme source de vérité durable. Le bon endroit est le backend, en base, avec chiffrement côté serveur pour les champs sensibles.

Je recommande une table du type x_accounts ou integrations_x_accounts avec :

id
user_id
x_user_id
username
access_token_encrypted
refresh_token_encrypted
scope
expires_at
connected_at
last_refresh_at
status

L’idée est simple : le frontend sait que le compte est connecté, mais c’est le backend qui détient le pouvoir d’agir. Cette séparation est indispensable puisque la publication et le refresh token doivent rester côté serveur. Le besoin de token utilisateur pour agir “on behalf of users” est précisément documenté par X.

13. Étape 10 : vérifier que la connexion fonctionne

Avant de publier, il faut d’abord vérifier que le token utilisateur fonctionne bien.

Le bon test est d’appeler un endpoint utilisateur adapté avec le bearer token récupéré. Le but n’est pas encore de poster, mais de confirmer que :

le token est valide,
les scopes sont corrects,
le compte connecté est bien celui attendu.

Le mapping d’authentification X aide justement à savoir quels endpoints attendent quels scopes.

Dans un flow produit propre, juste après la connexion, le backend peut récupérer les informations du compte connecté et les stocker pour affichage dans la plateforme : handle, nom affiché, id X, photo si l’endpoint choisi le permet.

14. Étape 11 : publier un post simple

Une fois le token utilisateur stocké, la publication est conceptuellement simple.

L’endpoint de publication est :

POST https://api.x.com/2/tweets

X documente cet endpoint comme “Create or Edit Post” et précise qu’il permet de créer un nouveau post pour l’utilisateur authentifié.

L’exemple minimal côté corps de requête est :

{
  "text": "Hello from the X API!"
}

X fournit exactement ce type d’exemple dans son quickstart Manage Posts.

L’appel doit envoyer :

un header Authorization: Bearer <USER_ACCESS_TOKEN>
un header Content-Type: application/json

Le bearer token ici est bien le token utilisateur, pas un token app-only. X le montre explicitement dans son quickstart de création de post.

15. Étape 12 : publier depuis notre plateforme

Dans notre plateforme, la logique doit être découpée en deux étages.

Le frontend React permet à l’utilisateur de rédiger, prévisualiser et confirmer le contenu. Le backend Django reste responsable de l’acte de publication réel. Donc quand l’utilisateur clique sur “Publier sur X”, le frontend envoie une requête au backend comme :

POST /api/integrations/x/publish/

avec un payload de type :

{
  "text": "Voici mon post généré depuis ScribeThread AI"
}

Le backend récupère le token utilisateur associé, vérifie qu’il existe, qu’il n’est pas expiré, puis appelle POST /2/tweets vers X. L’API X renvoie alors l’identifiant du post créé ou une erreur. L’endpoint officiel de gestion des posts est précisément conçu pour créer des posts au nom d’utilisateurs authentifiés.

16. Étape 13 : publier un thread

Pour publier un thread, il ne suffit pas d’envoyer un gros texte brut. Il faut publier plusieurs posts liés entre eux.

Le document officiel “Manage Posts” explique que ces endpoints permettent justement de créer des posts, réponses et quotes, donc la logique de thread se construit en publiant le premier post, puis les suivants comme réponses au précédent.

Le film de publication d’un thread est :

publier le premier post,
récupérer son id,
publier le deuxième avec un lien de réponse vers le premier,
puis répéter pour les suivants.

Techniquement, cela doit être pris en charge côté backend ou worker asynchrone, pas côté frontend. Il faut aussi journaliser l’état de chaque segment du thread pour gérer les échecs partiels proprement.

17. Étape 14 : gérer le refresh token

Si l’application demande offline.access, elle peut recevoir un refresh token et donc renouveler la connexion utilisateur sans le forcer à se reconnecter immédiatement. X documente ce mécanisme dans la logique OAuth 2.0 user access token.

C’est très utile pour une plateforme SaaS, parce que sinon un utilisateur connecté aujourd’hui pourrait perdre sa capacité de publication demain si le token expire vite.

La bonne pratique est donc :

stocker expires_at,
détecter l’expiration proche,
rafraîchir côté backend,
mettre à jour les tokens chiffrés en base.

18. Étape 15 : gestion des erreurs courantes

Les erreurs que les développeurs rencontrent le plus souvent sont assez prévisibles.

La première, c’est la redirect_uri qui ne correspond pas exactement à celle déclarée dans l’app X. X insiste dessus dans ses guides.

La deuxième, c’est un mauvais set de scopes. Par exemple, l’équipe essaye de publier sans avoir demandé tweet.write. Le mapping officiel permet d’éviter cette erreur.

La troisième, c’est l’utilisation d’un mauvais type de token. Beaucoup de développeurs confondent app-only bearer token et user access token. Or X précise que les actions au nom d’un utilisateur nécessitent un token utilisateur obtenu par un flow user-context.

La quatrième, c’est un state mal vérifié, ce qui ouvre une faille sécurité.

La cinquième, c’est un stockage non chiffré des tokens utilisateur. Même si la doc X ne te dicte pas ton schéma SQL, c’est une exigence de sécurité évidente dans une app qui agit au nom d’utilisateurs.

19. Étape 16 : architecture Django recommandée

Je recommande de créer un module backend integrations_x avec au moins ces éléments :

un modèle pour les comptes X connectés,
un service OAuth,
un service publication,
un service refresh token,
des endpoints API dédiés,
des tâches Celery pour les publications différées ou en thread.

La logique métier doit être répartie ainsi :

les vues DRF reçoivent les requêtes,
les services effectuent le vrai travail OAuth ou publication,
les modèles stockent comptes/tokens/états,
Celery gère les opérations longues ou programmées.

Cette séparation est particulièrement importante pour les threads, les republis différés, ou les retries sur erreur.

20. Étape 17 : endpoints backend à prévoir

Une base saine serait d’avoir les endpoints suivants.

GET /api/integrations/x/connect/
Construit l’URL OAuth et démarre la connexion.

GET /api/integrations/x/callback/
Reçoit le retour de X.

GET /api/integrations/x/status/
Retourne si un compte X est connecté.

POST /api/integrations/x/disconnect/
Supprime ou désactive la liaison locale.

POST /api/integrations/x/publish/
Publie un post simple.

POST /api/integrations/x/publish-thread/
Publie un thread.

POST /api/integrations/x/refresh/
Force un refresh si nécessaire.

Ce découpage correspond bien à la réalité du flow OAuth et à l’endpoint officiel de publication POST /2/tweets.

21. Étape 18 : check-list de mise en œuvre pour l’équipe

Avant de dire “l’intégration X marche”, l’équipe doit avoir validé tout cela.

L’application X existe bien dans le Developer Console. Les callbacks sont correctement enregistrés. OAuth 2.0 avec PKCE est activé. Les scopes incluent tweet.read, tweet.write et users.read. Le backend sait générer state, code_verifier et code_challenge. Le callback échange bien le code contre un token. Le token est stocké côté backend. Un endpoint de test confirme que le compte connecté est bien identifiable. Enfin, un appel réussi à POST /2/tweets publie un vrai post test sur le compte utilisateur. Chacun de ces points est aligné sur la documentation officielle X.

22. Ce que les développeurs doivent retenir en une phrase

Pour publier sur X depuis la plateforme, il faut une app X correctement configurée, un utilisateur qui consent via OAuth 2.0 PKCE, un token utilisateur stocké côté backend, puis un appel backend vers POST /2/tweets avec les bons scopes. Ce n’est pas plus magique que ça, mais il faut respecter strictement le flow officiel.