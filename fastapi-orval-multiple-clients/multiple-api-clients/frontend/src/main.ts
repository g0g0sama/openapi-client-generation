import { getGreeting } from "./generated/greeting";
import { getV1Forecast } from "./generated/weather/forecast";

const form = document.querySelector<HTMLFormElement>("#greeting-form")!;
const nameInput = document.querySelector<HTMLInputElement>("#name")!;
const result = document.querySelector<HTMLParagraphElement>("#result")!;

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  result.textContent = "Loading…";

  try {
    const response = await getGreeting({ name: nameInput.value });

    if (response.status === 200) {
      result.textContent = response.data.message;
    } else {
      result.textContent = `Request failed (HTTP ${response.status})`;
    }
  } catch {
    result.textContent = "Could not reach the API.";
  }
});


const weatherButton = document.querySelector<HTMLButtonElement>("#weather-button")!;
const weatherResult = document.querySelector<HTMLParagraphElement>("#weather-result")!;

weatherButton.addEventListener("click", async () => {
  weatherButton.disabled = true;
  weatherResult.textContent = "Loading…";

  try {
    const response = await getV1Forecast({
      latitude: "39.93",
      longitude: "32.86",
      current: ["temperature_2m"],
    });

    if (response.status === 200) {
      const temperature = response.data.current?.temperature_2m;
      const unit = response.data.current_units?.temperature_2m ?? "°C";
      weatherResult.textContent = typeof temperature === "number"
        ? `Ankara: ${temperature} ${unit}`
        : "Current temperature unavailable.";
    } else {
      weatherResult.textContent = `Request failed (HTTP ${response.status})`;
    }
  } catch {
    weatherResult.textContent = "Could not reach the weather API.";
  } finally {
    weatherButton.disabled = false;
  }
});
