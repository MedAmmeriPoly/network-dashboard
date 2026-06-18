from threading import Lock
from typing import Optional

from .models import Device


class DeviceStore:
    """Stockage en mémoire des équipements réseau à surveiller.

    NOTE PEDAGOGIQUE : les données sont perdues si on redémarre le serveur.
    Pour aller plus loin, on pourrait remplacer ceci par SQLite ou
    PostgreSQL sans changer le reste de l'application (même interface :
    add / get_all / get / delete).
    """

    def __init__(self):
        self._lock = Lock()
        self._next_id = 1
        self._devices: dict[int, Device] = {}
        self._seed()

    def _seed(self):
        """Quelques équipements réels pré-chargés pour la démo."""
        defaults = [
            ("Google DNS", "8.8.8.8", "dns"),
            ("Cloudflare DNS", "1.1.1.1", "dns"),
            ("Localhost", "127.0.0.1", "server"),
        ]
        for name, ip, dtype in defaults:
            self.add(name, ip, dtype)

    def add(self, name: str, ip_address: str, device_type: str = "unknown") -> Device:
        with self._lock:
            device = Device(
                id=self._next_id,
                name=name,
                ip_address=ip_address,
                device_type=device_type,
            )
            self._devices[device.id] = device
            self._next_id += 1
            return device

    def get_all(self) -> list[Device]:
        return list(self._devices.values())

    def get(self, device_id: int) -> Optional[Device]:
        return self._devices.get(device_id)

    def delete(self, device_id: int) -> bool:
        with self._lock:
            return self._devices.pop(device_id, None) is not None

    def reset(self):
        """Vide le store et recharge les données de démo (utile pour les tests)."""
        with self._lock:
            self._devices.clear()
            self._next_id = 1
        self._seed()


# Instance unique partagée par toute l'application (pattern singleton simple)
device_store = DeviceStore()
