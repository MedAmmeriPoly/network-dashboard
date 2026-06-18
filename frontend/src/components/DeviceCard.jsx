import StatusBadge from "./StatusBadge.jsx";

const TYPE_LABELS = {
  router: "Routeur",
  switch: "Switch",
  server: "Serveur",
  dns: "DNS",
  unknown: "Équipement",
};

export default function DeviceCard({ device, onDelete }) {
  const typeLabel = TYPE_LABELS[device.device_type] || device.device_type;

  return (
    <article className={`device-card ${device.is_up ? "is-up" : "is-down"}`}>
      <header className="device-card__header">
        <div>
          <h3>{device.name}</h3>
          <p className="device-card__type">{typeLabel}</p>
        </div>
        <StatusBadge isUp={device.is_up} />
      </header>

      <dl className="device-card__meta">
        <div>
          <dt>Adresse IP</dt>
          <dd className="mono">{device.ip_address}</dd>
        </div>
        <div>
          <dt>Latence</dt>
          <dd className="mono">
            {device.is_up ? `${device.latency_ms} ms` : "—"}
          </dd>
        </div>
      </dl>

      <button
        type="button"
        className="device-card__delete"
        onClick={() => onDelete(device.id)}
      >
        Retirer
      </button>
    </article>
  );
}
