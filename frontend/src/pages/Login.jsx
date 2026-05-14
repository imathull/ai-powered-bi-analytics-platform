import { BarChart3, Lock, Mail } from "lucide-react";
import { useState } from "react";
import { login } from "../lib/api.js";

export default function Login({ onLogin }) {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("admin123");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setError("");
    try {
      const payload = await login(email, password);
      onLogin(payload);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="login-shell">
      <section className="login-visual">
        <div className="login-brand">
          <div className="brand-mark large">
            <BarChart3 size={30} />
          </div>
          <div>
            <span>AI Powered BI</span>
            <strong>Analytics Platform</strong>
          </div>
        </div>
        <div className="login-metrics">
          <div>
            <span>Total revenue</span>
            <strong>₹1.06Cr</strong>
          </div>
          <div>
            <span>Profit margin</span>
            <strong>34.9%</strong>
          </div>
          <div>
            <span>Forecast slope</span>
            <strong>+₹24K</strong>
          </div>
        </div>
      </section>

      <section className="login-card" aria-label="Sign in">
        <div className="form-heading">
          <span className="eyebrow">Secure Workspace</span>
          <h1>Sign in</h1>
        </div>
        <form onSubmit={handleSubmit}>
          <label>
            Email
            <span className="input-shell">
              <Mail size={17} />
              <input value={email} onChange={(event) => setEmail(event.target.value)} type="email" required />
            </span>
          </label>
          <label>
            Password
            <span className="input-shell">
              <Lock size={17} />
              <input
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                type="password"
                required
              />
            </span>
          </label>
          {error ? <p className="form-error">{error}</p> : null}
          <button className="primary-button" disabled={loading} type="submit">
            <Lock size={17} />
            {loading ? "Signing in" : "Sign in"}
          </button>
        </form>
      </section>
    </main>
  );
}
