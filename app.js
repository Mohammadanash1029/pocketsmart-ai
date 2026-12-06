const form = document.getElementById("recommendation-form");
const button = document.getElementById("submit-button");
const emptyState = document.getElementById("empty-state");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const source = document.getElementById("source");
const errorBox = document.getElementById("error");

function show(el) { el.classList.remove("hidden"); }
function hide(el) { el.classList.add("hidden"); }

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  hide(emptyState); hide(result); hide(source); hide(errorBox); show(loading);
  button.disabled = true;
  button.textContent = "Creating your plan…";

  const payload = {
    budget: document.getElementById("budget").value,
    category: document.getElementById("category").value,
    requirements: document.getElementById("requirements").value.trim()
  };

  try {
    const response = await fetch("/api/recommend", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    result.textContent = data.recommendation;
    source.textContent = "Recommendation source: " + data.source;
    show(result); show(source);
  } catch (error) {
    errorBox.textContent = error.message || "Unable to generate a recommendation. Please try again.";
    show(errorBox);
  } finally {
    hide(loading);
    button.disabled = false;
    button.innerHTML = 'Generate my smart plan <span aria-hidden="true">→</span>';
  }
});
