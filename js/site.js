{
  // Where bookings go: the Google Apps Script web app URL that logs each one to the MAVROM bookings sheet.
  const BOOKING_ENDPOINT = "https://script.google.com/macros/s/AKfycbwD8_gfexvZC7vLkhpvwj-BJZXrZMzkj0n5sCC_KURjeUtat8iZ6TsbC5Nn0JW9ag6x/exec";

  const dialog = document.getElementById("book-dialog");
  const form = document.getElementById("book-form");
  const status = document.getElementById("bk-status");
  const body = document.getElementById("bk-body");
  const done = document.getElementById("bk-done");

  function openBooking(source, message) {
    if (!dialog?.showModal) return false;
    body.hidden = false;
    done.hidden = true;
    status.textContent = "";
    form.elements.source.value = source || "";
    if (message) form.elements.message.value = message;
    dialog.showModal();
    (message ? form.elements.name : form.elements.message).focus();
    return true;
  }

  // Every "Book" / "Find your starting point" button opens the pop-up
  for (const b of document.querySelectorAll("[data-book]")) {
    b.addEventListener("click", (e) => {
      if (openBooking(b.dataset.book)) e.preventDefault();
    });
  }

  // "What does your day look like?" opens the pop-up with their words already in it
  document.getElementById("day-form")?.addEventListener("submit", (e) => {
    e.preventDefault();
    openBooking("day", document.getElementById("day-text").value.trim());
  });

  // Close: the X, the Close button, or a click on the dimmed backdrop
  dialog?.addEventListener("click", (e) => {
    if (e.target === dialog || e.target.closest("[data-close]")) dialog.close();
  });

  form?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = form.elements;
    for (const [field, msg] of [
      [f.name, "Add your name."],
      [f.email, "Enter an email address, like name@example.com."],
      [f.phone, "Add a phone number we can call."],
    ]) {
      if (!f[field.name].value.trim() || !field.checkValidity()) {
        status.textContent = msg;
        field.focus();
        return;
      }
    }
    if (f.company.value) return; // filled in by a bot
    if (!BOOKING_ENDPOINT) {
      status.textContent = "Booking isn't open yet, so nothing was sent. Please check back soon.";
      return;
    }
    const button = form.querySelector("button[type=submit]");
    button.disabled = true;
    status.textContent = "Sending";
    try {
      const r = await fetch(BOOKING_ENDPOINT, { method: "POST", body: new URLSearchParams(new FormData(form)) });
      const res = await r.json();
      if (!res.ok) throw new Error();
      document.getElementById("bk-who").textContent = f.name.value.trim().split(/\s+/)[0];
      form.reset();
      body.hidden = true;
      done.hidden = false;
      done.querySelector("h2").focus();
    } catch {
      status.textContent = "That didn't go through. Please try again in a minute.";
    } finally {
      button.disabled = false;
    }
  });
}
