const API_URL = import.meta.env.VITE_API_URL || "http://localhost:5000/api";

export async function fetchDevices() {
  const res = await fetch(`${API_URL}/devices`);
  if (!res.ok) {
    throw new Error("Impossible de récupérer la liste des équipements.");
  }
  return res.json();
}

export async function addDevice(device) {
  const res = await fetch(`${API_URL}/devices`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(device),
  });
  if (!res.ok) {
    const data = await res.json().catch(() => ({}));
    throw new Error(data.error || "Impossible d'ajouter cet équipement.");
  }
  return res.json();
}

export async function deleteDevice(id) {
  const res = await fetch(`${API_URL}/devices/${id}`, { method: "DELETE" });
  if (!res.ok) {
    throw new Error("Impossible de supprimer cet équipement.");
  }
  return res.json();
}
