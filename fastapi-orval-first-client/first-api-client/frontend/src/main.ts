import { getGreeting } from "./generated/greeting";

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
