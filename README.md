# TP13 · Intégration OAuth2 avec Keycloak

Cette variante de la [consigne du TP13](https://mliaedu.toubkalit.com/student/courses/17/labs/212) utilise Keycloak comme fournisseur OpenID Connect. Spring Security gère le flux Authorization Code et le retour vers `/login/oauth2/code/keycloak`. La page Thymeleaf affiche le nom, l’identifiant et l’adresse électronique. Elle utilise l’avatar fourni par le profil lorsqu’il existe et une illustration locale sinon.

## Étapes de mise en place

1. Générer le realm `ens-realm`, le client confidentiel `spring-oauth-client` et le compte fictif `lab_user`.
2. Lancer Keycloak en local. Le client n’autorise que la redirection de cette application et la redirection de retour après déconnexion.
3. Compiler et lancer l’application avec la configuration OAuth2. Ouvrir l’URL protégée. Terminer la connexion dans Keycloak avec le mot de passe temporaire du fichier `.demo/oauth.env`.
4. Vérifier le profil, se déconnecter, puis revisiter `/profile`. La nouvelle demande d’authentification confirme la fin de la session.

```bash
python3 scripts/preparer-realm.py
podman run --detach --name tp13-keycloak \
  --publish 127.0.0.1:18080:8080 \
  --volume "$PWD/.demo/realm:/opt/keycloak/data/import:ro,Z" \
  quay.io/keycloak/keycloak:26.8.4 start-dev --import-realm
```

Une fois le realm démarré, son document de découverte répond à l’adresse `http://127.0.0.1:18080/realms/ens-realm/.well-known/openid-configuration`.

```bash
set -a
source .demo/oauth.env
set +a
./mvnw package
java -jar target/tp13-oauth2-keycloak-0.0.1-SNAPSHOT.jar
```

Ouvrir [le profil protégé](http://127.0.0.1:18063/profile). Les captures de la démonstration figurent dans [captures](captures/).

Le 23 décembre 2026, la démonstration locale a confirmé la redirection vers Keycloak, l’affichage de l’identité de démonstration et la demande d’une nouvelle authentification après déconnexion.

- [Import d’un realm dans le conteneur Keycloak](https://www.keycloak.org/server/containers)
- [Déconnexion OIDC dans Spring Security](https://docs.spring.io/spring-security/reference/servlet/oauth2/login/logout.html)
