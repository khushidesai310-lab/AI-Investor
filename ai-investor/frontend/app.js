/* ============================================================
   app.js — shared across every page (login, signup, questionnaire
   parts, dashboard). Handles API calls and the auth token.
   ============================================================ */

const API_BASE = ""; // same-origin, Flask serves both frontend + API

const Auth = {
  getToken() { return localStorage.getItem("ai_investor_token"); },
  setToken(t) { localStorage.setItem("ai_investor_token", t); },
  clear() { localStorage.removeItem("ai_investor_token"); },
  getUser() {
    const raw = localStorage.getItem("ai_investor_user");
    return raw ? JSON.parse(raw) : null;
  },
  setUser(u) { localStorage.setItem("ai_investor_user", JSON.stringify(u)); },
};

async function apiCall(path, { method = "GET", body = null, auth = false } = {}) {
  const headers = { "Content-Type": "application/json" };
  if (auth) {
    const token = Auth.getToken();
    if (!token) {
      window.location.href = "login.html";
      return null;
    }
    headers["Authorization"] = `Bearer ${token}`;
  }
  const res = await fetch(API_BASE + path, {
    method,
    headers,
    body: body ? JSON.stringify(body) : null,
  });
  const data = await res.json().catch(() => ({ success: false, error: "Unexpected server response." }));
  if (res.status === 401 && auth) {
    Auth.clear();
    window.location.href = "login.html";
    return null;
  }
  return { status: res.status, ...data };
}

function requireAuthOrRedirect() {
  if (!Auth.getToken()) {
    window.location.href = "login.html";
  }
}

function showMessage(el, text, type = "error") {
  el.textContent = text;
  el.classList.remove("show");
  void el.offsetWidth; // restart animation
  el.classList.add("show");
  el.className = (type === "error" ? "error-msg" : "success-msg") + " show";
}

/* Password strength UI, shared by signup.html */
function evaluatePasswordStrength(password) {
  let score = 0;
  if (password.length >= 10) score++;
  if (/[A-Z]/.test(password)) score++;
  if (/[a-z]/.test(password)) score++;
  if (/[0-9]/.test(password)) score++;
  if (/[^A-Za-z0-9]/.test(password)) score++;
  return score; // 0-5
}

function renderStrengthMeter(containerEl, hintEl, password) {
  const score = evaluatePasswordStrength(password);
  const bars = containerEl.querySelectorAll("div");
  const colors = ["#eb6b5e", "#eb6b5e", "#d4a857", "#d4a857", "#6fcf97"];
  bars.forEach((bar, i) => {
    bar.style.background = i < score ? colors[Math.min(score - 1, 4)] : "#29354a";
  });
  const labels = ["Very weak", "Weak", "Fair", "Good", "Strong"];
  hintEl.textContent = password ? `Strength: ${labels[Math.max(score - 1, 0)]}` : "Use 10+ characters with upper, lower, number & symbol.";
}
