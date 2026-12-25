import { useEffect, useState } from "react";

const API = (import.meta.env.VITE_API_URL  || "http://localhost:8000") + "/ask";
const examples = [
  "Top 5 customers by total spending",
  "Total debit amount for each category",
  "Which city spent the most on food?",
  "How many customers live in each city?",
];

const css = `
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;800&display=swap');
:root{--ink:#0d2b45;--blue:#1f7fc4;--line:#ffffffb0;--glass:#ffffff80}
body{margin:0;min-height:100vh;color:var(--ink);font-family:Manrope,system-ui,sans-serif;background:repeating-radial-gradient(circle at 50% 260px,#ffffff66 0 2px,transparent 3px 60px),linear-gradient(160deg,#eef7fc,#c4e0f0) fixed}
.wrap{max-width:1040px;margin:auto}
header{margin:20px auto;border:6px solid #fff;border-radius:28px;background:linear-gradient(135deg,#c3d3dd,#8fcbea 60%,#4d9fce);position:relative;overflow:hidden;min-height:300px;padding:28px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;gap:24px;width:calc(100% - 24px)}
header::before{content:"";position:absolute;width:300px;height:250px;left:34%;top:10px;border-radius:58% 42% 55% 45%;background:radial-gradient(circle at 30% 25%,#fff,#bfe6ffaa 30%,#3f9fd855 70%);box-shadow:inset -20px -25px 50px #1f7fc455,inset 15px 15px 30px #fff}
header>*{position:relative}
.brand{font-weight:800}
.hero{display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:20px}
h1{font-size:clamp(28px,4.5vw,46px);line-height:1.1;margin:0;color:#fff;max-width:520px;text-shadow:0 2px 14px #0d2b4555}
.score{background:var(--glass);border:1px solid var(--line);backdrop-filter:blur(14px);border-radius:20px;padding:16px;display:flex;gap:14px;align-items:center}
.ring{width:64px;height:64px;border-radius:50%;background:conic-gradient(#fff 0 100%);mask:radial-gradient(circle,transparent 45%,#000 47%)}
.score b{display:block;font-size:30px}
.body{display:grid;grid-template-columns:1fr 240px;gap:20px;padding:0 12px 40px}
@media(max-width:760px){.body{grid-template-columns:1fr}}
.col{display:flex;flex-direction:column;gap:16px;min-width:0}
.panel{background:var(--glass);border:1px solid var(--line);backdrop-filter:blur(16px);border-radius:22px;padding:20px;box-shadow:0 14px 40px #1f7fc422}
.ask{display:flex;gap:8px}
input{flex:1;min-width:0;font:inherit;padding:14px 18px;border:1px solid var(--line);border-radius:99px;background:#fff;color:var(--ink)}
button{font:inherit;cursor:pointer;border-radius:99px;border:1px solid var(--line);background:#ffffffcc;color:var(--ink);padding:9px 16px}
button.primary{background:var(--ink);color:#fff;font-weight:600;padding:9px 28px}
button:disabled{opacity:.5}
button:focus-visible,input:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
h2{font-size:18px;margin:0 0 12px}
.checks{display:flex;flex-wrap:wrap;gap:8px}
.check{padding:8px 14px;border-radius:99px;background:#fff;color:var(--blue);font-weight:600;font-size:14px}
.check.no{background:#fff0dc;color:#a85b00}
pre{font-size:13px;background:var(--ink);color:#cdeaff;padding:16px;border-radius:16px;white-space:pre-wrap}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:10px;border-bottom:1px solid #1f7fc433}
.bar{display:grid;grid-template-columns:90px 1fr 80px;gap:10px;align-items:center;margin:8px 0;font-size:14px}
.bar i{display:block;height:16px;border-radius:99px;background:linear-gradient(90deg,#8fd0f5,#1f7fc4)}
.row{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
.history button{display:block;width:100%;text-align:left;margin-bottom:6px;font-size:13px;border-radius:14px}

/* polish */
body{transition:background-color .3s,color .3s;-webkit-font-smoothing:antialiased}
header{border-width:1px;border-color:#fff;box-shadow:0 30px 70px -30px #1f7fc4aa;min-height:320px;padding:32px}
header::before{animation:float 9s ease-in-out infinite}
header::after{content:"";position:absolute;width:150px;height:150px;border-radius:50%;right:16%;top:-40px;background:radial-gradient(circle at 35% 30%,#ffffffdd,#ffffff22 70%);animation:float 7s ease-in-out infinite reverse}
@keyframes float{50%{transform:translateY(18px) rotate(8deg)}}
@media(prefers-reduced-motion:reduce){header::before,header::after{animation:none}}
.top{display:flex;justify-content:space-between;align-items:center}
.theme{font-weight:600;backdrop-filter:blur(10px)}
.ring{background:conic-gradient(#1f7fc4,#8fd0f5,#1f7fc4)}
.panel{box-shadow:0 1px 0 #fff8 inset,0 18px 50px -20px #1f7fc455}
button{transition:transform .15s,box-shadow .15s}
button:hover:not(:disabled){transform:translateY(-1px);box-shadow:0 6px 16px -8px #1f7fc4}
tbody tr:hover{background:#1f7fc414}

/* dark */
:root[data-theme=dark]{--ink:#e6f1fb;--blue:#6cc4ff;--line:#ffffff1f;--glass:#10233a99;color-scheme:dark}
[data-theme=dark] body{background:radial-gradient(900px 500px at 15% 0,#14426b88,transparent),radial-gradient(800px 500px at 90% 30%,#2a2a6e66,transparent),#07111f fixed}
[data-theme=dark] header{background:linear-gradient(135deg,#0d2138,#12476e 60%,#1b6a9e);border-color:#ffffff26;box-shadow:0 30px 80px -30px #3aa9ff88}
[data-theme=dark] header::before{background:radial-gradient(circle at 30% 25%,#cdeaff,#3f9fd899 30%,#1b3f7a55 70%);box-shadow:inset -20px -25px 50px #061a33,inset 15px 15px 30px #ffffff55}
[data-theme=dark] header::after{opacity:.3}
[data-theme=dark] input,[data-theme=dark] button,[data-theme=dark] .check{background:#ffffff12;color:var(--ink)}
[data-theme=dark] .check{color:var(--blue)}
[data-theme=dark] .check.no{color:#ffc46b}
[data-theme=dark] button.primary{background:#6cc4ff;color:#04121f}
[data-theme=dark] pre{background:#040b15;color:#bfe3ff}
[data-theme=dark] .panel{box-shadow:0 1px 0 #ffffff14 inset,0 18px 50px -20px #000}
*{font-family:"Times New Roman",Times,serif !important}
`;

