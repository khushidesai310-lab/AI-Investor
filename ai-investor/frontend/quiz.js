/* quiz.js - dynamic questionnaire renderer with hints, language support */

const NEXT_PAGE_MAP = {
  part1_identity:  "questionnaire_part2.html",
  part2_finances:  "questionnaire_part3.html",
  part3_goals:     "questionnaire_part4.html",
  part4_risk:      "questionnaire_part5.html",
  part5_preferences: "dashboard.html",
};

const PREV_PAGE_MAP = {
  part1_identity:    null,
  part2_finances:    "questionnaire_part1.html",
  part3_goals:       "questionnaire_part2.html",
  part4_risk:        "questionnaire_part3.html",
  part5_preferences: "questionnaire_part4.html",
};

function buildLangSwitcher() {
  const current = getLang();
  const wrap = document.getElementById("langSwitcher");
  if (!wrap) return;
  wrap.innerHTML = "";
  [["en","EN"],["hi","हिं"],["es","ES"],["fr","FR"]].forEach(([code, label]) => {
    const btn = document.createElement("button");
    btn.className = "lang-btn" + (code === current ? " active" : "");
    btn.textContent = label;
    btn.addEventListener("click", () => {
      setLanguage(code);
      wrap.querySelectorAll(".lang-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      initQuizPage(window._currentPartKey);
    });
    wrap.appendChild(btn);
  });
}

async function initQuizPage(partKey) {
  window._currentPartKey = partKey;
  requireAuthOrRedirect();

  const lang = "en";
  const result = await apiCall(`/api/questionnaire/${partKey}?lang=${lang}`);
  if (!result || !result.success) {
    document.getElementById("quizCard").innerHTML = "<p>Could not load this step. Please refresh.</p>";
    return;
  }

  document.getElementById("quizTitle").textContent = result.title;
  const subEl = document.getElementById("quizSub");
  if (subEl) subEl.textContent = result.subtitle || "";

  document.getElementById("progressFill").style.width =
    `${(result.step / result.total_steps) * 100}%`;
  document.getElementById("stepLabel").textContent =
    `${"Step"} ${result.step} ${"of"} ${result.total_steps}`;

  const profileResult = await apiCall("/api/profile", { auth: true });
  const savedAnswers = (profileResult && profileResult.profile) || {};

  const form = document.getElementById("quizForm");
  form.innerHTML = "";

  result.questions.forEach(q => {
    const wrapper = document.createElement("div");
    wrapper.className = "field";

    const label = document.createElement("label");
    label.textContent = q.label;
    label.setAttribute("for", q.id);
    wrapper.appendChild(label);

    if (q.hint) {
      const hint = document.createElement("div");
      hint.className = "field-hint";
      hint.textContent = "i  " + q.hint;
      wrapper.appendChild(hint);
    }

    if (q.type === "select") {
      const input = document.createElement("select");
      input.id = q.id; input.name = q.id;
      const blank = document.createElement("option");
      blank.value = ""; blank.textContent = "Select...";
      input.appendChild(blank);
      const optLabels = q.option_labels || {};
      q.options.forEach(opt => {
        const o = document.createElement("option");
        o.value = opt; // Always English value for storage and scoring
        o.textContent = optLabels[opt] || opt; // Show translated label
        if (savedAnswers[q.id] === opt) o.selected = true;
        input.appendChild(o);
      });
      wrapper.appendChild(input);
    } else if (q.type === "multiselect") {
      const row = document.createElement("div");
      row.className = "checkbox-row"; row.id = q.id;
      const saved = savedAnswers[q.id] || [];
      const optLabels = q.option_labels || {};
      q.options.forEach(opt => {
        const lbl = document.createElement("label");
        const cb = document.createElement("input");
        cb.type = "checkbox"; cb.value = opt; // Always English value
        cb.checked = saved.includes(opt);
        lbl.appendChild(cb);
        lbl.appendChild(document.createTextNode(" " + (optLabels[opt] || opt)));
        row.appendChild(lbl);
      });
      wrapper.appendChild(row);
    } else if (q.type === "number") {
      const input = document.createElement("input");
      input.type = "number"; input.id = q.id; input.name = q.id;
      if (q.min !== undefined) input.min = q.min;
      if (q.max !== undefined) input.max = q.max;
      input.value = savedAnswers[q.id] ?? "";
      // Special handling for age field - warn if under 18
      if (q.id === "age") {
        const ageWarning = document.createElement("div");
        ageWarning.id = "ageWarning";
        ageWarning.style.cssText = "display:none;margin-top:8px;padding:10px 14px;background:rgba(245,158,11,0.1);border-left:3px solid #f59e0b;border-radius:0 6px 6px 0;font-size:0.88rem;color:#f59e0b;";
        ageWarning.textContent = "For users under 18, we are unable to provide an investment plan. Please consult a parent or guardian who can help you get started with investing.";
        input.addEventListener("input", () => {
          const val = parseInt(input.value);
          ageWarning.style.display = (val > 0 && val < 18) ? "block" : "none";
        });
        wrapper.appendChild(input);
        wrapper.appendChild(ageWarning);
      } else {
        wrapper.appendChild(input);
      }
    } else {
      const input = document.createElement("input");
      input.type = "text"; input.id = q.id; input.name = q.id;
      input.value = savedAnswers[q.id] ?? "";
      wrapper.appendChild(input);
    }

    form.appendChild(wrapper);
  });

  const prevBtn = document.getElementById("prevBtn");
  const prevPage = PREV_PAGE_MAP[partKey];
  if (prevPage) {
    prevBtn.style.display = "inline-block";
    prevBtn.onclick = () => window.location.href = prevPage;
  } else {
    prevBtn.style.display = "none";
  }

  const nextBtn = document.getElementById("nextBtn");
  nextBtn.textContent = result.next_part ? "Continue" : "Generate My Plan";

  const submitForm = document.getElementById("quizSubmitForm");
  submitForm.onsubmit = async (e) => {
    e.preventDefault();

    // Validate required fields before saving
    const errors = [];
    result.questions.forEach(q => {
      // state, city, target_amount are optional
      const optional = ["state", "city", "target_amount"];
      if (optional.includes(q.id)) return;

      if (q.type === "multiselect") {
        const checked = document.querySelectorAll(`#${q.id} input:checked`);
        if (checked.length === 0) {
          errors.push(`Please select at least one option for: "${q.label}"`);
        }
      } else if (q.type === "select") {
        const el = document.getElementById(q.id);
        if (!el || !el.value) {
          errors.push(`Please select an answer for: "${q.label}"`);
        }
      } else if (q.type === "number") {
        const el = document.getElementById(q.id);
        if (!el || el.value === "" || el.value === null) {
          errors.push(`Please enter a number for: "${q.label}"`);
        }
      } else {
        const el = document.getElementById(q.id);
        if (!el || !el.value.trim()) {
          errors.push(`Please fill in: "${q.label}"`);
        }
      }
    });

    if (errors.length > 0) {
      const errorBox = document.getElementById("quizError");
      if (errorBox) {
        errorBox.textContent = errors[0]; // show first error
        errorBox.style.display = "block";
        errorBox.scrollIntoView({ behavior: "smooth", block: "center" });
      } else {
        alert(errors[0]);
      }
      return;
    }

    // Clear any previous error
    const errorBox = document.getElementById("quizError");
    if (errorBox) errorBox.style.display = "none";

    nextBtn.disabled = true;
    nextBtn.textContent = "Saving...";

    const answers = {};
    result.questions.forEach(q => {
      if (q.type === "multiselect") {
        answers[q.id] = Array.from(
          document.querySelectorAll(`#${q.id} input:checked`)
        ).map(c => c.value);
      } else {
        const el = document.getElementById(q.id);
        answers[q.id] = q.type === "number"
          ? (el.value === "" ? null : Number(el.value))
          : el.value;
      }
    });

    const res = await apiCall(`/api/questionnaire/${partKey}`, {
      method: "POST", auth: true, body: answers,
    });

    if (res && res.success) {
      window.location.href = NEXT_PAGE_MAP[partKey];
    } else {
      nextBtn.disabled = false;
      nextBtn.textContent = result.next_part ? "Continue" : "Generate My Plan";
      alert((res && res.error) || "Could not save. Please try again.");
    }
  };
}
