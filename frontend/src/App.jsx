import { useEffect, useState } from "react";

const API_BASE = "http://localhost:8000";

export default function App() {
  const [materials, setMaterials] = useState([]);

  useEffect(() => {
    fetch(`${API_BASE}/catalog/materials`)
      .then((res) => res.json())
      .then(setMaterials)
      .catch(() => setMaterials([]));
  }, []);

  return (
    <main style={{ maxWidth: 960, margin: "40px auto", fontFamily: "system-ui, sans-serif" }}>
      <h1>Landscape Budget Agent</h1>
      <p>MVP scaffold ready: frontend + backend + sqlite + AI-ready API shape.</p>
      <h2>Material Catalog</h2>
      <ul>
        {materials.map((m) => (
          <li key={m.id}>
            {m.category} - {m.name} ({m.unit}) ${m.cost_min} - ${m.cost_max}
          </li>
        ))}
      </ul>
    </main>
  );
}