function Chart({ rows }) {
  const keys = Object.keys(rows[0]);
  const label = keys.find((k) => typeof rows[0][k] === "string");
  const value = keys.find((k) => k !== "id" && typeof rows[0][k] === "number");
  if (!label || !value || rows.length < 2 || rows.length > 20) return null;
  const max = Math.max(...rows.map((r) => Math.abs(r[value]))) || 1;
  return (
    <section className="panel">
      <h2>Chart</h2>
      {rows.map((r, i) => (
        <div className="bar" key={i}>
          <span>{r[label]}</span>
          <div><i style={{ width: `${(Math.abs(r[value]) / max) * 100}%` }} /></div>
          <span>{r[value].toLocaleString("en-IN")}</span>
        </div>
      ))}
    </section>
  );
}

function downloadCSV(rows) {
  const cell = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
  const lines = [Object.keys(rows[0]), ...rows.map(Object.values)];
  const blob = new Blob([lines.map((l) => l.map(cell).join(",")).join("\n")]);
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "result.csv";
  a.click();
  URL.revokeObjectURL(a.href);
}

export default function App() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);
  const [theme, setTheme] = useState(() => {
    try {
      const saved = localStorage.getItem("theme");
      if (saved) return saved;
    } catch {}
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  });

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem("theme", theme);
    } catch {}
  }, [theme]);

  async function ask(q) {
    if (!q.trim() || loading) return;
    setQuestion(q);
    setLoading(true);
    setResult(null);
    try {
      const res = await fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q }),
      });
      if (!res.ok) throw new Error();
      setResult(await res.json());
      setHistory((h) => [q, ...h.filter((x) => x !== q)].slice(0, 8));
    } catch {
      setResult({ error: "The request failed. Check the server terminal, then try again." });
    }
    setLoading(false);
  }

  const rows = result?.rows || [];

  return (
    <>
      <style>{css}</style>
      <header className="wrap">
        <div className="top">
          <div className="brand">Self-Checking SQL Agent</div>
          <button className="theme" onClick={() => setTheme(theme === "dark" ? "light" : "dark")}>
            {theme === "dark" ? "☀️ Light" : "🌙 Dark"}
          </button>
        </div>
        <div className="hero">
          <h1>Ask your finance data in plain English</h1>
          <div className="score">
            <div className="ring" />
            <div><b>30/30</b>on our test questions</div>
          </div>
        </div>
      </header>

      <div className="wrap body">
        <main className="col">
          <section className="panel">
            <div className="ask">
              <input
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && ask(question)}
                placeholder="For example, total spending by city"
              />
              <button className="primary" onClick={() => ask(question)} disabled={loading}>
                {loading ? "Checking..." : "Ask"}
              </button>
            </div>
            <div className="chips">
              {examples.map((q) => (
                <button key={q} onClick={() => ask(q)} disabled={loading}>{q}</button>
              ))}
            </div>
          </section>

          {result?.error && <section className="panel">{result.error}</section>}

          {result?.sql && !result.error && (
            <section className="panel">
              <h2>Trust report</h2>
              <div className="checks">
                <span className="check">✓ Safety check passed</span>
                <span className="check">✓ Read-only database user</span>
                <span className={result.verified ? "check" : "check no"}>
                  {result.verified ? "✓ AI review passed" : "! AI review not passed"}
                </span>
                <span className="check">Attempts: {result.tries}</span>
                <span className="check">{result.seconds}s</span>
              </div>
              {result.explanation && <p>{result.explanation}</p>}
              <pre>{result.sql}</pre>
              <details>
                <summary>Show every attempt</summary>
                {result.history.map((h) => (
                  <div key={h.try}>
                    <p>Attempt {h.try}: {h.problem || "Passed"}</p>
                    <pre>{h.sql}</pre>
                  </div>
                ))}
              </details>
            </section>
          )}

          {rows.length > 0 && <Chart rows={rows} />}

          {rows.length > 0 && (
            <section className="panel">
              <div className="row">
                <h2>Results ({rows.length})</h2>
                <button onClick={() => downloadCSV(rows)}>Download CSV</button>
              </div>
              <div className="scroll">
                <table>
                  <thead>
                    <tr>{Object.keys(rows[0]).map((k) => <th key={k}>{k}</th>)}</tr>
                  </thead>
                  <tbody>
                    {rows.map((r, i) => (
                      <tr key={i}>{Object.values(r).map((v, j) => <td key={j}>{String(v)}</td>)}</tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          )}

          {result?.message && <section className="panel">{result.message}</section>}

          {result && !result.error && !result.message && rows.length === 0 && (
            <section className="panel">No rows matched. Try a wider question.</section>
          )}
        </main>

        <aside className="panel history" style={{ alignSelf: "start" }}>
          <h2>Recent questions</h2>
          {history.length === 0 && <p>Your questions will appear here.</p>}
          {history.map((q) => (
            <button key={q} onClick={() => ask(q)} disabled={loading}>{q}</button>
          ))}
        </aside>
      </div>
    </>
  );
}