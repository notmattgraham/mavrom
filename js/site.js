{
  // Where sign-ups go. Paste a form endpoint (Formspree, Kit, your own API) between the quotes.
  const SIGNUP_ENDPOINT = "";

  // "What does your day look like?" carries the answer down to the sign-up form
  const day = document.getElementById("day-form");
  day?.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = document.getElementById("day-text");
    if (!text.value.trim()) return text.focus();
    document.getElementById("su-work").value = text.value.trim();
    document.getElementById("signup").scrollIntoView();
    document.getElementById("su-email").focus({ preventScroll: true });
  });

  // Copy buttons on the Learn page
  for (const b of document.querySelectorAll("[data-copy]")) {
    b.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(document.getElementById(b.dataset.copy).textContent);
        b.textContent = "Copied";
      } catch {
        b.textContent = "Select the text to copy";
      }
      setTimeout(() => (b.textContent = "Copy"), 2000);
    });
  }

  // Sign-up form
  const form = document.getElementById("signup-form");
  const status = document.getElementById("su-status");
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = form.elements.email;
    if (!email.checkValidity()) {
      status.textContent = "Enter an email address, like name@example.com.";
      email.focus();
      return;
    }
    const work = form.elements.work;
    if (!work.value.trim()) {
      status.textContent = "Add a line about what you do.";
      work.focus();
      return;
    }
    if (!SIGNUP_ENDPOINT) {
      status.textContent = "Sign-up isn't open yet, so nothing was sent. Please check back soon.";
      return;
    }
    status.textContent = "Sending";
    try {
      const r = await fetch(SIGNUP_ENDPOINT, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
      if (!r.ok) throw new Error(r.status);
      form.reset();
      status.textContent = "You're signed up. Thank you.";
    } catch {
      status.textContent = "That didn't go through. Please try again in a minute.";
    }
  });
}
