"use strict";

const form = document.querySelector("#basicBootstrapForm");
const languagePicker = document.querySelector("#msdd");
const languageList = document.querySelector("#languages");
const selectedLanguages = new Set();
const countryPicker = document.querySelector(".select2-selection");
const search = document.querySelector(".select2-search__field");
const countryPanel = document.querySelector("#country-search");
const countryOptions = Array.from(countryPanel.querySelectorAll("[role=treeitem]"));
const country = document.querySelector("#country");
const password = document.querySelector("#firstpassword");
const confirmation = document.querySelector("#secondpassword");
const photo = document.querySelector("#imagesrc");
const preview = document.querySelector("#imagetrgt");
let photoReader;

function setExpanded(button, panel, open) {
  panel.hidden = !open;
  button.setAttribute("aria-expanded", String(open));
}

languagePicker.addEventListener("click", () => {
  setExpanded(languagePicker, languageList, languageList.hidden);
});
document.querySelector("h1").addEventListener("click", () => {
  setExpanded(languagePicker, languageList, false);
});
languageList.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", (event) => {
    event.preventDefault();
    const language = link.textContent.trim();
    if (selectedLanguages.has(language)) {
      selectedLanguages.delete(language);
    } else {
      selectedLanguages.add(language);
    }
    languagePicker.textContent = [...selectedLanguages].join(", ") || "Choose languages";
  });
});

countryPicker.addEventListener("click", () => {
  setExpanded(countryPicker, countryPanel, countryPanel.hidden);
  if (!countryPanel.hidden) search.focus();
});
search.addEventListener("input", () => {
  const query = search.value.trim().toLowerCase();
  countryOptions.forEach((option) => {
    option.hidden = !option.textContent.toLowerCase().includes(query);
  });
});
countryOptions.forEach((option) => {
  option.addEventListener("click", () => {
    country.value = option.textContent.trim();
    countryPicker.textContent = country.value;
    setExpanded(countryPicker, countryPanel, false);
  });
});

function validatePassword() {
  const validPassword = /^(?=.*[A-Za-z])(?=.*[0-9])(?=.*[^A-Za-z0-9]).{8,}$/.test(password.value);
  password.setCustomValidity(password.value && !validPassword ? "Choose a stronger password" : "");
  confirmation.setCustomValidity(
    confirmation.value && password.value !== confirmation.value ? "Passwords dont match" : "",
  );
}

[password, confirmation].forEach((input) => input.addEventListener("input", validatePassword));

function clearPreview() {
  if (photoReader?.readyState === FileReader.LOADING) photoReader.abort();
  preview.removeAttribute("src");
  preview.hidden = true;
}
photo.addEventListener("change", () => {
  clearPreview();
  const [file] = photo.files;
  if (!file || !file.type.startsWith("image/")) return;
  photoReader = new FileReader();
  photoReader.addEventListener("load", (event) => {
    preview.src = event.target.result;
    preview.hidden = false;
  });
  photoReader.readAsDataURL(file);
});

form.addEventListener("reset", () => {
  selectedLanguages.clear();
  languagePicker.textContent = "Choose languages";
  setExpanded(languagePicker, languageList, false);
  countryPicker.textContent = "Search a country";
  country.value = "";
  search.value = "";
  countryOptions.forEach((option) => { option.hidden = false; });
  setExpanded(countryPicker, countryPanel, false);
  password.setCustomValidity("");
  confirmation.setCustomValidity("");
  clearPreview();
});
