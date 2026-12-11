"use strict";

(() => {
  const MAX_BIO = 300;
  const form = document.getElementById("profile-form");
  const button = document.getElementById("submit-btn");
  const statusBox = document.getElementById("status");
  const slot = document.getElementById("card-slot");
  const counter = document.getElementById("bio-counter");
  const fields = {
    name: document.getElementById("name"),
    bio: document.getElementById("bio"),
    image_url: document.getElementById("image_url"),
  };

  // Instant feedback only. The server repeats every check.
  function check(field, value) {
    const v = value.trim();
    if (field === "name") return v ? "" : "Enter your name.";
    if (field === "bio") {
      if (!v) return "Write a short bio.";
      return v.length > MAX_BIO ? `Bio must be ${MAX_BIO} characters or fewer.` : "";
    }
    if (!v) return "Enter an image URL.";
    return v.startsWith("https://") ? "" : "Image URL must start with https://";
  }

  function setHint(field, message) {
    const input = fields[field];
    document.getElementById(`${field}-hint`).textContent = message;
    input.closest(".field").classList.toggle("invalid", Boolean(message));
    input.setAttribute("aria-invalid", message ? "true" : "false");
  }

  function updateCounter() {
    const length = fields.bio.value.trim().length;
    counter.textContent = `${length} / ${MAX_BIO}`;
    counter.classList.toggle("over", length > MAX_BIO);
  }

  function showStatus(type, message) {
    statusBox.hidden = false;
    statusBox.className = `status ${type}`;
    statusBox.textContent = message;
  }

  Object.keys(fields).forEach((field) => {
    fields[field].addEventListener("input", () => {
      if (field === "bio") updateCounter();
      setHint(field, check(field, fields[field].value));
    });
  });

  function make(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function buildCard(profile) {
    const card = make("article", "card pop");
    card.appendChild(make("div", "card-band"));

    const body = make("div", "card-body");
    const media = make("div", "card-media");

    const img = document.createElement("img");
    img.alt = `Profile photo of ${profile.name}`;
    img.referrerPolicy = "no-referrer";
    img.addEventListener("error", () => {
      const initial = Array.from(profile.name)[0].toUpperCase();
      const fallback = make("div", "fallback", initial);
      fallback.setAttribute("role", "img");
      fallback.setAttribute("aria-label", "Image could not be loaded");
      media.replaceChildren(fallback);
    });
    img.src = profile.image_url;
    media.appendChild(img);

    body.append(media, make("h2", "card-name", profile.name), make("p", "card-bio", profile.bio));
    card.appendChild(body);
    return card;
  }

  function renderCard(profile) {
    slot.classList.add("filled");
    slot.replaceChildren(buildCard(profile));
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    Object.keys(fields).forEach((field) => setHint(field, ""));

    const payload = {
      name: fields.name.value,
      bio: fields.bio.value,
      image_url: fields.image_url.value,
    };

    button.disabled = true;
    showStatus("loading", "Generating your profile…");

    try {
      const response = await fetch("/profile", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      let data = null;
      try {
        data = await response.json();
      } catch (_) {
        data = null;
      }

      if (!response.ok || !data) {
        const message = data && data.error ? data.error : "Something went wrong. Please try again.";
        if (data && data.field && fields[data.field]) setHint(data.field, message);
        showStatus("error", message);
        return;
      }

      renderCard(data); // built only from the server's JSON response
      showStatus("success", "Profile card generated.");
    } catch (_) {
      showStatus("error", "Could not reach the server. Check that the app is running.");
    } finally {
      button.disabled = false;
    }
  });
})();
