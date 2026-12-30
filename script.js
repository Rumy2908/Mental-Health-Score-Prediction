const form = document.querySelector("#signal-form");
const errorBox = document.querySelector("#form-error");
const submitButton = document.querySelector("#submit-button");
const scoreValue = document.querySelector("#score-value");
const scoreLabel = document.querySelector("#signal-label");
const resultCopy = document.querySelector("#result-copy");
const gaugeDot = document.querySelector("#gauge-dot");

function placeGaugeDot(score) {
  const angle = Math.PI - (Math.max(0, Math.min(10, score)) / 10) * Math.PI;
  const radius = 75;
  gaugeDot.setAttribute("cx", String(100 + radius * Math.cos(angle)));
  gaugeDot.setAttribute("cy", String(125 - radius * Math.sin(angle)));
}

function describeScore(score) {
  if (score < 4) {
    return ["Score: needs care", "Your recent rhythm may feel demanding. A little rest and support could help."];
  }
  if (score < 7) {
    return ["Score: balanced", "Your rhythm looks fairly steady, with some room to recover and reset."];
  }
  return ["Score: steady", "Your habits point to a steadier rhythm. Keep making room for rest and connection."];
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.textContent = "";
  submitButton.disabled = true;
  submitButton.textContent = "Calculating…";

  const values = Object.fromEntries(new FormData(form).entries());
  for (const key of ["age", "daily_unlocks"]) values[key] = Number.parseInt(values[key], 10);
  for (const key of ["avg_daily_usage_hours", "study_hours", "physical_activity_hours", "sleep_hours_per_night"]) {
    values[key] = Number.parseFloat(values[key]);
  }

  try {
    const response = await fetch("/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(values),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.detail || "Could not calculate your score. Please try again.");

    const score = Number(result.predicted_mental_health_score);
    scoreValue.textContent = score.toFixed(2);
    [scoreLabel.textContent, resultCopy.textContent] = describeScore(score);
    placeGaugeDot(score);
  } catch (error) {
    errorBox.textContent = error.message.includes("Failed to fetch")
      ? "Can't reach the prediction service. Refresh the page and try again."
      : error.message;
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Get my score";
  }
});

document.querySelector("#reset-button").addEventListener("click", () => {
  form.requestSubmit();
});

placeGaugeDot(5);
form.requestSubmit();
