import { useState } from "react";

export function SearchBox() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<string[] | null>(null);

  async function search() {
    const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
    const body: { results: string[] } = await response.json();
    setResults(body.results);
  }

  return (
    <div>
      <input type="search" value={query} onChange={(e) => setQuery(e.target.value)} />
      <button onClick={search}>Search</button>
      {results && (
        <ul>
          {results.map((name) => (
            <li key={name}>{name}</li>
          ))}
        </ul>
      )}
    </div>
  );
}
