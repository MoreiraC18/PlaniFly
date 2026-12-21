(function () {
  "use strict";

  const THEME_KEY = "planifly_theme";

  function setTheme(theme) {
    document.documentElement.dataset.theme = theme;
    document.documentElement.classList.toggle("dark", theme === "dark");
    localStorage.setItem(THEME_KEY, theme);

    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.textContent = theme === "dark" ? "CL" : "OS";
      button.title = theme === "dark" ? "Cambiar a modo claro" : "Cambiar a modo oscuro";
    });
  }

  function bindTheme() {
    const saved = localStorage.getItem(THEME_KEY);
    const preferred = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    setTheme(saved || preferred);

    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.addEventListener("click", () => {
        setTheme(document.documentElement.dataset.theme === "dark" ? "light" : "dark");
      });
    });
  }

  function bindMenu() {
    const menuToggle = document.getElementById("menuToggle");
    const main = document.querySelector(".main");

    menuToggle?.addEventListener("click", (event) => {
      event.stopPropagation();
      document.body.classList.toggle("nav-open");
    });

    main?.addEventListener("click", () => document.body.classList.remove("nav-open"));
  }

  function bindLoginFill() {
    document.querySelectorAll("[data-fill-login]").forEach((button) => {
      button.addEventListener("click", () => {
        const username = document.getElementById("id_username");
        const password = document.getElementById("id_password");
        if (username) username.value = button.dataset.username || "";
        if (password) password.value = button.dataset.password || "";
      });
    });
  }

  document.addEventListener("DOMContentLoaded", () => {
    bindTheme();
    bindMenu();
    bindLoginFill();
  });
})();
