export default function StatusBadge({ isUp }) {
  return (
    <span className={`status-badge ${isUp ? "is-up" : "is-down"}`}>
      <span className="status-dot" aria-hidden="true" />
      {isUp ? "En ligne" : "Hors ligne"}
    </span>
  );
}
