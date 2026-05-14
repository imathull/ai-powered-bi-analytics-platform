const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

async function request(path, { token, method = "GET", body, headers = {} } = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method,
    headers: {
      ...(body instanceof FormData ? {} : { "Content-Type": "application/json" }),
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...headers
    },
    body: body instanceof FormData ? body : body ? JSON.stringify(body) : undefined
  });

  if (!response.ok) {
    let message = "Request failed";
    try {
      const payload = await response.json();
      message = payload.detail || message;
    } catch {
      message = response.statusText || message;
    }
    throw new Error(message);
  }

  return response.json();
}

export async function login(email, password) {
  const form = new URLSearchParams();
  form.append("username", email);
  form.append("password", password);

  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: form
  });

  if (!response.ok) {
    throw new Error("Invalid email or password");
  }

  return response.json();
}

export function getMe(token) {
  return request("/auth/me", { token });
}

export function getSummary(token) {
  return request("/analytics/summary", { token });
}

export function getForecast(token) {
  return request("/analytics/forecast", { token });
}

export function getInsights(token) {
  return request("/analytics/insights", { token });
}

export function getChurnRisk(token) {
  return request("/analytics/churn-risk", { token });
}

export function getUploads(token) {
  return request("/uploads", { token });
}

export async function uploadSalesFile(token, file) {
  const form = new FormData();
  form.append("file", file);
  return request("/uploads", { token, method: "POST", body: form });
}

export async function downloadReport(token, kind) {
  const response = await fetch(`${API_BASE_URL}/reports/${kind}`, {
    headers: { Authorization: `Bearer ${token}` }
  });

  if (!response.ok) {
    throw new Error("Report generation failed");
  }

  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = kind === "pdf" ? "executive_report.pdf" : "analytics_export.xlsx";
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  URL.revokeObjectURL(url);
}

export function getCurrency(token) {
  return request("/integrations/currency?base=USD", { token });
}

export function getWeather(token) {
  return request("/integrations/weather", { token });
}

