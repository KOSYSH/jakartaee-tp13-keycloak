# TP 13 — Intégration OAuth2 avec Keycloak

L’application Spring Boot délègue la connexion à Keycloak avec OpenID Connect. Spring Security récupère les informations du compte et Thymeleaf affiche le profil.

## Démarrer dans IntelliJ IDEA

Ouvrir le projet Maven avec Java 17 ou supérieur. Dans le realm local `ens-realm`, utiliser un client confidentiel nommé `spring-oauth-client` avec le flux Authorization Code. La redirection de connexion est `http://127.0.0.1:18063/login/oauth2/code/keycloak` et la redirection après déconnexion est `http://127.0.0.1:18063/`.

Dans la configuration de `KeycloakLabApplication`, renseigner `TP13_CLIENT_SECRET` et, si nécessaire, `TP13_ISSUER_URI`. L’issuer local par défaut est `http://127.0.0.1:18080/realms/ens-realm`. Démarrer la classe principale avec **Run**.

![KeycloakLabApplication démarrée dans IntelliJ IDEA](captures/00-demarrage-intellij.jpg)

## Se connecter

![Accueil de l’application et bouton de connexion avec Keycloak](captures/01-accueil.jpg)

Le bouton **Se connecter avec Keycloak** lance le flux d’authentification. Ouvrir directement `/profile` déclenche aussi la redirection.

![Écran de connexion au realm de démonstration](captures/02-connexion-keycloak.jpg)

Saisir les identifiants du compte de démonstration. Keycloak authentifie l’utilisateur puis redirige vers l’application.

## Consulter le profil

![Profil Thymeleaf après connexion avec Keycloak](captures/03-profil-oidc.jpg)

Le profil affiche le nom, l’identifiant, l’adresse e-mail et un avatar par défaut si le fournisseur ne renvoie pas de photo.

## Vérifier la déconnexion

![Retour à l’accueil après déconnexion](captures/04-deconnexion.jpg)

Le bouton **Se déconnecter** ferme les sessions de l’application et de Keycloak, puis revient à l’accueil.

![Retour au formulaire Keycloak après réouverture du profil](captures/05-reconnexion-apres-deconnexion.jpg)

Rouvrir `/profile` après la déconnexion. Keycloak demande de se reconnecter.
