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

  // The top section of each page: a slow field of points that link up when they drift close,
  // and reach toward the pointer. Still (one frame) for people who ask for reduced motion.
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  for (const band of document.querySelectorAll("[data-field]")) {
    const canvas = document.createElement("canvas");
    canvas.className = "field";
    canvas.setAttribute("aria-hidden", "true");
    band.append(canvas);
    const ctx = canvas.getContext("2d");
    if (!ctx) continue;
    let w = 0, h = 0, dots = [], pointer = null, running = false, visible = true;
    const LINK = 130;

    function size() {
      const r = band.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2);
      w = r.width; h = r.height;
      canvas.width = w * dpr; canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.min(140, Math.round((w * h) / 7000));
      dots = Array.from({ length: n }, () => ({
        x: Math.random() * w, y: Math.random() * h,
        vx: (Math.random() - 0.5) * 0.25, vy: (Math.random() - 0.5) * 0.25,
        r: Math.random() * 1.4 + 0.4, a: Math.random() * 0.5 + 0.3,
      }));
    }

    function draw() {
      ctx.clearRect(0, 0, w, h);
      for (const d of dots) {
        d.x += d.vx; d.y += d.vy;
        if (d.x < 0 || d.x > w) d.vx *= -1;
        if (d.y < 0 || d.y > h) d.vy *= -1;
      }
      ctx.lineWidth = 1;
      for (let i = 0; i < dots.length; i++) {
        const a = dots[i];
        for (let j = i + 1; j < dots.length; j++) {
          const b = dots[j], dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy;
          if (d2 < LINK * LINK) {
            ctx.strokeStyle = `rgba(0,175,244,${0.22 * (1 - Math.sqrt(d2) / LINK)})`;
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          }
        }
        if (pointer) {
          const dx = a.x - pointer.x, dy = a.y - pointer.y, d = Math.hypot(dx, dy);
          if (d < LINK * 1.4) {
            ctx.strokeStyle = `rgba(0,175,244,${0.45 * (1 - d / (LINK * 1.4))})`;
            ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(pointer.x, pointer.y); ctx.stroke();
          }
        }
        ctx.fillStyle = `rgba(220,240,255,${a.a})`;
        ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2); ctx.fill();
      }
    }

    function loop() {
      if (!running) return;
      draw();
      requestAnimationFrame(loop);
    }
    function update() {
      const go = !still && visible && !document.hidden;
      if (go && !running) { running = true; requestAnimationFrame(loop); }
      if (!go) running = false;
    }

    size(); draw(); update();
    new ResizeObserver(() => { size(); draw(); }).observe(band);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; update(); }).observe(band);
    document.addEventListener("visibilitychange", update);
    band.addEventListener("pointermove", (e) => {
      const r = band.getBoundingClientRect();
      pointer = { x: e.clientX - r.left, y: e.clientY - r.top };
    });
    band.addEventListener("pointerleave", () => (pointer = null));
  }

  // Below the top section, text and list items fade up as they scroll into view, a few at a time.
  // Anything already on screen at load stays put. Skipped for people who ask for reduced motion.
  if (!still && "IntersectionObserver" in window) {
    const sel = "h1,h2,h3,p,dl>div,li,tr,form,.btn,.vsl,.terms";
    const items = [];
    for (const sec of document.querySelectorAll("main section:not([data-field])")) {
      const found = [...sec.querySelectorAll(sel)];
      items.push(...found.filter((el) => !found.some((o) => o !== el && o.contains(el))));
    }
    const fold = innerHeight;
    const io = new IntersectionObserver((entries) => {
      const shown = entries.filter((e) => e.isIntersecting).map((e) => e.target);
      shown.sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
      shown.forEach((el, i) => {
        el.style.transitionDelay = `${Math.min(i, 6) * 70}ms`;
        el.classList.add("in");
        io.unobserve(el);
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    for (const el of items) {
      if (el.getBoundingClientRect().top < fold) continue;
      el.classList.add("reveal");
      io.observe(el);
    }
  }
}
