def test_list_devices_returns_seeded_devices(client):
    response = client.get("/api/devices")

    assert response.status_code == 200
    devices = response.get_json()
    assert len(devices) == 3
    names = [d["name"] for d in devices]
    assert "Google DNS" in names
    assert "Cloudflare DNS" in names
    assert "Localhost" in names

    # chaque device doit avoir un statut de ping, même si le réseau ne répond pas
    for device in devices:
        assert "is_up" in device
        assert "latency_ms" in device


def test_add_device_success(client):
    payload = {
        "name": "Switch Salle A",
        "ip_address": "192.168.1.10",
        "device_type": "switch",
    }
    response = client.post("/api/devices", json=payload)

    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Switch Salle A"
    assert data["ip_address"] == "192.168.1.10"

    # le nouvel équipement doit apparaître dans la liste
    devices = client.get("/api/devices").get_json()
    assert any(d["name"] == "Switch Salle A" for d in devices)


def test_add_device_missing_fields_returns_400(client):
    response = client.post("/api/devices", json={"name": "Sans IP"})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_delete_existing_device(client):
    response = client.delete("/api/devices/1")
    assert response.status_code == 200

    devices = client.get("/api/devices").get_json()
    ids = [d["id"] for d in devices]
    assert 1 not in ids


def test_delete_nonexistent_device_returns_404(client):
    response = client.delete("/api/devices/999")
    assert response.status_code == 404


def test_ping_nonexistent_device_returns_404(client):
    response = client.get("/api/devices/999/ping")
    assert response.status_code == 404


def test_ping_existing_device_returns_status(client):
    response = client.get("/api/devices/1/ping")

    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert "is_up" in data


def test_add_device_with_invalid_ip_returns_400(client):
    """Sécurité : une IP mal formée (ou une tentative d'injection d'argument
    comme '-c 999') doit être rejetée avant d'atteindre la commande ping."""
    payload = {"name": "Suspect", "ip_address": "-c 999 8.8.8.8"}
    response = client.post("/api/devices", json=payload)

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_add_device_with_too_long_name_returns_400(client):
    payload = {"name": "x" * 100, "ip_address": "192.168.1.1"}
    response = client.post("/api/devices", json=payload)

    assert response.status_code == 400
