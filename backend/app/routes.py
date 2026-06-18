from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

from .monitor import ping_host
from .store import device_store
from .validators import is_valid_device_type, is_valid_ip, is_valid_name

api_bp = Blueprint("api", __name__)


@api_bp.route("/health", methods=["GET"])
def health():
    """Endpoint de vérification que l'API tourne correctement.

    Sera utilisé plus tard par Docker (healthcheck) et par le frontend
    pour vérifier que le backend est joignable.
    """
    return jsonify({
        "status": "ok",
        "service": "network-monitoring-backend",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }), 200


@api_bp.route("/devices", methods=["GET"])
def list_devices():
    """Retourne tous les équipements surveillés avec leur statut EN DIRECT.

    Chaque appel relance un vrai ping vers chaque IP : c'est ce qui rend
    les données dynamiques (exigence du cahier des charges).
    """
    devices = []
    for device in device_store.get_all():
        ping_result = ping_host(device.ip_address)
        devices.append({**device.to_dict(), **ping_result})
    return jsonify(devices), 200


@api_bp.route("/devices", methods=["POST"])
def add_device():
    """Ajoute un nouvel équipement à surveiller."""
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    ip_address = (data.get("ip_address") or "").strip()
    device_type = (data.get("device_type") or "unknown").strip()

    if not name or not ip_address:
        return jsonify({
            "error": "Les champs 'name' et 'ip_address' sont obligatoires."
        }), 400

    if not is_valid_name(name):
        return jsonify({
            "error": f"Le nom doit contenir entre 1 et 64 caractères."
        }), 400

    if not is_valid_ip(ip_address):
        return jsonify({
            "error": "L'adresse IP fournie n'est pas valide (ex attendu : 192.168.1.1)."
        }), 400

    if not is_valid_device_type(device_type):
        return jsonify({"error": "Le type d'équipement est trop long."}), 400

    device = device_store.add(name, ip_address, device_type)
    return jsonify(device.to_dict()), 201


@api_bp.route("/devices/<int:device_id>", methods=["DELETE"])
def delete_device(device_id):
    """Supprime un équipement de la liste de surveillance."""
    deleted = device_store.delete(device_id)
    if not deleted:
        return jsonify({"error": f"Aucun équipement avec l'id {device_id}."}), 404
    return jsonify({"message": "Équipement supprimé."}), 200


@api_bp.route("/devices/<int:device_id>/ping", methods=["GET"])
def ping_device(device_id):
    """Relance un ping immédiat sur un équipement précis."""
    device = device_store.get(device_id)
    if not device:
        return jsonify({"error": f"Aucun équipement avec l'id {device_id}."}), 404

    result = ping_host(device.ip_address)
    return jsonify({**device.to_dict(), **result}), 200
