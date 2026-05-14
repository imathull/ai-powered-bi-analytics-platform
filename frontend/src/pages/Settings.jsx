import { Database, KeyRound, ShieldCheck, UserRound } from "lucide-react";

export default function Settings({ user }) {
  return (
    <div className="page-stack">
      <div className="page-title-row">
        <div>
          <span className="eyebrow">Workspace</span>
          <h1>User Settings</h1>
        </div>
      </div>

      <div className="settings-grid">
        <section className="settings-panel">
          <UserRound size={28} />
          <h2>Profile</h2>
          <dl>
            <dt>Name</dt>
            <dd>{user?.full_name || "Demo Admin"}</dd>
            <dt>Email</dt>
            <dd>{user?.email || "admin@example.com"}</dd>
          </dl>
        </section>
        <section className="settings-panel">
          <ShieldCheck size={28} />
          <h2>Role</h2>
          <dl>
            <dt>Access level</dt>
            <dd>{user?.role || "admin"}</dd>
            <dt>Status</dt>
            <dd>Active</dd>
          </dl>
        </section>
        <section className="settings-panel">
          <Database size={28} />
          <h2>Database</h2>
          <dl>
            <dt>Local default</dt>
            <dd>SQLite</dd>
            <dt>Cloud target</dt>
            <dd>PostgreSQL</dd>
          </dl>
        </section>
        <section className="settings-panel">
          <KeyRound size={28} />
          <h2>Security</h2>
          <dl>
            <dt>Auth</dt>
            <dd>JWT</dd>
            <dt>Password storage</dt>
            <dd>Hashed</dd>
          </dl>
        </section>
      </div>
    </div>
  );
}

