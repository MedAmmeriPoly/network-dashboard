import { useCallback, useEffect, useState } from "react";
import Header from "./components/Header.jsx";
import AddDeviceForm from "./components/AddDeviceForm.jsx";
import DeviceCard from "./components/DeviceCard.jsx";
import { fetchDevices, addDevice, deleteDevice } from "./api.js";

const POLL_INTERVAL_MS = 5000;

export default function App() {
  const [devices, setDevices] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState(null);

  const loadDevices = useCallback(async () => {
    try {
      const data = await fetchDevices();
      setDevices(data);
      setError(null);
    } catch {
      setError(
        "Impossible de joindre le serveur. Vérifie que le backend tourne sur http://localhost:5000."
      );
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    loadDevices();
    const id = setInterval(loadDevices, POLL_INTERVAL_MS);
    return () => clearInterval(id);
  }, [loadDevices]);

  async function handleAdd(device) {
    await addDevice(device);
    await loadDevices();
  }

  async function handleDelete(id) {
    await deleteDevice(id);
    await loadDevices();
  }

  const onlineCount = devices.filter((d) => d.is_up).length;

  return (
    <div className="app">
      <Header total={devices.length} onlineCount={onlineCount} />

      <main className="app-main">
        <AddDeviceForm onAdd={handleAdd} />

        {error && <p className="app-error">{error}</p>}

        {isLoading ? (
          <p className="app-loading">Chargement des équipements...</p>
        ) : devices.length === 0 ? (
          <p className="app-empty">
            Aucun équipement surveillé pour le moment. Ajoute-en un ci-dessus.
          </p>
        ) : (
          <div className="device-grid">
            {devices.map((device) => (
              <DeviceCard
                key={device.id}
                device={device}
                onDelete={handleDelete}
              />
            ))}
          </div>
        )}
      </main>
    </div>
  );
}
