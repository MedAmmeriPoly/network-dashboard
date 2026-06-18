import platform
import subprocess
import time


def ping_host(ip_address: str, timeout_ms: int = 2000) -> dict:
    """Envoie un vrai ping ICMP vers l'adresse IP donnée.

    Fonctionne aussi bien sous Windows que sous Linux/Mac : la commande
    système 'ping' n'a pas exactement les mêmes options selon l'OS.

    Retourne un dict : {"is_up": bool, "latency_ms": float | None}
    """
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", str(timeout_ms), ip_address]
    else:
        timeout_s = max(1, timeout_ms // 1000)
        command = ["ping", "-c", "1", "-W", str(timeout_s), ip_address]

    start = time.time()
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=(timeout_ms / 1000) + 1,
        )
        elapsed_ms = round((time.time() - start) * 1000, 1)
        is_up = result.returncode == 0

        return {
            "is_up": is_up,
            "latency_ms": elapsed_ms if is_up else None,
        }
    except subprocess.TimeoutExpired:
        return {"is_up": False, "latency_ms": None}
    except Exception:
        # Gestion d'erreur défensive : on ne casse jamais l'API à cause d'un ping
        return {"is_up": False, "latency_ms": None}
