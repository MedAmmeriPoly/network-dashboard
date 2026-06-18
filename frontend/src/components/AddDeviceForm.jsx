import { useState } from "react";

const TYPES = [
  { value: "router", label: "Routeur" },
  { value: "switch", label: "Switch" },
  { value: "server", label: "Serveur" },
  { value: "dns", label: "DNS" },
  { value: "unknown", label: "Autre" },
];

export default function AddDeviceForm({ onAdd }) {
  const [name, setName] = useState("");
  const [ip, setIp] = useState("");
  const [type, setType] = useState("router");
  const [error, setError] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);
    setIsSubmitting(true);
    try {
      await onAdd({ name, ip_address: ip, device_type: type });
      setName("");
      setIp("");
      setType("router");
    } catch (err) {
      setError(err.message);
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <form className="add-device-form" onSubmit={handleSubmit}>
      <div className="add-device-form__fields">
        <label>
          Nom
          <input
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="Routeur Salle 2"
            required
          />
        </label>
        <label>
          Adresse IP
          <input
            className="mono"
            value={ip}
            onChange={(e) => setIp(e.target.value)}
            placeholder="192.168.1.1"
            required
          />
        </label>
        <label>
          Type
          <select value={type} onChange={(e) => setType(e.target.value)}>
            {TYPES.map((t) => (
              <option key={t.value} value={t.value}>
                {t.label}
              </option>
            ))}
          </select>
        </label>
        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Ajout..." : "Ajouter"}
        </button>
      </div>
      {error && <p className="add-device-form__error">{error}</p>}
    </form>
  );
}
