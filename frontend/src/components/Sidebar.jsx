import {
  BarChart3,
  BrainCircuit,
  FileText,
  LayoutDashboard,
  LogOut,
  Settings,
  UploadCloud
} from "lucide-react";

const navItems = [
  { id: "dashboard", label: "Dashboard", icon: LayoutDashboard },
  { id: "upload", label: "Upload Data", icon: UploadCloud },
  { id: "insights", label: "AI Insights", icon: BrainCircuit },
  { id: "reports", label: "Reports", icon: FileText },
  { id: "settings", label: "Settings", icon: Settings }
];

export default function Sidebar({ activePage, setActivePage, user, onLogout }) {
  return (
    <aside className="sidebar">
      <div className="brand-block">
        <div className="brand-mark">
          <BarChart3 size={24} />
        </div>
        <div>
          <strong>AI Powered BI</strong>
          <span>Analytics Platform</span>
        </div>
      </div>

      <nav className="nav-list" aria-label="Main navigation">
        {navItems.map((item) => {
          const Icon = item.icon;
          return (
            <button
              className={`nav-item ${activePage === item.id ? "active" : ""}`}
              key={item.id}
              onClick={() => setActivePage(item.id)}
              type="button"
            >
              <Icon size={18} />
              <span>{item.label}</span>
            </button>
          );
        })}
      </nav>

      <div className="user-panel">
        <div className="avatar">{user?.full_name?.slice(0, 1) || "A"}</div>
        <div className="user-meta">
          <strong>{user?.full_name || "Analyst"}</strong>
          <span>{user?.role || "analyst"}</span>
        </div>
        <button className="icon-button" onClick={onLogout} type="button" aria-label="Log out" title="Log out">
          <LogOut size={18} />
        </button>
      </div>
    </aside>
  );
}
