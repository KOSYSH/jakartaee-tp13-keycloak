"""Prépare un realm Keycloak local avec des identifiants de démonstration aléatoires."""
import json
import os
from pathlib import Path
from secrets import token_urlsafe

os.umask(0o077)
demo = Path(".demo")
realm_file = demo / "realm" / "ens-realm-realm.json"
env_file = demo / "oauth.env"
if env_file.exists() or realm_file.exists():
    raise SystemExit("Le realm de démonstration existe déjà. Réutilisez le fichier .demo/oauth.env.")

realm_file.parent.mkdir(parents=True, exist_ok=True)
client_secret = token_urlsafe(32)
password = token_urlsafe(24)
app_url = "http://127.0.0.1:18063"
realm = {
    "realm": "ens-realm",
    "enabled": True,
    "displayName": "ENS Marrakech · TP13",
    "clients": [{
        "clientId": "spring-oauth-client",
        "protocol": "openid-connect",
        "publicClient": False,
        "secret": client_secret,
        "standardFlowEnabled": True,
        "directAccessGrantsEnabled": False,
        "redirectUris": [f"{app_url}/login/oauth2/code/keycloak"],
        "attributes": {"post.logout.redirect.uris": f"{app_url}/"},
    }],
    "users": [{
        "username": "lab_user",
        "enabled": True,
        "emailVerified": True,
        "firstName": "Camille",
        "lastName": "Démo",
        "email": "camille.demo@example.test",
        "credentials": [{"type": "password", "value": password, "temporary": False}],
    }],
}
realm_file.write_text(json.dumps(realm, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
# Le processus Keycloak du conteneur doit lire les fichiers importés.
realm_file.parent.chmod(0o755)
realm_file.chmod(0o644)
env_file.write_text(
    f"TP13_CLIENT_SECRET={client_secret}\nTP13_DEMO_PASSWORD={password}\n",
    encoding="utf-8",
)
print("Realm créé dans .demo/realm. Les identifiants fictifs sont dans .demo/oauth.env.")
