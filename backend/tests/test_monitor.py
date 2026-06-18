import subprocess

from app.monitor import ping_host


class FakeCompletedProcess:
    """Simule le résultat de subprocess.run, sans vraiment lancer de ping."""
    def __init__(self, returncode):
        self.returncode = returncode


def test_ping_host_when_device_responds(monkeypatch):
    """Simule un équipement qui répond correctement au ping."""
    monkeypatch.setattr(
        subprocess, "run", lambda *a, **k: FakeCompletedProcess(returncode=0)
    )

    result = ping_host("8.8.8.8")

    assert result["is_up"] is True
    assert result["latency_ms"] is not None


def test_ping_host_when_device_does_not_respond(monkeypatch):
    """Simule un équipement éteint ou injoignable (code de retour != 0)."""
    monkeypatch.setattr(
        subprocess, "run", lambda *a, **k: FakeCompletedProcess(returncode=1)
    )

    result = ping_host("10.255.255.1")

    assert result["is_up"] is False
    assert result["latency_ms"] is None


def test_ping_host_when_request_times_out(monkeypatch):
    """Simule un timeout réseau (équipement ne répond pas dans le délai)."""
    def fake_run(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd="ping", timeout=2)

    monkeypatch.setattr(subprocess, "run", fake_run)

    result = ping_host("192.0.2.1")

    assert result["is_up"] is False
    assert result["latency_ms"] is None
