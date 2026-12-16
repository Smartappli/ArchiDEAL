# Première visite en local

[IoARR](README.md) · **Français** · [English](../en/10-start.md) · [Deutsch](../de/10-start.md) · [Nederlands](../nl/10-start.md) · [Español](../es/10-start.md) · [Português](../pt/10-start.md)

**A · 25 min** — À la fin de cette séance, vous pourrez retrouver une mesure à partir de son identifiant. Démarrez Docker et travaillez dans un dossier privé. Au premier lancement, prévoyez un peu plus de temps pour télécharger les images.

## 1. Vérifier les outils

Utilisez Bash, Python 3.12 ou ultérieur et Docker Compose v2 ou ultérieur. Sous Windows, utilisez un terminal Linux WSL avec Docker accessible. Les scripts shell nécessitent des fins de ligne LF.

```bash
git --version
docker version
docker compose version
python --version
openssl version
make --version
```

Si vous disposez déjà du dépôt, placez-vous à sa racine et sautez le clonage. Conservez l’identifiant du commit dans votre carnet.

```bash
git clone https://github.com/Smartappli/IoARR.git
cd IoARR
git rev-parse --short HEAD
```

Créez un environnement virtuel pour le validateur. Si votre système nomme Python `python3`, utilisez ce nom pour la première commande.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python -c 'import yaml; print(yaml.__version__)'
```

## 2. Démarrer les services

`bootstrap` génère les secrets avec OpenSSL et refuse d’écraser `.env`. Vérifiez le contenu d’un fichier existant avant de le charger dans Bash. Gardez-le hors de Git. Si le port 8080 est occupé, changez `IOARR_HTTP_PORT` avant `make up`.

```bash
test -f .env || make bootstrap
make config
make validate
make up
make ps
```

## 3. Confirmer le résultat

```bash
set -a
source .env
set +a
base="http://127.0.0.1:${IOARR_HTTP_PORT}"
python scripts/check-architecture.py --health-only
curl -fsS "$base/ioarriot/healthz"
```

Ouvrez `http://127.0.0.1:8080/` avec le port choisi. Dans l’onglet Réseau du navigateur, rechargez la page. Les appels aux modules doivent conserver la même origine. Une page qui s’affiche ne prouve pas encore que les mesures arrivent.

```bash
make smoke
```

Attendez `IoARR end-to-end smoke test passed`. Notez l’identifiant `ioarr-smoke-…`. En cas d’échec, relevez la première étape en erreur et les dernières lignes du service concerné.

```bash
docker compose ps --all
docker compose logs --tail 60 apisix apisix-bootstrap
docker compose logs --tail 60 mqtt-kafka-bridge
```

Gardez la pile active pour les deux leçons suivantes. Pour terminer, cette commande conserve les volumes.

```bash
make down
```

[Enregistrer un appareil sans écraser une modification](11-registry.md) · [Publier une position et une température](12-events.md) · [Dépanner par symptôme](42-troubleshooting.md)

---

← [Utiliser la console opérateur](06-interface.md) · [IoARR](README.md) · [Enregistrer un appareil sans écraser une modification](11-registry.md) →
