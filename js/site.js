{
  // Where bookings go: the Google Apps Script web app URL that logs each one to the Mavrom bookings sheet.
  const BOOKING_ENDPOINT = "https://script.google.com/macros/s/AKfycbwD8_gfexvZC7vLkhpvwj-BJZXrZMzkj0n5sCC_KURjeUtat8iZ6TsbC5Nn0JW9ag6x/exec";
  // Scheduling page (Calendly or similar) for people who finished the risk assessment.
  // Every booking button opens it in a pop-up. Empty: buttons use the site's own request form instead.
  const BOOKING_PAGE = "https://calendly.com/notmattgraham/mavrom";

  const dialog = document.getElementById("book-dialog");
  const form = document.getElementById("book-form");
  const status = document.getElementById("bk-status");
  const body = document.getElementById("bk-body");
  const done = document.getElementById("bk-done");

  // Calendly scheduling in a pop-up. Name and email are filled in when we already have them.
  const cal = document.getElementById("cal-dialog");
  function openCalendly(source, who) {
    const params = new URLSearchParams({ embed_domain: location.host, embed_type: "Inline", hide_gdpr_banner: "1",
      utm_source: "mavrom.com", utm_content: source || "" });
    if (who?.name) params.set("name", who.name);
    if (who?.email) params.set("email", who.email);
    cal.querySelector("#cal-title").textContent = "Book a free discovery call";
    const frame = cal.querySelector(".cal-frame");
    frame.querySelector("iframe")?.remove();
    frame.append(Object.assign(document.createElement("iframe"), { src: `${BOOKING_PAGE}?${params}`, title: "Pick a time for your discovery call" }));
    cal.showModal();
    cal.querySelector("[data-close]").focus();
    return true;
  }
  cal?.addEventListener("click", (e) => {
    if (e.target === cal || e.target.closest("[data-close]")) cal.close();
  });
  cal?.addEventListener("close", () => cal.querySelector("iframe")?.remove());

  // BrandBuddy's and LookUp's buttons (source brandbuddy-... or lookup-...): a short waitlist sign-up, name and email,
  // instead of booking a call. The page's dialog says which product (data-source, data-msg).
  const notify = document.getElementById("notify-dialog");
  const nForm = document.getElementById("notify-form");
  let nSource = "";
  // BrandBuddy hops into the pop-up beside his wordmark, lands, and smiles
  const nBuddy = notify?.querySelector(".nt-buddy");
  function hopIn() {
    if (!nBuddy) return;
    nBuddy.classList.remove("hop");
    void nBuddy.getBoundingClientRect();
    nBuddy.classList.add("hop");
    const grin = nBuddy.querySelector("animate");
    setTimeout(() => { try { grin.beginElement(); } catch (e) {} }, matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 1000);
  }
  function openNotify(source) {
    nSource = source;
    notify.querySelector("#nt-body").hidden = false;
    notify.querySelector("#nt-done").hidden = true;
    notify.querySelector("#nt-status").textContent = "";
    notify.showModal();
    nForm.elements.name.focus();
    hopIn();
    return true;
  }
  notify?.addEventListener("click", (e) => {
    if (e.target === notify || e.target.closest("[data-close]")) notify.close();
  });
  nForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const f = nForm.elements, status = notify.querySelector("#nt-status");
    const email = f.email.value.trim();
    if (!f.name.value.trim()) { status.textContent = "Add your name."; return f.name.focus(); }
    if (!f.email.checkValidity() || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      status.textContent = "Enter an email address, like name@example.com.";
      return f.email.focus();
    }
    if (f.company.value) return; // filled in by a bot
    const plan = notify.dataset.msg ? "" : document.documentElement.dataset.sdFor || "creator"; // BrandBuddy only
    const button = nForm.querySelector("button[type=submit]");
    button.disabled = true;
    status.textContent = "Sending";
    try {
      const r = await fetch(BOOKING_ENDPOINT, { method: "POST", body: new URLSearchParams({
        name: f.name.value.trim(), email, phone: "", company: "", plan,
        source: nSource || notify.dataset.source || "brandbuddy",
        message: notify.dataset.msg || `BrandBuddy waitlist. Plan: ${plan[0].toUpperCase() + plan.slice(1)}.`,
      }) });
      const res = await r.json();
      if (!res.ok) throw new Error();
      notify.querySelector("#nt-who").textContent = f.name.value.trim().split(/\s+/)[0];
      nForm.reset();
      notify.querySelector("#nt-body").hidden = true;
      notify.querySelector("#nt-done").hidden = false;
      notify.querySelector("#nt-done h2").focus();
      hopIn();
    } catch {
      status.textContent = "That didn't go through. Please try again in a minute.";
    } finally {
      button.disabled = false;
    }
  });

  function openBooking(source, message, who) {
    if (notify?.showModal && /^(brandbuddy|lookup)/.test(source || "")) return openNotify(source);
    if (BOOKING_PAGE && cal?.showModal) return openCalendly(source, who);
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

  // Phone and tablet menu: the hamburger opens About, Quiz and the booking button
  const top = document.querySelector(".top"), menuBtn = top?.querySelector(".menu-btn"), menu = document.getElementById("site-menu");
  function setMenu(open, refocus) {
    top.classList.toggle("open", open);
    menuBtn.setAttribute("aria-expanded", open);
    menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    document.documentElement.classList.toggle("menu-open", open);
    if (open) {
      menu.querySelector("a").focus();
    } else if (refocus || menu.contains(document.activeElement)) menuBtn.focus();
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener("click", () => setMenu(!top.classList.contains("open")));
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
    menu.querySelector(".menu-x").addEventListener("click", () => setMenu(false, true));
    top.querySelector(".menu-scrim").addEventListener("click", () => setMenu(false));
    document.addEventListener("click", (e) => { if (top.classList.contains("open") && !top.contains(e.target)) setMenu(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && top.classList.contains("open")) setMenu(false, true); });
    matchMedia("(min-width: 1024px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });
  }

  // Header "Software" dropdown (desktop only): hover opens it and a short delay lets the mouse reach the panel;
  // click and keyboard focus open it too, Esc closes it and puts focus back on the button
  const dd = document.querySelector(".dd"), ddBtn = dd?.querySelector(".dd-btn");
  if (dd && ddBtn) {
    const wide = matchMedia("(min-width: 1024px)");
    let ddWait, ddHover = false, ddQuiet = false;
    const setDd = (open) => { clearTimeout(ddWait); dd.classList.toggle("open", open); ddBtn.setAttribute("aria-expanded", open); };
    dd.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse" && wide.matches) { ddHover = true; setDd(true); } });
    dd.addEventListener("pointerleave", (e) => {
      if (e.pointerType !== "mouse") return;
      ddHover = false; clearTimeout(ddWait); ddWait = setTimeout(() => setDd(false), 250);
    });
    ddBtn.addEventListener("click", () => setDd(ddHover || !dd.classList.contains("open")));
    ddBtn.addEventListener("focus", () => { if (!ddQuiet && ddBtn.matches(":focus-visible")) setDd(true); });
    dd.addEventListener("focusout", (e) => { if (!dd.contains(e.relatedTarget) && !ddHover) setDd(false); });
    document.addEventListener("keydown", (e) => {
      if (e.key !== "Escape" || !dd.classList.contains("open")) return;
      setDd(false); ddQuiet = true; ddBtn.focus(); ddQuiet = false;
    });
    document.addEventListener("click", (e) => { if (!dd.contains(e.target)) setDd(false); });
    wide.addEventListener("change", () => setDd(false));
  }

  // /brandbuddy hero demo: one video of the whole flow, on a seamless loop. It starts playing the moment the phone
  // spins in (once the Buddy splash is gone), so the screen is never still. The chips jump to a step and light up
  // as the video reaches it; the last button pauses and plays.
  // Reduced motion: no spin and no autoplay, the chips still work (each shows its moment, paused).
  const demo = document.querySelector(".sd-demo");
  if (demo) {
    const vid = demo.querySelector(".sd-screen video");
    const chips = [...demo.querySelectorAll("[data-go]")];
    const pause = demo.querySelector(".sd-pause");
    const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let paused = true, live = false;
    const mark = () => {
      const t = vid.currentTime;
      let on = chips[0];
      chips.forEach((c) => { if (t >= +c.dataset.t - 0.05) on = c; });
      chips.forEach((c) => c.classList.toggle("on", c === on));
    };
    const tick = () => { mark(); if (!vid.paused) requestAnimationFrame(tick); };
    const setPaused = (p) => {
      paused = p; pause.setAttribute("aria-pressed", p); pause.setAttribute("aria-label", p ? "Play the demo" : "Pause the demo");
      if (p) vid.pause();
      else if (live) { const r = vid.play(); if (r) r.catch(() => {}); }
    };
    vid.addEventListener("play", tick);
    vid.addEventListener("seeked", mark);
    chips.forEach((c) => c.addEventListener("click", () => { vid.currentTime = +c.dataset.t; mark(); if (!paused) setPaused(false); }));
    pause.addEventListener("click", () => setPaused(!paused));
    mark();
    if (still) { live = true; setPaused(true); }
    else {
      const html = document.documentElement;
      demo.classList.add("wait");
      let started = false;
      // the video starts with the spin: it's already playing while the phone turns to face you
      const start = () => { if (started) return; started = true; live = true; demo.classList.remove("wait"); demo.classList.add("go"); setPaused(false); };
      if (!html.classList.contains("bb-intro")) start();
      else {
        new MutationObserver((m, o) => { if (!html.classList.contains("bb-intro")) { o.disconnect(); start(); } }).observe(html, { attributes: true, attributeFilter: ["class"] });
        setTimeout(start, 4300);
      }
    }
  }

  // /brandbuddy: the Buddy is your companion for the whole visit. It starts in the logo, then zig-zags down
  // the page with you: it lands on each divider between sections (right, left, right...), and when that
  // divider scrolls away it rides along at the edge of the screen until the next one comes into view. It ends
  // beside the pricing card's Request early access button, which it keeps nudging. It's alive the whole time: it breathes and
  // blinks, its eyes follow the mouse (on phones, your scrolling and taps), it grins at links and buttons,
  // says hi when the mouse comes close, and looks around when you go quiet. Same sky blue, same size as in
  // the logo, everywhere. With reduced motion it stays still in the logo.
  const logoBuddy = document.querySelector(".sd-buddy");
  if (logoBuddy && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const box = logoBuddy.parentElement, hero = box.closest("section");
    const hopper = document.createElement("div");
    hopper.className = "bb-hop";
    hopper.setAttribute("aria-hidden", "true");
    const art = logoBuddy.cloneNode(true);
    art.removeAttribute("class");
    hopper.appendChild(art);
    document.body.appendChild(hopper);
    const rig = art.querySelector(".bb-rig"), face = art.querySelector(".bb-face");
    const eyes = art.querySelectorAll(".bb-eye"), grin = art.querySelector("animate");
    const W = 90, H = 104;
    const T = (dy, sx, sy, tilt) => `translateY(${dy || 0}px) rotate(${tilt || 0}rad) scale(${sx},${sy})`;
    const smile = () => { try { grin.beginElement(); } catch (e) {} };
    const blink = (after) => eyes.forEach((e) => e.animate([{ transform: "scaleY(1)" }, { transform: "scaleY(.12)", offset: 0.4 }, { transform: "scaleY(1)" }], { duration: 260, delay: after || 0 }));
    // a hop in place, with weight: crouch, pop up (slowing), drop (speeding up), squash
    const bounce = (up) => rig.animate([{ transform: T(0, 1, 1) }, { transform: T(0, 1.16, 0.82), offset: 0.16, easing: "cubic-bezier(.25,.7,.45,1)" }, { transform: T(-up, 0.95, 1.07), offset: 0.52, easing: "cubic-bezier(.55,0,.8,.35)" }, { transform: T(0, 1.18, 0.8), offset: 0.84 }, { transform: T(0, 1, 1) }], { duration: 470 });

    // Where it can be: the logo, the top edge of each shown section after the hero (alternating right, left), the button
    const stops = () => {
      const list = [{ kind: "logo", side: "left" }];
      // the journey ends at the pricing card's Join the waitlist button
      const btn = document.querySelector('.sd-pricing [data-book="brandbuddy-creator"]') || document.querySelector(".sd-pricing .btn");
      let side = "right", done = false;
      [...hero.parentElement.children].forEach((sec) => {
        if (done || sec.tagName !== "SECTION" || sec === hero || !sec.offsetParent) return;
        list.push({ kind: "line", sec, side });
        side = side === "right" ? "left" : "right";
        if (btn && sec.contains(btn)) done = true;
      });
      if (btn && btn.offsetParent) list.push({ kind: "btn", el: btn, side: "right" });
      return list;
    };
    const size = () => (box.getBoundingClientRect().width * 90) / 640;
    // a stop's spot, in page coordinates
    const perch = (s) => {
      const small = document.documentElement.clientWidth < 760, lr = box.getBoundingClientRect(), w = (lr.width * 90) / 640, h = (w * H) / W;
      let x, y;
      if (s.kind === "logo") { x = lr.left + (lr.width * 1) / 640; y = lr.top + (lr.height * 2) / 106; }
      else if (s.kind === "line") {
        const r = s.sec.getBoundingClientRect(), cs = getComputedStyle(s.sec);
        x = s.side === "right" ? r.right - parseFloat(cs.paddingRight) - w : r.left + parseFloat(cs.paddingLeft);
        y = r.top - h + 1;
      } else {
        // right beside the button, standing on its baseline; if there's no room, on top of its right end
        const r = s.el.getBoundingClientRect(), vw = document.documentElement.clientWidth;
        s.top = r.right + 10 + w > vw - 6;
        if (s.top) { x = r.right - w - r.height * 0.4; y = r.top - h + 3; } else { x = r.right + 10; y = r.bottom - h; }
      }
      return { x: x + scrollX, y: y + scrollY, w };
    };
    // riding along: low on the screen, in the margin on that side (or at the edge on phones), in screen coordinates
    const ride = (side) => {
      const w = size(), h = (w * H) / W, vw = document.documentElement.clientWidth, g = parseFloat(getComputedStyle(hero).paddingLeft);
      let x = g >= w + 24 ? (g - w) / 2 : 8;
      if (side === "right") x = vw - x - w;
      return { x, y: innerHeight - h - 20, w };
    };
    const place = (p, fixed) => { hopper.classList.toggle("ride", !!fixed); hopper.style.transform = `translate(${p.x}px,${p.y}px) scale(${p.w / W})`; };

    // Eyes: just the eyes slide toward the mouse (the smile stays), further the further away it is
    let px = null, py = null, fraf = 0, mouse = false, hiAt = 0, quietAt = performance.now();
    const look = () => {
      fraf = 0;
      if (px === null) { if (mouse) face.style.transform = ""; return; }
      const r = hopper.getBoundingClientRect(), cx = r.left + r.width * 0.48, cy = r.top + r.height * 0.4;
      const dx = px - cx, dy = py - cy, d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 160);
      face.style.transform = `translate(${((dx / d) * 6 * k).toFixed(2)}px,${((dy / d) * 5 * k).toFixed(2)}px)`;
      // the mouse comes close: a grin and a little hop hello
      // the mouse comes onto it: it hops out of the way
      if (mouse && !busy && at && Math.abs(dx) < r.width * 0.62 && Math.abs(py - (r.top + r.height / 2)) < r.height * 0.62 && performance.now() - hiAt > 500) { hiAt = performance.now(); dodge(); }
    };
    const aim = () => { if (!fraf) fraf = requestAnimationFrame(look); };
    addEventListener("pointermove", (e) => {
      quietAt = performance.now();
      if (e.pointerType !== "mouse") return;
      mouse = true; px = e.clientX; py = e.clientY; aim();
    }, { passive: true });
    document.documentElement.addEventListener("mouseleave", () => { px = null; aim(); });
    // on phones: a glance at where you tap, and up or down with your scrolling
    let tapT = 0, lastY = scrollY, scrollT = 0;
    addEventListener("pointerdown", (e) => {
      quietAt = performance.now();
      if (e.pointerType === "mouse") return;
      px = e.clientX; py = e.clientY; look(); clearTimeout(tapT);
      // a tap on it: it hops out of the way, as it does from the mouse (a finger's width of slack around it)
      const r = hopper.getBoundingClientRect();
      if (!busy && at && px > r.left - 14 && px < r.right + 14 && py > r.top - 14 && py < r.bottom + 14) dodge();
      tapT = setTimeout(() => { px = null; face.style.transform = ""; }, 1400);
    }, { passive: true });
    // links and buttons get a grin; the early access buttons get a happy hop
    let reactAt = 0;
    document.addEventListener("pointerover", (e) => {
      if (e.pointerType !== "mouse" || busy) return;
      const t = e.target.closest && e.target.closest("a, button");
      if (!t || t.contains(e.relatedTarget) || performance.now() - reactAt < 900) return;
      reactAt = performance.now(); smile();
      if (t.matches("[data-book]")) bounce(22);
    });
    // breathing, blinking, and a look around when you go quiet
    art.style.transformOrigin = "50% 100%";
    art.animate([{ transform: "scale(1,1)" }, { transform: "scale(1.025,.975)" }], { duration: 1700, iterations: Infinity, direction: "alternate", easing: "ease-in-out" });
    const blinks = () => setTimeout(() => { if (!busy) { blink(); if (Math.random() < 0.25) blink(330); } blinks(); }, 2200 + Math.random() * 3600);
    blinks();
    setInterval(() => {
      if (busy || performance.now() - quietAt < 7000) return;
      quietAt = performance.now();
      face.animate([{ transform: "translate(0,0)" }, { transform: "translate(-6px,1px)", offset: 0.25 }, { transform: "translate(-6px,1px)", offset: 0.4 }, { transform: "translate(6px,1px)", offset: 0.65 }, { transform: "translate(6px,1px)", offset: 0.8 }, { transform: "translate(0,0)" }], { duration: 2000, easing: "ease-in-out" });
      setTimeout(() => { if (!busy) { smile(); bounce(16); } }, 2100);
    }, 1000);

    let list = stops(), state = null, at = null, busy = false, idle = 0;
    // which stop you're at: it stays in the logo until the logo is 90% gone (under the header, if the header
    // stays on screen), so nobody sees an empty logo; each later stop is taken once it's well into view
    const want = () => {
      const doc = document.documentElement;
      if (scrollY + innerHeight >= doc.scrollHeight - 4) return list.length - 1;
      if (scrollY < 40) return 0;
      const lb = box.getBoundingClientRect();
      const hd = document.querySelector("header"), sticky = hd && /fixed|sticky/.test(getComputedStyle(hd).position);
      const edge = sticky ? Math.max(0, hd.getBoundingClientRect().bottom) : 0;
      if (lb.bottom > edge + lb.height * 0.1) return 0;
      let k = 1;
      list.forEach((s, i) => {
        if (!i) return;
        const top = s.kind === "line" ? s.sec.getBoundingClientRect().top : s.el.getBoundingClientRect().top;
        if (top < innerHeight * 0.8) k = Math.max(k, i);
      });
      return k;
    };
    // on the stop while it's on screen, riding along when it isn't
    const target = () => {
      const i = want(), p = perch(list[i]), h = (p.w * H) / W;
      const seen = p.y + h > scrollY && p.y < scrollY + innerHeight;
      const well = p.y > scrollY + 24 && p.y + h < scrollY + innerHeight - 24;
      const staying = state && !state.ride && state.i === i;
      // once it reaches the button it stays with it
      if (list[i].kind === "btn") return { i, ride: false };
      return { i, ride: staying ? !seen : !well };
    };
    const base = (st) => (st.ride ? ride(list[st.i].side) : perch(list[st.i]));
    const spot = (st) => { const p = base(st); return st.off ? { x: p.x + st.off, y: p.y, w: p.w } : p; };
    // Dodging the mouse: a few spots near where it stands, side by side, toward the middle of the page;
    // it hops to the one farthest from the pointer (over it if need be)
    const dodge = () => {
      // in the logo it stays put; dodging starts with its first hop down the page
      if (list[state.i].kind === "logo" && !state.ride) return;
      const p = base(state), vw = document.documentElement.clientWidth, sx = state.ride ? 0 : scrollX, s = list[state.i];
      const dir = s.side === "right" ? -1 : 1, step = p.w * 1.35;
      const all = s.kind === "btn" ? [0, step, step * 2] : [0, dir * step, dir * step * 2, -dir * step * 0.9];
      const ok = all.filter((o) => o !== (state.off || 0) && p.x - sx + o > 6 && p.x - sx + o + p.w < vw - 6);
      if (!ok.length) return bounce(18);
      const far = ok.map((o) => [Math.abs(p.x - sx + o + p.w / 2 - px), o]).sort((a, b) => b[0] - a[0]);
      go({ i: state.i, ride: state.ride, off: far[0][1] }, true);
    };
    const settle = () => {
      clearInterval(idle);
      if (state.ride || list[state.i].kind !== "btn") return;
      // it nudges the button: looks at it, leans in and bumps it while it pulses, every few seconds
      const s = list[state.i], b = s.el;
      const nudge = () => {
        if (busy) return;
        // dodged away from the button: hop back to it first
        if (state.off) return go({ i: state.i, ride: state.ride, off: 0 }, true);
        b.classList.remove("bb-nudge"); void b.offsetWidth; b.classList.add("bb-nudge");
        smile();
        const lx = s.top ? -3 : -6, ly = s.top ? 5 : 1;
        face.animate([{ transform: `translate(${lx}px,${ly}px)` }, { transform: `translate(${lx}px,${ly}px)` }], { duration: 1500 });
        const lean = s.top ? [0, 6] : [-10, 0];
        rig.animate([
          { transform: "translate(0,0) rotate(0rad)" },
          { transform: `translate(${-lean[0] * 0.3}px,0) rotate(.08rad)`, offset: 0.2 },
          { transform: `translate(${lean[0]}px,${lean[1]}px) rotate(-.2rad)`, offset: 0.38 },
          { transform: "translate(0,0) rotate(0rad)", offset: 0.6 },
          { transform: `translate(${lean[0]}px,${lean[1]}px) rotate(-.2rad)`, offset: 0.75 },
          { transform: "translate(0,0) rotate(0rad)" }
        ], { duration: 1100, easing: "ease-in-out" });
      };
      setTimeout(nudge, 400);
      idle = setInterval(nudge, 3200);
    };
    const go = (to, quick) => {
      busy = true; clearInterval(idle);
      // a hop to a stop flies over the page; a hop to the riding spot flies over the screen
      const wasFixed = hopper.classList.contains("ride"), fx = to.ride, off = fx ? 0 : scrollY;
      const a = { x: at.x, y: at.y + (wasFixed ? scrollY : 0) - (fx ? scrollY : 0), w: at.w };
      const b = spot(to);
      place(a, fx);
      // real gravity: it launches fast, slows to the top of the arc, and drops faster and faster to land.
      // Arcs are low; the time comes from the fall, so long drops are quick too.
      const dx = b.x - a.x, h = (b.w * H) / W, G = 4200;
      const top = Math.min(a.y, b.y), rise = quick ? h * 0.75 : 26 + Math.min(70, Math.abs(dx) * 0.1);
      const peak = Math.max(top - rise, Math.min(top - 12, off + 16));
      const tu = Math.sqrt((2 * (a.y - peak)) / G), td = Math.sqrt((2 * (b.y - peak)) / G), dur = (tu + td) * 1000, frames = [];
      for (let i = 0; i <= 30; i++) {
        const t = ((tu + td) * i) / 30;
        frames.push({ transform: `translate(${a.x + (dx * i) / 30}px,${peak + (G / 2) * (t - tu) ** 2}px) scale(${b.w / W})` });
      }
      smile();
      rig.animate([{ transform: T(0, 1, 1) }, { transform: T(0, 1.18, 0.8) }], { duration: 110, easing: "ease-in" });
      setTimeout(() => {
        const lean = dx < 0 ? -1 : 1;
        rig.animate([{ transform: T(0, 0.86, 1.16, -0.12 * lean) }, { transform: T(0, 1, 1, 0.06 * lean), offset: 0.35 }, { transform: T(0, 1, 1, 0.08 * lean), offset: 0.8 }, { transform: T(0, 0.94, 1.07) }], { duration: dur });
        const flight = hopper.animate(frames, { duration: dur, easing: "linear" });
        const follow = () => { if (flight.playState === "running" || flight.playState === "paused") { look(); requestAnimationFrame(follow); } };
        requestAnimationFrame(follow);
        flight.onfinish = () => {
          state = to; at = spot(to); place(at, to.ride); aim();
          // lands with weight
          rig.animate([{ transform: T(0, 1.22, 0.76) }, { transform: T(0, 0.96, 1.05), offset: 0.55 }, { transform: T(0, 1, 1) }], { duration: 300, easing: "ease-out" });
          blink(260);
          busy = false; settle();
          check();
        };
      }, 110);
    };
    // also re-measures the spot, so it stays put when the page shifts (images, fonts)
    const check = () => {
      aim();
      if (busy || !at) return;
      const t = target();
      if (t.i !== state.i || t.ride !== state.ride) return go(t);
      const p = spot(state);
      if (Math.abs(p.x - at.x) > 1 || Math.abs(p.y - at.y) > 1) { at = p; place(p, state.ride); }
    };
    const refresh = () => {
      if (busy || !at) return;
      list = stops(); state.i = Math.min(state.i, list.length - 1); at = spot(state); place(at, state.ride);
    };
    const start = () => { state = { i: 0, ride: false }; at = perch(list[0]); place(at, false); logoBuddy.style.visibility = "hidden"; check(); };
    let raf = 0;
    addEventListener("scroll", () => {
      quietAt = performance.now();
      // no mouse: the eyes follow your scrolling, then settle
      if (!mouse && px === null) {
        const dir = Math.sign(scrollY - lastY);
        if (dir) { face.style.transform = `translate(0px,${dir * 4}px)`; clearTimeout(scrollT); scrollT = setTimeout(() => { if (!mouse && px === null) face.style.transform = ""; }, 600); }
      }
      lastY = scrollY;
      if (!raf) raf = requestAnimationFrame(() => { raf = 0; check(); });
    }, { passive: true });
    addEventListener("resize", refresh);
    new ResizeObserver(refresh).observe(document.body);
    if (document.readyState === "complete") start(); else addEventListener("load", start);
  }

  // /brandbuddy (BrandBuddy): "I'm a content creator" / "I'm an agency owner". Fades one view out and the other in,
  // and puts ?for= in the address so each audience can be sent its own link.
  const picks = document.querySelectorAll("[data-sd-pick]");
  if (picks.length) {
    const root = document.documentElement;
    const now = () => (root.dataset.sdFor === "agency" ? "agency" : "creator");
    const mark = () => picks.forEach((p) => p.setAttribute("aria-current", p.dataset.sdPick === now() ? "true" : "false"));
    mark();
    for (const p of picks) {
      p.addEventListener("click", (e) => {
        e.preventDefault();
        const who = p.dataset.sdPick;
        if (who === now()) return;
        const url = new URL(location.href);
        url.searchParams.set("for", who);
        url.hash = "";
        history.replaceState(null, "", url);
        const swap = () => { root.dataset.sdFor = who; mark(); };
        if (matchMedia("(prefers-reduced-motion: reduce)").matches) return swap();
        root.classList.add("sd-fade");
        setTimeout(() => {
          swap();
          requestAnimationFrame(() => requestAnimationFrame(() => root.classList.remove("sd-fade")));
        }, 200);
      });
    }
  }

  // Every "Book" / "Find your starting point" button opens the pop-up
  for (const b of document.querySelectorAll("[data-book]")) {
    b.addEventListener("click", (e) => {
      if (openBooking(b.dataset.book)) e.preventDefault();
    });
  }


  // After 10 seconds, invite visitors who haven't started the risk assessment. Once per visit.
  const invite = document.getElementById("quiz-invite");
  if (invite?.showModal) {
    const seen = () => { try { return sessionStorage.getItem("mavrom-invite"); } catch { return "1"; } };
    const mark = () => { try { sessionStorage.setItem("mavrom-invite", "1"); } catch {} };
    document.addEventListener("click", (e) => { if (e.target.closest("[data-qz-start], [data-qz-link]")) mark(); });
    setTimeout(() => {
      if (seen() || document.querySelector("dialog[open], .top.open")) return;
      mark();
      invite.showModal();
      invite.querySelector("[data-qz-link]").focus();
    }, 10000);
    invite.addEventListener("click", (e) => {
      if (e.target === invite || e.target.closest("[data-close]")) invite.close();
    });
  }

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

  // The AI risk assessment (home page and /quiz): one question at a time, then name and email,
  // then the risk score. Each finished quiz is saved to the same sheet as bookings, marked quiz-home or quiz-page.
  const QUESTIONS = [
    { id: "job", text: "What do you do for work?", hint: "A few words, like “office manager at a dental practice.”" },
    { id: "screen", text: "How much of your workday is on a computer or phone?", options: ["Almost none", "Some of it", "About half", "Most of it"] },
    { id: "write", text: "How much of your week goes to writing?", hint: "Emails, messages, reports, notes.", options: ["Very little", "A few hours", "About a day", "More than a day"] },
    { id: "repeat", text: "How often do you do the same kind of task again and again?", options: ["Rarely", "Every week", "Every day", "Most of the day"] },
    { id: "info", text: "How much time goes to finding, reading or summarizing information?", options: ["Very little", "Some", "A lot", "Most of it"] },
    { id: "plan", text: "How much of your job is scheduling, planning or keeping track of things?", options: ["Very little", "Some", "A lot", "Most of it"] },
    { id: "hands", text: "How much of your work is face to face or hands-on?", options: ["Most of it", "About half", "Some", "Very little"] },
    { id: "ai", text: "How do you use AI today?", options: ["I’ve never tried it", "I tried it. It didn’t stick.", "A few times a week", "Every day"] },
  ];
  const WEIGHTS = { screen: 1.2, write: 1.2, repeat: 1, info: 1, plan: 1, hands: 1 };
  const MOVES = {
    write: "Have AI draft your emails and reports. You edit and send.",
    info: "Let AI find, read and summarize for you.",
    repeat: "Turn your repeat tasks into templates AI fills in.",
    plan: "Hand AI the scheduling, lists and follow-ups.",
    screen: "Set up AI inside the tools you already use all day.",
    hands: "Talk through your day and let AI write it up.",
  };
  const BANDS = [
    [75, "High risk", "Much of your work is the kind AI can already do. That doesn’t mean your job goes away. It means the people who learn to run that work keep it."],
    [50, "Elevated risk", "A good share of your work is exposed. Hand those parts to AI yourself, and the rest of your job gets stronger."],
    [25, "Moderate risk", "Parts of your work are exposed, but most of it still needs you. Use AI on those parts and get ahead of the change."],
    [0, "Low risk", "Most of your work happens away from a screen. AI won’t do your job, but it can take the paperwork off your plate."],
  ];
  const READY = [
    "You haven’t used AI yet. That adds the most to your risk, and it’s the easiest part to fix.",
    "You tried AI and it didn’t stick. Usually that’s because nobody showed it your job. That’s the fix.",
    "You already use AI, which lowers your risk. Next, put it on the work that eats your week.",
    "You use AI every day, which lowers your risk. Next, make it a system so the time you save adds up.",
  ];
  const escape = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);

  const phone = matchMedia("(max-width:760px)");
  // Scroll without the page's smooth scrolling, so the quiz never slides around under a keyboard
  const jump = (y) => {
    const root = document.documentElement, was = root.style.scrollBehavior;
    root.style.scrollBehavior = "auto";
    scrollTo(0, Math.max(0, y));
    root.style.scrollBehavior = was;
  };
  for (const quiz of document.querySelectorAll("[data-quiz]")) {
    // /quiz?start=1 skips the start screen. "from" says which button sent them, for the sheet's "Started from".
    const params = new URLSearchParams(location.search);
    const direct = quiz.dataset.quiz === "quiz-page" && params.get("start") === "1";
    const source = (direct && { home: "quiz-home", invite: "quiz-invite" }[params.get("from")]) || quiz.dataset.quiz;
    const tag = quiz.querySelector(".qz-q").tagName.toLowerCase();
    const answers = {};
    const section = quiz.closest("section") || quiz;
    let lead = null;

    // Keep the field being typed in, and the button under it, above the phone keyboard.
    // Only scrolls when something is hidden, so the page doesn't move while you type.
    let settle = 0;
    function keepVisible() {
      const el = document.activeElement, vv = window.visualViewport;
      if (!phone.matches || !el || !quiz.contains(el) || !el.matches("input,textarea")) return;
      const pad = 12, viewTop = (vv ? vv.offsetTop : 0) + pad, viewBottom = (vv ? vv.offsetTop + vv.height : innerHeight) - pad;
      const label = el.labels && el.labels[0] && !el.labels[0].classList.contains("vh") ? el.labels[0] : el;
      const fieldTop = label.getBoundingClientRect().top;
      const bottom = (el.closest("form")?.querySelector(".qz-row") || el).getBoundingClientRect().bottom;
      const stepTop = quiz.getBoundingClientRect().top;
      let delta = 0;
      if (bottom > viewBottom) delta = bottom - viewBottom;
      // If the whole step fits, keep it all in view; if not, the field itself wins over the button
      if (bottom - stepTop <= viewBottom - viewTop) { if (stepTop - delta < viewTop) delta = stepTop - viewTop; }
      else if (fieldTop - delta < viewTop) delta = fieldTop - viewTop;
      if (Math.abs(delta) > 1) jump(scrollY + delta);
    }
    const soon = () => { clearTimeout(settle); settle = setTimeout(keepVisible, 120); };
    quiz.addEventListener("focusin", soon);
    window.visualViewport?.addEventListener("resize", soon);

    function show(html, step, quiet) {
      const total = QUESTIONS.length + 1;
      const bar = step == null ? "" : `<div class="qz-bar" aria-hidden="true"><span style="width:${(step / total) * 100}%"></span></div>`;
      quiz.innerHTML = `${bar}<div class="qz-step">${html}</div>`;
      section.classList.add("qz-live");
      const top = quiz.getBoundingClientRect().top;
      // Phones: once started, the quiz sits at the top of the screen so the keyboard can't cover it
      if (phone.matches) { if (top < 0 || top > 96) jump(scrollY + top - 12); }
      else if (top < 0 || top > innerHeight * 0.6) quiz.scrollIntoView({ block: "start", behavior: still ? "auto" : "smooth" });
      const head = quiz.querySelector(".qz-q");
      head.tabIndex = -1;
      // Arriving straight on question 1, a phone keyboard shouldn't pop up before the first tap
      ((quiet && phone.matches) ? head : quiz.querySelector("input:not([tabindex])") || head).focus({ preventScroll: true });
    }
    const back = (n) => `<button class="qz-back" type="button" data-back="${n}">Back</button>`;

    function ask(n, quiet) {
      if (n >= QUESTIONS.length) return gate();
      const q = QUESTIONS[n];
      const count = `<p class="qz-count">Question ${n + 1} of ${QUESTIONS.length}</p>`;
      const hint = q.hint ? `<p class="qz-sub">${q.hint}</p>` : "";
      if (!q.options) {
        quiz.onkeydown = null;
        show(`${count}<${tag} class="qz-q">${q.text}</${tag}>${hint}
          <form class="qz-text"><label class="vh" for="qz-${source}-job">${q.text}</label>
          <input id="qz-${source}-job" maxlength="120" autocomplete="organization-title" enterkeyhint="next" value="${escape(answers.job || "")}">
          <div class="qz-row"><button class="btn" type="submit">Next</button>${n ? back(n - 1) : ""}</div></form>`, n, quiet);
        const form = quiz.querySelector("form");
        form.addEventListener("submit", (e) => {
          e.preventDefault();
          answers.job = form.querySelector("input").value.trim();
          ask(n + 1);
        });
        return;
      }
      show(`${count}<${tag} class="qz-q">${q.text}</${tag}>${hint}
        <div class="qz-opts" role="group" aria-label="${escape(q.text)}">${q.options.map((o, i) =>
          `<button type="button" data-v="${i}" aria-pressed="${answers[q.id] === i}"><span class="qz-key">${"ABCD"[i]}</span>${o}</button>`).join("")}</div>
        <div class="qz-row">${back(n - 1)}<span class="qz-tip">Or press A, B, C or D</span></div>`, n);
      const pick = (i) => {
        answers[q.id] = i;
        quiz.querySelectorAll("[data-v]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.v == i));
        setTimeout(() => ask(n + 1), still ? 0 : 260);
      };
      quiz.querySelectorAll("[data-v]").forEach((b) => b.addEventListener("click", () => pick(+b.dataset.v)));
      quiz.onkeydown = (e) => {
        const i = "abcd".indexOf(e.key.toLowerCase());
        if (i >= 0 && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.matches("input,textarea")) pick(i);
      };
    }

    function gate() {
      quiz.onkeydown = null;
      show(`<p class="qz-count">Done</p><${tag} class="qz-q">Your answers are in.</${tag}>
        <p class="qz-sub">Add your details and we’ll write your assessment.</p>
        <form class="qz-lead" novalidate>
        <label for="qz-${source}-name">Name</label><input id="qz-${source}-name" name="name" autocomplete="name" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="next" maxlength="120" placeholder="John Smith" required value="${escape(lead?.name || "")}">
        <label for="qz-${source}-email">Email</label><input id="qz-${source}-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="next" maxlength="200" placeholder="name@email.com" required value="${escape(lead?.email || "")}">
        <label for="qz-${source}-phone">Phone</label><input id="qz-${source}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" enterkeyhint="go" maxlength="40" placeholder="(555) 010-2030" required value="${escape(lead?.phone || "")}">
        <div class="hp" aria-hidden="true"><label for="qz-${source}-co">Company</label><input id="qz-${source}-co" name="company" tabindex="-1" autocomplete="off"></div>
        <div class="qz-row"><button class="btn" type="submit">Get my assessment</button>${back(QUESTIONS.length - 1)}</div>
        <p class="qz-status" role="status"></p>
        <p class="qz-fine">We only use these to follow up about your results.</p></form>`, QUESTIONS.length);
      const form = quiz.querySelector("form"), f = form.elements, status = quiz.querySelector(".qz-status");
      // Return on the keyboard moves name -> email -> phone, then sends
      form.addEventListener("keydown", (e) => {
        const next = { name: f.email, email: f.phone }[e.target.name];
        if (e.key === "Enter" && next && !e.isComposing) { e.preventDefault(); next.focus(); }
      });
      form.addEventListener("submit", async (e) => {
        e.preventDefault();
        if (!f.name.value.trim()) { status.textContent = "Add your name."; return f.name.focus(); }
        if (!f.email.value.trim() || !f.email.checkValidity()) { status.textContent = "Enter an email address, like name@example.com."; return f.email.focus(); }
        if ((f.phone.value.match(/\d/g) || []).length < 7) { status.textContent = "Add a phone number we can call."; return f.phone.focus(); }
        lead = { name: f.name.value.trim(), email: f.email.value.trim(), phone: f.phone.value.trim() };
        const r = score();
        if (f.company.value || !BOOKING_ENDPOINT) return result(r);
        // Save the lead and ask for a written assessment. If it doesn't come back in time,
        // the visitor gets the standard result from their answers.
        show(`<p class="qz-count">One moment</p><${tag} class="qz-q">Reading your answers.</${tag}>
          <p class="qz-sub">We’re writing your assessment for the job you do.</p><div class="qz-load" aria-hidden="true"><span></span></div>`, QUESTIONS.length + 1);
        const labels = Object.fromEntries(QUESTIONS.slice(1).map((q) => [q.id, q.options[answers[q.id]]]));
        const message = `Quick score from answers ${r.score}/100 (${r.band}), about ${r.hours} hours a week exposed. Job: ${answers.job || "not given"}. ` +
          Object.entries(labels).map(([k, v]) => `${k}: ${v}`).join("; ");
        const body = new URLSearchParams({ ...lead, message, source, company: "",
          answers: JSON.stringify({ job: answers.job || "", ...labels, baseline: r.score }) });
        const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 45000);
        try {
          const [res] = await Promise.all([
            fetch(BOOKING_ENDPOINT, { method: "POST", body, signal: stop.signal }).then((x) => x.json()),
            new Promise((ok) => setTimeout(ok, still ? 0 : 1200)),
          ]);
          const a = res && res.assessment;
          if (a && a.headline) {
            const [, band] = BANDS.find(([min]) => a.score >= min);
            Object.assign(r, { score: a.score, band, text: a.headline, hours: a.hours, moves: a.moves, exposed: a.exposed, needsYou: a.needsYou });
          }
        } catch {
          // network trouble or too slow: show the standard result
        } finally {
          clearTimeout(timer);
        }
        result(r);
      });
    }

    function score() {
      let sum = 0, max = 0;
      for (const [k, w] of Object.entries(WEIGHTS)) { sum += w * (answers[k] ?? 0); max += w * 3; }
      // Exposure: how much of the work AI can do. Using AI yourself takes up to 30% off the risk.
      const exposure = sum / max;
      const s = Math.max(5, Math.round(exposure * (1 - 0.1 * (answers.ai ?? 0)) * 100));
      const [, band, text] = BANDS.find(([min]) => s >= min);
      const order = ["write", "info", "repeat", "plan", "screen"].sort((a, b) => (answers[b] ?? 0) - (answers[a] ?? 0));
      const moves = (answers.hands <= 1 ? ["hands"] : []).concat(order).slice(0, 3).map((k) => MOVES[k]);
      return { score: s, band, text, hours: Math.max(1, Math.round(exposure * 14)), moves, ready: READY[answers.ai ?? 0] };
    }

    function result(r) {
      show(`<p class="kicker">Your AI risk score</p>
        <div class="qz-score"><span class="qz-num">${still ? r.score : 0}</span><span class="qz-of">/100</span></div>
        <div class="qz-meter" aria-hidden="true"><span style="width:${still ? r.score : 0}%"></span></div>
        <${tag} class="qz-q">${r.band}</${tag}>
        <p class="qz-sub">${escape(r.text)}</p>
        <p class="qz-hours">About <strong>${r.hours} hours of your week</strong> is work AI could already do. Learn to hand it off and that time is yours.</p>
        ${r.exposed ? `<div class="qz-two">
          <div><h3>Most exposed</h3><ul class="qz-list">${r.exposed.map((i) => `<li><strong>${escape(i.task)}</strong>${escape(i.why)}</li>`).join("")}</ul></div>
          <div><h3>Still needs you</h3><ul class="qz-list">${r.needsYou.map((i) => `<li><strong>${escape(i.task)}</strong>${escape(i.why)}</li>`).join("")}</ul></div>
        </div>` : ""}
        <h3>Your first three moves</h3>
        <ul class="qz-moves">${r.moves.map((m) => `<li>${escape(m)}</li>`).join("")}</ul>
        <p class="qz-sub">${r.ready}</p>
        <div class="qz-row"><button class="btn" type="button" data-qz-book>Book a free discovery call</button><button class="qz-back" type="button" data-qz-again>Take it again</button></div>
        <p class="qz-status" role="status"></p>`, null);
      // No scheduling page yet: one click asks for a call, using the details they already gave
      quiz.querySelector("[data-qz-book]").addEventListener("click", async (e) => {
        if (BOOKING_PAGE && cal?.showModal) return openCalendly(source + "-result", lead);
        const button = e.currentTarget, note = quiz.querySelector(".qz-status");
        button.disabled = true;
        note.textContent = "Sending";
        try {
          const res = await fetch(BOOKING_ENDPOINT, { method: "POST", body: new URLSearchParams({ ...lead, source: source + "-call", company: "",
            message: `Wants a discovery call after the AI risk assessment. Score ${r.score}/100 (${r.band}). Job: ${answers.job || "not given"}.` }) }).then((x) => x.json());
          if (!res.ok) throw new Error();
          button.replaceWith(Object.assign(document.createElement("p"), { className: "qz-sent", textContent: `Request sent. We’ll call you at ${lead.phone} to set a time.` }));
          note.textContent = "";
        } catch {
          button.disabled = false;
          note.textContent = "That didn’t go through. Please try again.";
        }
      });
      quiz.querySelector("[data-qz-again]").addEventListener("click", () => ask(0));
      if (still) return;
      const num = quiz.querySelector(".qz-num"), meter = quiz.querySelector(".qz-meter span"), t0 = performance.now();
      requestAnimationFrame(() => (meter.style.width = r.score + "%"));
      (function tick(t) {
        const k = Math.min(1, (t - t0) / 1100);
        num.textContent = Math.round(r.score * (1 - Math.pow(1 - k, 3)));
        if (k < 1) requestAnimationFrame(tick);
      })(t0);
    }

    quiz.addEventListener("click", (e) => {
      const b = e.target.closest("[data-back]");
      if (b) ask(+b.dataset.back);
      if (e.target.closest("[data-qz-start]")) ask(0);
    });
    if (direct) {
      ask(0, true);
      history.replaceState(null, "", location.pathname);
      document.documentElement.classList.remove("qz-go");
    }
  }
}
