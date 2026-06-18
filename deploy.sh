#!/usr/bin/env bash
#
# Script de déploiement automatisé du Network Dashboard.
# Usage : ./deploy.sh
#
# Ne nécessite AUCUNE intervention manuelle : vérifie les prérequis,
# lance les tests, construit et démarre les conteneurs, attend que
# le backend réponde, puis affiche un résumé.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_ROOT"

log() {
    echo "[deploy] $1"
}

fail() {
    echo "[deploy] ERREUR : $1" >&2
    exit 1
}

# 1. Vérifier que Docker est installé et démarré
log "Vérification de Docker..."
command -v docker &> /dev/null || fail "Docker n'est pas installé. Installe Docker Desktop avant de continuer."
docker info &> /dev/null || fail "Docker ne semble pas démarré. Lance Docker Desktop puis réessaie."
log "Docker OK."

# 2. Lancer les tests backend avant tout déploiement
log "Exécution des tests backend..."
cd "$PROJECT_ROOT/backend"

if [ ! -d venv ]; then
    python3 -m venv venv
fi

# Compatible Linux/Mac (bin/activate) et Windows via Git Bash (Scripts/activate)
if [ -f venv/bin/activate ]; then
    source venv/bin/activate
else
    source venv/Scripts/activate
fi

pip install -q -r requirements-dev.txt
pytest -q
deactivate

cd "$PROJECT_ROOT"
log "Tests backend : OK (aucun test en échec)."

# 3. Construire et démarrer les conteneurs
log "Construction et démarrage des conteneurs (backend + frontend)..."
docker compose down --remove-orphans &> /dev/null || true
docker compose up -d --build

# 4. Attendre que le backend soit réellement opérationnel
log "Attente de la disponibilité du backend..."
ATTEMPTS=0
MAX_ATTEMPTS=30

until curl -sf http://localhost:5000/api/health > /dev/null 2>&1; do
    ATTEMPTS=$((ATTEMPTS + 1))
    if [ "$ATTEMPTS" -ge "$MAX_ATTEMPTS" ]; then
        echo "[deploy] ERREUR : le backend n'a pas démarré à temps." >&2
        docker compose logs backend
        exit 1
    fi
    sleep 2
done

log "Backend opérationnel."

# 5. Résumé final
echo ""
echo "=================================================="
echo " Déploiement terminé avec succès"
echo " API backend : http://localhost:5000/api/health"
echo " Dashboard   : http://localhost:5173"
echo "=================================================="
