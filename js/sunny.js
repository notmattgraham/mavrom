// Sunny, alive on the SunnySide page (mavrom.com/sunnyside). A port of the app's SunnyBrain.swift and Mascot.swift:
// he breathes, drifts, blinks, glances around, watches your pointer, fidgets now and then, can be picked up,
// and does a trick when tapped (five quick taps make him dizzy). Springs, not loops, as in the app.
// Every <g data-sunny> on the page gets one; units are his 1254-point artwork, measured from his center.
(() => {
  const INK = "#003845", NS = "http://www.w3.org/2000/svg";
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const TRICKS = ["spin", "burst", "flip", "ripple", "peekaboo", "balloon", "giggle", "fireworks", "wink", "bloom"];
  const FIDGETS = ["hop", "tilt", "ripple", "stretch", "tilt"]; // what a sunny-day Sunny does on his own
  const rnd = (a, b) => a + Math.random() * (b - a);
  const go = (t, a, b) => { const k = Math.min(1, Math.max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k); };
  const arc = (t, a, b) => (t > a && t < b ? Math.sin(((t - a) / (b - a)) * Math.PI) : 0);
  const spring = (s, to, stiff, damp, dt) => { s[1] += ((to - s[0]) * stiff - s[1] * damp) * dt; s[0] += s[1] * dt; };
  const el = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent && parent.appendChild(e); return e; };
  const arcPath = (x, y, half, bend) =>
    `M${x - half} ${y}C${x - half * 0.5} ${y + bend * 0.68} ${x + half * 0.5} ${y + bend * 0.68} ${x + half} ${y}`;
  const line = (d, w, parent) => el("path", { d, fill: "none", stroke: INK, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, parent);

  function Sunny(root) {
    const rays = [...root.querySelectorAll(".sn-ray")];
    const body = root.querySelector(".sn-body");
    const faceG = root.querySelector(".sn-face");
    const sparksG = root.querySelector(".sn-sparks");
    const svg = root.ownerSVGElement;
    let now = 0, last = null, act = null, deck = [], taps = [];
    let x = [0, 0], y = [0, 0], squash = [0, 0], spin = [0, 0], lookX = [0, 0], lookY = [0, 0];
    const ray = Array.from({ length: 8 }, () => [0, 0]);
    const shown = { x: 0, y: 0, turn: 0, size: 1, wide: 1, tall: 1 };
    let held = [0, 0], isHeld = false, gaze = [0, 0], gazeUntil = 0, touchUntil = 0;
    let blinkAt = 0, fidgetAt = 0, face = "", faceChanged = -1, sparks = [];
    let eyeEls = [];

    // points on screen to artwork units
    const unit = () => root.getBoundingClientRect().width / 902;

    function drawFace(eyes, mouth) {
      faceG.textContent = "";
      eyeEls = [];
      if (eyes === "wink") {
        el("circle", { cx: -117, cy: 3, r: 57, fill: INK }, faceG);
        el("circle", { cx: -100, cy: -25, r: 13.5, fill: "#fff" }, faceG);
        line("M75 3C102 -40 148 -50 180 -14", 29, faceG);
        line("M-41 80C-14 115 54 112 81 59", 30, faceG);
        return;
      }
      for (const side of [-1, 1]) {
        const g = el("g", {}, faceG);
        if (eyes === "happy") line(arcPath(0, 14, 50, -50), 27, g);
        else if (eyes === "soft") line(arcPath(0, 4, 48, 24), 27, g);
        else {
          el("circle", { r: eyes === "wide" ? 61.6 : 55, fill: INK }, g);
          g.hl = el("circle", { r: eyes === "wide" ? 14.5 : 13, fill: "#fff" }, g);
        }
        g.side = side;
        eyeEls.push(g);
      }
      if (mouth === "grin") {
        const d = "M-60 98L60 98C50 166 -50 166 -60 98Z";
        el("path", { d, fill: INK, stroke: INK, "stroke-width": 20, "stroke-linejoin": "round" }, faceG);
      } else if (mouth === "oh") el("circle", { cx: 0, cy: 116, r: 30, fill: INK }, faceG);
      else if (mouth === "flat") line(arcPath(0, 108, 36, 0), 27, faceG);
      else line(arcPath(0, 90, 51, 52), 27, faceG);
    }

    function wave(p, t, every, height) { for (let i = 0; i < 8; i++) p.rays[i] += height * arc(t, i * every, i * every + 0.34); }

    function play(name, t, p) {
      if (TRICKS.includes(name)) { p.eyes = "happy"; p.mouth = "grin"; }
      switch (name) {
        case "hop": p.y = -170 * arc(t, 0.15, 0.5) - 90 * arc(t, 0.58, 0.84); p.tall = 1 - 0.1 * arc(t, 0, 0.2); return t < 0.9;
        case "stretch": { const k = arc(t, 0, 1.7); p.tall = 1 + 0.07 * k; p.wide = 1 - 0.02 * k; p.rays = p.rays.map(() => 62 * k); p.eyes = "happy"; return t < 1.7; }
        case "tilt": { const side = Math.floor(now / 20) % 2 ? -1 : 1; p.turn = 13 * side * (go(t, 0, 0.35) - go(t, 1.5, 1.9)); p.look = [0.5 * side, -0.5]; return t < 1.9; }
        case "ripple-idle": wave(p, t, 0.07, 78); return t < 1;
        case "spin": p.rays = p.rays.map(() => 46 * arc(t, 0, 1.9)); p.y = -70 * arc(t, 0.05, 0.6); return t < 2;
        case "burst":
          p.rays = p.rays.map((_, i) => 560 * (go(t, 0.18, 0.42) - go(t, 1.1 + i * 0.09, 1.3 + i * 0.09)));
          p.tall = p.wide = 1 - 0.16 * arc(t, 0, 0.25);
          if (t < 1.1) { p.eyes = "wide"; p.mouth = "oh"; }
          return t < 2.3;
        case "flip": p.y = -820 * arc(t, 0.16, 0.86); p.turn = 360 * go(t, 0.2, 0.82); p.tall = 1 - 0.16 * arc(t, 0, 0.2); return t < 1.4;
        case "ripple": wave(p, t, 0.055, 150); wave(p, t - 0.5, 0.055, 150); p.turn = 12 * Math.sin(t * 6) * arc(t, 0, 1.5); return t < 1.5;
        case "dizzy": {
          const fade = 1 - go(t, 2, 2.7);
          p.turn = Math.sin(t * 5) * 17 * fade; p.x = Math.sin(t * 3.3) * 90 * fade;
          p.look = [Math.cos(t * 11) * fade + 0.001, Math.sin(t * 11) * fade + 0.001];
          p.eyes = "wide"; p.mouth = "oh"; return t < 2.7;
        }
        case "peekaboo":
          p.y = -260 * arc(t, 2.25, 2.7);
          p.size = Math.max(0.001, Math.min(1, 1 - (go(t, 0, 0.4) - 0.53 * go(t, 0.8, 1.1) + 0.53 * go(t, 1.7, 1.85) - go(t, 2.1, 2.35))));
          p.look = t < 1.5 ? [0.6, -0.3] : t < 2 ? [-0.4, -0.3] : [0, 0];
          if (t < 2.1) { p.eyes = "open"; p.mouth = "smile"; }
          return t < 2.9;
        case "balloon": {
          const k = go(t, 0, 0.9) - go(t, 1.25, 1.4);
          p.wide = p.tall = 1 + 0.38 * k;
          p.y = -240 * k - 420 * arc(t, 1.3, 1.9);
          p.turn = t > 1.3 ? Math.sin(t * 26) * 22 * (1 - go(t, 1.3, 2.1)) : 0;
          p.eyes = t < 1.3 ? "soft" : "happy"; p.mouth = t < 1.3 ? "flat" : "grin";
          return t < 2.3;
        }
        case "giggle": { const k = arc(t, 0, 1.6); p.turn = Math.sin(t * 19) * 8 * k; p.y = -Math.abs(Math.sin(t * 9.5)) * 70 * k; return t < 1.7; }
        case "fireworks":
          p.tall = 1 - 0.2 * arc(t, 0, 0.34) + 0.16 * arc(t, 0.34, 0.7); p.wide = 1 + 0.08 * arc(t, 0, 0.34);
          p.y = -260 * arc(t, 0.3, 0.85); p.rays = p.rays.map(() => 130 * arc(t, 0.3, 0.8));
          return t < 1.7;
        case "wink": p.turn = 15 * (go(t, 0, 0.25) - go(t, 1.1, 1.4)); p.y = -60 * arc(t, 0, 0.35); p.eyes = "wink"; p.mouth = "smile"; return t < 1.4;
        case "bloom": p.rays = p.rays.map((_, i) => (i % 2 ? -0.35 : 1) * 190 * Math.sin(t * 5.2) * arc(t, 0, 2.2)); return t < 2.3;
      }
      return false;
    }

    function perform(name) {
      act = [name, now];
      if (name === "spin") spin[1] += 1500;
      if (name === "bloom") spin[1] -= 620;
      if (name === "dizzy") spin[1] -= 1900;
      if (name === "fireworks")
        for (let i = 0; i < 26; i++) {
          const a = (i / 26) * 2 * Math.PI + rnd(-0.1, 0.1), v = rnd(1100, 2100);
          sparks.push({ x: 0, y: 0, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 500, size: rnd(22, 46), born: now + 0.32, warm: i % 3 !== 0, el: null });
        }
    }

    function tap() {
      taps = taps.filter((t) => now - t < 1.8).concat(now);
      if (taps.length >= 5) { taps = []; return perform("dizzy"); }
      if (!deck.length) deck = TRICKS.slice().sort(() => Math.random() - 0.5);
      perform(deck.pop());
    }

    const beat = (s) => ((now % s) / s) * 2 * Math.PI;
    const drift = (speed, seed) => { const t = (now % 100000) * speed; return (Math.sin(t + seed) + Math.sin(t * 1.618 + seed * 2.1) * 0.7 + Math.sin(t * 0.414 + seed * 3.7) * 0.9) / 2.6; };

    function decide() {
      if (now > blinkAt + 0.2) blinkAt = now + (Math.random() < 0.2 ? 0.1 : rnd(1.6, 6));
      if (now > gazeUntil + 0.4 && now > touchUntil && Math.random() < 0.012) {
        const a = rnd(-0.5, 2.2); // mostly up at the weather, sometimes at you
        gaze = Math.random() < 0.25 ? [0.01, 0.01] : [Math.sin(a) * 0.75, -Math.cos(a) * 0.7];
        gazeUntil = now + rnd(0.7, 2.6);
      }
      if (now > fidgetAt && !act && !isHeld) {
        fidgetAt = now + rnd(5, 13);
        const f = FIDGETS[Math.floor(Math.random() * FIDGETS.length)];
        act = [f === "ripple" ? "ripple-idle" : f, now];
      }
    }

    function step(ms) {
      now = ms / 1000;
      const dt = Math.min(1 / 20, Math.max(0, now - (last ?? now)));
      if (last === null) { blinkAt = now + 2; fidgetAt = now + rnd(3, 6); }
      last = now;
      const p = { x: 0, y: 0, turn: 0, size: 1, wide: 1, tall: 1, rays: [0, 0, 0, 0, 0, 0, 0, 0], look: [0, 0], eyes: null, mouth: null };
      decide();
      if (act && !play(act[0], now - act[1], p)) act = null;

      // breathing, and a drift that never repeats
      const breath = Math.sin(beat(3.6));
      p.tall += breath * 0.012; p.wide -= breath * 0.008;
      p.y += drift(0.7, 0) * 13; p.turn += drift(0.5, 3) * 3.5;

      const k = 1 - Math.exp(-dt * 24);
      const wasUp = shown.y < -60;
      for (const f of ["x", "y", "size", "wide", "tall"]) shown[f] += (p[f] - shown[f]) * k;
      shown.turn -= 360 * Math.round((shown.turn - p.turn) / 360);
      shown.turn += (p.turn - shown.turn) * k;
      if (wasUp && shown.y >= -60) squash[1] += 3.6; // landing

      spring(x, held[0], isHeld ? 420 : 150, isHeld ? 30 : 11, dt);
      spring(y, held[1], isHeld ? 420 : 150, isHeld ? 30 : 11, dt);
      spring(squash, 0, 260, 13, dt);
      if (Math.abs(spin[1]) > 90) { spin[1] *= Math.exp(-dt * 1.7); spin[0] += spin[1] * dt; }
      else spring(spin, Math.round(spin[0] / 45) * 45, 90, 13, dt);

      for (let i = 0; i < 8; i++) {
        const a = ((i * 45 + spin[0] + shown.turn) * Math.PI) / 180;
        const drag = (x[1] * Math.sin(a) - y[1] * Math.cos(a)) * 0.035;
        spring(ray[i], p.rays[i] + drift(1.1, i * 2.3) * 7 - Math.max(-70, Math.min(70, drag)) + squash[0] * 90, 240, 13, dt);
      }
      const aim = now < touchUntil || now < gazeUntil ? gaze : [0, 0];
      spring(lookX, p.look[0] || aim[0], 190, 23, dt);
      spring(lookY, p.look[1] || aim[1], 190, 23, dt);

      if (isHeld) { p.eyes = "wide"; p.mouth = "oh"; }
      const f = (p.eyes || "open") + "/" + (p.mouth || "smile");
      if (f !== face) { face = f; faceChanged = now; drawFace(p.eyes || "open", p.mouth || "smile"); }
      let lid = Math.min(1, Math.max(0.1, (now - faceChanged) / 0.13)); // a new face arrives behind a quick blink
      const b = now - blinkAt;
      if (b > 0 && b < 0.2) lid = Math.min(lid, Math.max(0.07, Math.abs(b - 0.09) / 0.1));

      const X = shown.x + x[0], Y = shown.y + y[0];
      const turn = shown.turn + Math.max(-28, Math.min(28, x[1] * 0.006));
      const wide = shown.wide * (1 + squash[0] * 0.9), tall = shown.tall * (1 - squash[0] * 0.9);
      body.setAttribute("transform", `translate(${X.toFixed(1)} ${Y.toFixed(1)}) scale(${Math.max(0.001, shown.size).toFixed(3)}) translate(0 ${(450 * (1 - tall)).toFixed(1)}) scale(${wide.toFixed(4)} ${tall.toFixed(4)}) rotate(${turn.toFixed(2)})`);
      rays.forEach((r, i) => r.setAttribute("transform", `rotate(${(i * 45 + spin[0]).toFixed(2)}) translate(0 ${(-ray[i][0]).toFixed(1)})`));
      faceG.setAttribute("transform", `translate(${(lookX[0] * 62).toFixed(1)} ${(-25 + lookY[0] * 50).toFixed(1)})`);
      for (const e of eyeEls) {
        e.setAttribute("transform", `translate(${e.side * 136} 24) scale(1 ${lid.toFixed(3)})`);
        if (e.hl) { e.hl.setAttribute("cx", (19 + lookX[0] * 9).toFixed(1)); e.hl.setAttribute("cy", (-24 + lookY[0] * 8).toFixed(1)); }
      }

      for (const s of sparks) {
        if (now <= s.born) continue;
        s.vx *= Math.exp(-dt * 1.6); s.vy = s.vy * Math.exp(-dt * 1.6) + 2300 * dt;
        s.x += s.vx * dt; s.y += s.vy * dt;
        if (!s.el) s.el = el("circle", { fill: s.warm ? "#FFA72B" : "#FFE19B" }, sparksG);
        s.el.setAttribute("cx", (X + s.x).toFixed(1)); s.el.setAttribute("cy", (Y + s.y).toFixed(1));
        s.el.setAttribute("r", (s.size / 2).toFixed(1));
        s.el.setAttribute("opacity", Math.max(0, Math.min(1, (1.3 - (now - s.born)) * 2.5)).toFixed(2));
      }
      sparks = sparks.filter((s) => { const dead = now - s.born > 1.3; if (dead && s.el) s.el.remove(); return !dead; });
    }

    // He watches your pointer, anywhere on the page
    addEventListener("pointermove", (e) => {
      if (isHeld) return;
      const r = root.getBoundingClientRect();
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
      const far = Math.hypot(dx, dy) + 60;
      gaze = [dx / far, dy / far]; touchUntil = now + 1.4;
    }, { passive: true });

    // Tap for a trick; press and drag to pick him up
    let down = null;
    root.addEventListener("pointerdown", (e) => {
      down = { x: e.clientX, y: e.clientY, moved: false };
      squash[1] += 5;
      try { root.setPointerCapture(e.pointerId); } catch (_) {}
    });
    root.addEventListener("pointermove", (e) => {
      if (!down) return;
      const ox = e.clientX - down.x, oy = e.clientY - down.y, d = Math.hypot(ox, oy);
      if (d > 8) down.moved = true;
      if (!down.moved) return;
      isHeld = true;
      const kk = d > 0 ? (95 * (1 - Math.exp(-d / 95))) / d / unit() : 0;
      held = [ox * kk, oy * kk];
    });
    const up = () => { if (down && !down.moved) tap(); down = null; isHeld = false; held = [0, 0]; };
    root.addEventListener("pointerup", up);
    root.addEventListener("pointercancel", () => { down = null; isHeld = false; held = [0, 0]; });
    root.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); tap(); } });

    // Run only while he's on screen and the tab is open
    let visible = false, raf = 0;
    const loop = (ms) => { step(ms); raf = requestAnimationFrame(loop); };
    const sync = () => {
      const on = visible && !document.hidden;
      if (on && !raf) { last = null; raf = requestAnimationFrame(loop); }
      if (!on && raf) { cancelAnimationFrame(raf); raf = 0; }
    };
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; sync(); }, { rootMargin: "200px" }).observe(svg);
    document.addEventListener("visibilitychange", sync);
    drawFace("open", "smile");
    step(performance.now());
  }

  if (still) return; // Reduce Motion: he stays as drawn
  document.querySelectorAll("[data-sunny]").forEach(Sunny);
})();
