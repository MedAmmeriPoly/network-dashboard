from dataclasses import dataclass


@dataclass
class Device:
    """Représente un équipement réseau à surveiller (routeur, switch, serveur...)."""

    id: int
    name: str
    ip_address: str
    device_type: str = "unknown"  # ex: router, switch, server, dns

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "ip_address": self.ip_address,
            "device_type": self.device_type,
        }
