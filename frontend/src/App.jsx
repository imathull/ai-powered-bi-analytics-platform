import { useCallback, useEffect, useState } from "react";
import Sidebar from "./components/Sidebar.jsx";
import { getChurnRisk, getForecast, getInsights, getMe, getSummary } from "./lib/api.js";
import { demoChurnRisk, demoForecast, demoInsights, demoSummary } from "./lib/demoData.js";
import Dashboard from "./pages/Dashboard.jsx";
import Insights from "./pages/Insights.jsx";
import Login from "./pages/Login.jsx";
import Reports from "./pages/Reports.jsx";
import Settings from "./pages/Settings.jsx";
import Upload from "./pages/Upload.jsx";

export default function App() {
  const [token, setToken] = useState(() => localStorage.getItem("token") || "");
  const [user, setUser] = useState(() => {
    const stored = localStorage.getItem("user");
    return stored ? JSON.parse(stored) : null;
  });
  const [activePage, setActivePage] = useState("dashboard");
  const [summary, setSummary] = useState(demoSummary);
  const [forecast, setForecast] = useState(demoForecast);
  const [insights, setInsights] = useState(demoInsights);
  const [churnRisk, setChurnRisk] = useState(demoChurnRisk);
  const [loading, setLoading] = useState(false);

  const refreshAnalytics = useCallback(async () => {
    if (!token) return;
    setLoading(true);
    const [summaryResult, forecastResult, insightsResult, churnResult] = await Promise.allSettled([
      getSummary(token),
      getForecast(token),
      getInsights(token),
      getChurnRisk(token)
    ]);

    setSummary(summaryResult.status === "fulfilled" ? summaryResult.value : demoSummary);
    setForecast(forecastResult.status === "fulfilled" ? forecastResult.value : demoForecast);
    setInsights(insightsResult.status === "fulfilled" ? insightsResult.value.insights || demoInsights : demoInsights);
    setChurnRisk(churnResult.status === "fulfilled" ? churnResult.value.customers || demoChurnRisk : demoChurnRisk);
    setLoading(false);
  }, [token]);

  useEffect(() => {
    if (!token) return;
    getMe(token)
      .then((payload) => {
        setUser(payload);
        localStorage.setItem("user", JSON.stringify(payload));
      })
      .catch(() => {});
    refreshAnalytics();
  }, [token, refreshAnalytics]);

  function handleLogin(payload) {
    setToken(payload.access_token);
    setUser(payload.user);
    localStorage.setItem("token", payload.access_token);
    localStorage.setItem("user", JSON.stringify(payload.user));
  }

  function handleLogout() {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    setToken("");
    setUser(null);
    setActivePage("dashboard");
  }

  if (!token) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <div className="app-shell">
      <Sidebar activePage={activePage} onLogout={handleLogout} setActivePage={setActivePage} user={user} />
      <main className="content-shell">
        {activePage === "dashboard" ? <Dashboard forecast={forecast} loading={loading} summary={summary} /> : null}
        {activePage === "upload" ? <Upload onUploaded={refreshAnalytics} token={token} /> : null}
        {activePage === "insights" ? <Insights churnRisk={churnRisk} insights={insights} /> : null}
        {activePage === "reports" ? <Reports token={token} /> : null}
        {activePage === "settings" ? <Settings user={user} /> : null}
      </main>
    </div>
  );
}
