import { useEffect, useState } from "react";

export default function Header({ total, onlineCount }) {
  const [now, setNow] = useState(new Date());

  useEffect(() => {
    const id = setInterval(() => setNow(new Date()), 1000);
    return () => clearInterval(id);
  }, []);

  const allOnline = total > 0 && onlineCount === total;

  return (
    <header className="app-header">
      <div className="app-header__title">
        <span className="app-header__pulse" aria-hidden="true" />
        <h1>NetPulse</h1>
      </div>
      <div className="app-header__status">
        <span
          className={`app-header__count ${
            allOnline ? "is-healthy" : "is-degraded"
          }`}
        >
          {onlineCount}/{total} en ligne
        </span>
        <time className="mono app-header__clock">
          {now.toLocaleTimeString("fr-FR")}
        </time>
      </div>
    </header>
  );
}
