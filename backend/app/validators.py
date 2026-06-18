import ipaddress

MAX_NAME_LENGTH = 64
MAX_TYPE_LENGTH = 32


def is_valid_ip(value: str) -> bool:
    """Vérifie que la valeur est une vraie adresse IPv4 ou IPv6.

    Important pour la sécurité : ip_address est ensuite transmise à la
    commande système 'ping'. Sans cette validation, un utilisateur
    malveillant pourrait envoyer une chaîne commençant par '-' pour
    injecter des options dans la commande ping (ex: "-c 999").
    """
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def is_valid_name(value: str) -> bool:
    """Vérifie qu'un nom d'équipement est non vide et de longueur raisonnable."""
    return 0 < len(value) <= MAX_NAME_LENGTH


def is_valid_device_type(value: str) -> bool:
    """Vérifie qu'un type d'équipement est de longueur raisonnable."""
    return len(value) <= MAX_TYPE_LENGTH
