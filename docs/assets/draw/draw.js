// Draw for the robot (docs/draw.md): a drawing or a picture becomes strokes the bench rig's planner reads. All of it runs in
// the visitor's browser; nothing leaves it until they press Send, which opens a GitHub form with the drawing in its address. The first half is plain functions (scripts/test-draw.js runs them in Node).
const DrawPlan = (() => {
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  const length = s => s.slice(1).reduce((n, p, i) => n + dist(s[i], p), 0);
  const turnAt = (a, b, c) => {                                    // how sharp the corner at b is, in degrees; 0 is straight on
    const d = Math.atan2(c[1] - b[1], c[0] - b[0]) - Math.atan2(b[1] - a[1], b[0] - a[0]);
    return Math.abs(Math.atan2(Math.sin(d), Math.cos(d))) * 180 / Math.PI;
  };

  function simplify(pts, tol) {                                    // Douglas-Peucker, without recursion
    if (pts.length < 3) return pts.slice();
    const keep = new Uint8Array(pts.length), todo = [[0, pts.length - 1]]; keep[0] = keep[pts.length - 1] = 1;
    while (todo.length) {
      const [a, b] = todo.pop(), p = pts[a], q = pts[b], u = [q[0] - p[0], q[1] - p[1]], l2 = u[0] ** 2 + u[1] ** 2; let far = tol, at = -1;
      for (let i = a + 1; i < b; i++) {
        const t = l2 < 1e-9 ? 0 : Math.min(1, Math.max(0, ((pts[i][0] - p[0]) * u[0] + (pts[i][1] - p[1]) * u[1]) / l2));
        const d = dist(pts[i], [p[0] + t * u[0], p[1] + t * u[1]]);  // to the piece between the ends, so a stroke that goes back over itself stays whole
        if (d > far) { far = d; at = i; }
      }
      if (at > 0) { keep[at] = 1; todo.push([a, at], [at, b]); }
    }
    return pts.filter((_, i) => keep[i]);
  }

  // A picture's dark lines: darker than the paper around them, so a shadow across a photo of a drawing does little harm.
  function darkLines(rgba, w, h) {
    const grey = new Float64Array(w * h), sum = new Float64Array((w + 1) * (h + 1)), out = new Uint8Array(w * h);
    for (let i = 0; i < w * h; i++) {
      const a = rgba[i * 4 + 3] / 255;                             // see-through counts as white paper
      grey[i] = (0.299 * rgba[i * 4] + 0.587 * rgba[i * 4 + 1] + 0.114 * rgba[i * 4 + 2]) * a + 255 * (1 - a);
    }
    for (let y = 0; y < h; y++) for (let x = 0, row = 0; x < w; x++) {
      row += grey[y * w + x]; sum[(y + 1) * (w + 1) + x + 1] = sum[y * (w + 1) + x + 1] + row;
    }
    const r = Math.max(6, Math.round(Math.max(w, h) / 14));
    for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {   // the outermost pixels stay white: thin() looks at all eight neighbours
      const x0 = Math.max(0, x - r), x1 = Math.min(w, x + r + 1), y0 = Math.max(0, y - r), y1 = Math.min(h, y + r + 1);
      const mean = (sum[y1 * (w + 1) + x1] - sum[y0 * (w + 1) + x1] - sum[y1 * (w + 1) + x0] + sum[y0 * (w + 1) + x0]) / ((x1 - x0) * (y1 - y0));
      out[y * w + x] = grey[y * w + x] < mean * 0.85 - 4 ? 1 : 0;
    }
    return out;
  }

  const AROUND = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]];

  function thin(img, w, h) {                                       // Zhang and Suen, 1984: lines down to one pixel
    const at = AROUND.map(([x, y]) => y * w + x);
    for (let changed = true; changed;) {
      changed = false;
      for (const second of [false, true]) {
        const gone = [];
        for (let i = w + 1; i < w * (h - 1) - 1; i++) {
          if (!img[i]) continue;
          const p = at.map(d => img[i + d]), n = p.reduce((a, b) => a + b, 0);
          if (n < 3 || n > 6) continue;                            // 3, not the paper's 2: with 2 an exact 45-degree line vanishes
          let ups = 0; for (let k = 0; k < 8; k++) if (!p[k] && p[(k + 1) % 8]) ups++;
          if (ups !== 1) continue;
          if (second ? p[0] * p[2] * p[6] || p[0] * p[4] * p[6] : p[0] * p[2] * p[4] || p[2] * p[4] * p[6]) continue;
          gone.push(i);
        }
        for (const i of gone) img[i] = 0;
        if (gone.length) changed = true;
      }
    }
    return img;
  }

  function trace(img, w, h) {                                      // one-pixel lines to lists of points, cut where lines meet
    const near = i => {                                            // a diagonal neighbour counts only where no straight one leads there
      const x = i % w, y = (i - x) / w, on = (dx, dy) => x + dx >= 0 && x + dx < w && y + dy >= 0 && y + dy < h && img[i + dy * w + dx];
      return AROUND.filter(([dx, dy]) => on(dx, dy) && !(dx && dy && (on(dx, 0) || on(0, dy)))).map(([dx, dy]) => i + dy * w + dx);
    };
    const used = new Set(), out = [], key = (a, b) => a < b ? a * w * h + b : b * w * h + a, links = new Map();
    for (let i = 0; i < w * h; i++) if (img[i]) links.set(i, near(i));
    const walk = (from, to) => {
      const line = [from]; let a = from, b = to;
      for (;;) {
        used.add(key(a, b)); line.push(b);
        const on = links.get(b).filter(c => c !== a && !used.has(key(b, c)));
        if (links.get(b).length !== 2 || !on.length) break;
        a = b; b = on[0];
      }
      out.push(line.map(i => [i % w, Math.floor(i / w)]));
    };
    for (const ends of [true, false]) for (const [i, n] of links)  // open ends and crossings first, then what is left: closed loops
      if (!ends || n.length !== 2) for (const j of n) if (!used.has(key(i, j))) walk(i, j);
    return out;
  }

  function join(lines, gap, touch = 3) {                           // two lines that go straight on are one stroke, also across the small hole a crossing leaves
    lines = lines.map(s => s.slice());
    const heading = (s, end) => { const n = s.length, k = Math.min(n - 1, 12), [a, b] = end ? [s[n - 1 - k], s[n - 1]] : [s[k], s[0]], d = dist(a, b) || 1; return [(b[0] - a[0]) / d, (b[1] - a[1]) / d]; };
    for (;;) {
      let best = null;
      for (let i = 0; i < lines.length; i++) for (let j = i + 1; j < lines.length; j++) for (const e of [0, 1]) for (const f of [0, 1]) {
        const p = e ? lines[i][lines[i].length - 1] : lines[i][0], q = f ? lines[j][lines[j].length - 1] : lines[j][0];
        const d = dist(p, q); if (d > gap) continue;
        const u = heading(lines[i], e), v = heading(lines[j], f), c = -(u[0] * v[0] + u[1] * v[1]);
        if (d > touch && ((q[0] - p[0]) * u[0] + (q[1] - p[1]) * u[1]) / d < 0.7) continue;
        if (c > 0.8 && (!best || c > best[0])) best = [c, i, j, e, f];
      }
      if (!best) return lines;
      const [, i, j, e, f] = best, a = e ? lines[i] : lines[i].reverse(), b = f ? lines[j].reverse() : lines[j];
      lines[i] = a.concat(b); lines.splice(j, 1);
    }
  }

  const corners = s => {                                           // the rig's planner reads a point given twice as a sharp corner
    const out = [];
    s.forEach((p, i) => { out.push(p); if (i && i < s.length - 1 && turnAt(s[i - 1], p, s[i + 1]) > 60) out.push(p.slice()); });
    return out;
  };

  function fromPicture(rgba, w, h) {
    const size = Math.max(w, h);
    let lines = trace(thin(darkLines(rgba, w, h), w, h), w, h).filter(s => length(s) > size * 0.02);
    if (lines.length > 400) lines = lines.sort((a, b) => length(b) - length(a)).slice(0, 400);     // a photo of a hedge: do not hang the page
    return join(lines, size * 0.03).filter(s => length(s) > size * 0.04).map(s => simplify(s, size / 260));
  }

  const box = strokes => {
    let l = Infinity, t = Infinity, r = -Infinity, b = -Infinity;
    for (const s of strokes) for (const [x, y] of s) { l = Math.min(l, x); r = Math.max(r, x); t = Math.min(t, y); b = Math.max(b, y); }
    return { left: l, top: t, wide: r - l, high: b - t };
  };

  // The order the pen takes them in: always the nearest end next, from below the middle. The rig's own planner does this better.
  function order(strokes, from) {
    const left = strokes.slice(), out = []; let at = from;
    while (left.length) {
      let best = [Infinity, 0, false];
      left.forEach((s, i) => { for (const back of [false, true]) { const d = dist(at, back ? s[s.length - 1] : s[0]); if (d < best[0]) best = [d, i, back]; } });
      const s = left.splice(best[1], 1)[0], go = best[2] ? s.slice().reverse() : s; out.push(go); at = go[go.length - 1];
    }
    return out;
  }

  const SPEED = 120, STOP = 10;                                    // mm/s, and seconds for each time the pen lifts or the rig turns on the spot
  function plan(strokes, longest) {                                // strokes in any unit, y down; longest: the longer side on the floor, in mm
    strokes = strokes.filter(s => s.length > 1 && length(s) > 0);
    if (!strokes.length) return null;
    const b = box(strokes), k = longest / Math.max(b.wide, b.high);
    const mm = order(strokes.map(s => s.map(([x, y]) => [(x - b.left) * k, (y - b.top) * k])), [b.wide * k / 2, b.high * k + 100]);
    const ink = mm.reduce((n, s) => n + length(s), 0), start = [b.wide * k / 2, b.high * k + 100];
    let up = 0, at = start; for (const s of mm) { up += dist(at, s[0]); at = s[s.length - 1]; } up += dist(at, start);
    const lifts = mm.length + mm.reduce((n, s) => n + s.filter((p, i) => i && i < s.length - 1 && turnAt(s[i - 1], p, s[i + 1]) > 60).length, 0);
    const wide = b.wide * k, high = b.high * k, seconds = (ink + up) / SPEED + lifts * STOP;
    const stop = high < 200 ? "Too flat: the robot's planner needs a drawing at least 20 cm high. Make it bigger, or draw something taller." : "";
    const warn = lifts > 90 || seconds > 1500 ? "That is a lot of lines for one marker. Fewer and longer ones draw better." : "";
    return { strokes: mm, start, wide, high, ink, up, lifts, seconds, stop, warn };
  }

  // The file for the rig's planner: {"strokes": [[[x, y], ...], ...]}, y down. height_mm is for the person who runs it.
  const file = p => JSON.stringify({ height_mm: Math.round(p.high), strokes: p.strokes.map(s => corners(s).map(([x, y]) => [Math.round(x * 10) / 10, Math.round(y * 10) / 10])) });

  // The drawing as text for a link: whole mm, x.y points joined by -, strokes by _. Only signs an address never has to escape,
  // because it passes through GitHub's form and perhaps its sign-in page. Too long for an address: fewer points, at most 10 mm off. Still too long, or a small stroke would vanish: null.
  const LONGEST = 5500;
  function pack(p) {
    for (const tol of [0, 2.5, 5, 10]) {
      const mm = p.strokes.map(s => (tol ? simplify(s, tol) : s).map(q => q.map(Math.round)));
      if (mm.some(s => !length(s))) return null;
      const text = "d1_" + mm.map(s => s.map(q => q.join(".")).join("-")).join("_");
      if (text.length <= LONGEST) return { text, tol };
    }
    return null;
  }
  function unpack(t) {                                             // anyone can write such a link, so nothing but this exact shape is read
    if (typeof t !== "string" || t.length > LONGEST || !t.startsWith("d1_")) return null;
    const out = [];
    for (const s of t.slice(3).split("_")) {
      const pts = s.split("-").map(q => /^\d{1,4}\.\d{1,4}$/.test(q) ? q.split(".").map(Number) : null);
      if (pts.length < 2 || pts.some(q => !q || q[0] > 2000 || q[1] > 2000)) return null;
      out.push(pts);
    }
    return out.some(s => length(s) > 0) ? out : null;
  }

  return { simplify, darkLines, thin, trace, join, corners, fromPicture, order, plan, file, pack, unpack, length, box };
})();
if (typeof module !== "undefined") module.exports = DrawPlan;

if (typeof document !== "undefined") (() => {
  const cv = document.getElementById("draw"), say = document.getElementById("draw-say"), $ = id => document.getElementById("draw-" + id);
  if (!cv || !cv.getContext) return;
  const g = cv.getContext("2d"), calm = matchMedia("(prefers-reduced-motion: reduce)").matches, SIDE = 1000;   // the sheet is SIDE by SIDE, whatever its size on screen
  const BOAT = [[[180, 640], [250, 760], [400, 800], [600, 800], [750, 760], [820, 640]], [[820, 640], [500, 660], [180, 640]], [[500, 655], [500, 180]],
    [[500, 180], [640, 330], [730, 580]], [[730, 580], [610, 600], [500, 590]], [[500, 240], [390, 380], [300, 580]], [[300, 580], [400, 600], [500, 590]],
    [[90, 870], [190, 840], [290, 870], [390, 900], [490, 870], [590, 840], [690, 870], [790, 900], [890, 870]]];
  let strokes = [], now = null, plan = null, run = null, note = "";

  const longest = () => Number($("size").value) * 10;
  const mmss = s => { const m = Math.max(1, Math.round(s / 60)); return m === 1 ? "1 minute" : m + " minutes"; };
  function changed() {
    const held = document.activeElement;
    run = null; plan = DrawPlan.plan(strokes, longest());
    $("size-say").textContent = (longest() / 1000).toFixed(1) + " m";
    $("save").disabled = !plan || !!plan.stop;                      // "go" and "send" stay on, and say what is missing when pressed
    for (const id of ["undo", "clear"]) $(id).disabled = !strokes.length;
    if (held && held.disabled) $("example").focus({ preventScroll: true });   // a button that switches itself off must not lose the keyboard's place
    const m = v => (v / 1000).toFixed(1);
    say.textContent = !plan ? note || "Draw here with a finger or the mouse, then press Send it to the robot." : (note ? note + " " : "") + (plan.stop ||
      `${m(plan.wide)} by ${m(plan.high)} m on the floor: ${plan.strokes.length} line${plan.strokes.length === 1 ? "" : "s"}, ${m(plan.ink)} m of ink, about ${mmss(plan.seconds)}. ${plan.warn}`);
    paint();
  }
  function fit() { const r = Math.min(devicePixelRatio || 1, 2), w = cv.clientWidth; cv.width = cv.height = w * r; g.setTransform(w * r / SIDE, 0, 0, w * r / SIDE, 0, 0); paint(); }
  function line(s, upTo) {
    g.beginPath(); g.moveTo(s[0][0], s[0][1]); let left = upTo;
    for (let i = 1; i < s.length && left > 0; i++) {
      const [a, b] = [s[i - 1], s[i]], d = Math.hypot(b[0] - a[0], b[1] - a[1]), f = d > left ? left / d : 1;
      g.lineTo(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); left -= d;
    }
    g.stroke();
  }
  function paint() {
    g.fillStyle = "#fbf8f1"; g.fillRect(0, 0, SIDE, SIDE); g.lineCap = g.lineJoin = "round"; g.lineWidth = 9;
    if (!run) { g.strokeStyle = "#17120d"; for (const s of strokes) line(s, Infinity); if (now && now.length > 1) line(now, Infinity); return; }
    g.strokeStyle = "#d9d2c3"; for (const s of run.ways) if (s.down) line(s.pts, Infinity);
    g.strokeStyle = "#17120d"; let left = run.at, where = null;
    for (const s of run.ways) {
      if (s.down) line(s.pts, left);
      if (left <= s.long && !where) where = along(s.pts, Math.max(0, left));
      left = Math.max(0, left - s.long);
    }
    robot(where || along(run.ways[run.ways.length - 1].pts, Infinity));
  }
  function along(s, l) {
    for (let i = 1; i < s.length; i++) {
      const [a, b] = [s[i - 1], s[i]], d = Math.hypot(b[0] - a[0], b[1] - a[1]);
      if (l <= d && d > 0 || i === s.length - 1) { const f = d ? Math.min(1, l / d) : 1; return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, Math.atan2(b[1] - a[1], b[0] - a[0])]; }
      l -= d;
    }
  }
  function robot([x, y, a]) {
    g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = "#23272b"; g.fillRect(-20, -44, 40, 16); g.fillRect(-20, 28, 40, 16);
    g.fillStyle = "#eceae4"; g.strokeStyle = "#23272b"; g.lineWidth = 3; g.beginPath(); g.rect(-42, -28, 84, 56); g.fill(); g.stroke();
    g.fillStyle = "#2f8f5b"; g.fillRect(-26, -16, 34, 32); g.fillStyle = "#f2c230"; g.fillRect(30, -16, 10, 32); g.restore();
  }
  function start() {
    const b = DrawPlan.box(strokes), k = Math.max(b.wide, b.high) / Math.max(plan.wide, plan.high), back = ([x, y]) => [b.left + x * k, b.top + y * k];
    const ways = []; let at = back(plan.start);
    const add = (pts, down) => { const long = DrawPlan.length(pts); if (long > 0) ways.push({ pts, down, long }); at = pts[pts.length - 1]; };
    for (const s of plan.strokes) { const p = s.map(back); add([at, p[0]], false); add(p, true); }
    run = { ways, at: 0, long: ways.reduce((n, s) => n + s.long, 0) };
    const lines = plan.strokes.length === 1 ? "one line" : plan.strokes.length + " lines";
    if (calm) { run.at = run.long; paint(); say.textContent = `Your device asks for less motion, so this is the end of the drive: ${lines} drawn, and the robot where the last one ends.`; return; }
    say.textContent = `Driving: ${lines}, much faster than the real robot.`;
    const mine = run; let last = 0;
    const step = ms => { if (run !== mine) return; if (last) run.at += Math.min(0.1, (ms - last) / 1000) * Math.max(500, run.long / 14); last = ms; paint(); if (run.at < run.long) requestAnimationFrame(step); else say.textContent = `Done: ${lines} drawn. The real one takes about ${mmss(plan.seconds)}.`; };
    requestAnimationFrame(step);
  }
  const place = e => { const r = cv.getBoundingClientRect(), c = v => Math.min(SIDE, Math.max(0, v * SIDE)); return [c((e.clientX - r.left) / r.width), c((e.clientY - r.top) / r.height)]; };
  cv.addEventListener("pointerdown", e => { if (now || e.button) return; e.preventDefault(); cv.setPointerCapture(e.pointerId); run = null; now = [place(e)]; now.id = e.pointerId; paint(); });
  cv.addEventListener("pointermove", e => {
    if (!now || e.pointerId !== now.id) return;
    const p = place(e), q = now[now.length - 1]; if (Math.hypot(p[0] - q[0], p[1] - q[1]) > 4) { now.push(p); paint(); }
  });
  const end = e => { if (!now || e.pointerId !== now.id) return; const s = now; now = null; if (DrawPlan.length(s) > 15) { strokes.push(DrawPlan.simplify(s, 4)); note = ""; } changed(); };
  cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
  const on = (id, f) => $(id).addEventListener("click", f);
  on("undo", () => { strokes.pop(); note = ""; changed(); });
  on("clear", () => { strokes = []; note = ""; changed(); });
  on("example", () => { strokes = BOAT.map(s => s.map(p => p.slice())); note = ""; changed(); });
  const ready = () => {
    if (plan && !plan.stop) return true;
    say.textContent = plan ? plan.stop : "The sheet is empty. Draw something on it first, or press Show me a boat.";
    return false;
  };
  on("go", () => { if (ready()) start(); });
  on("save", () => {
    const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([DrawPlan.file(plan)], { type: "application/json" }));
    a.download = "drawing-for-the-robot.json"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 10000);
  });
  const PAGE = "https://schultzzznet.github.io/schultzzznet/draw.html", FORM = "https://github.com/schultzzznet/schultzzznet/issues/new?template=drawing.yml&drawing=";
  on("send", () => {
    if (!ready()) return;
    const t = DrawPlan.pack(plan);
    if (!t) { say.textContent = "That drawing has too many small lines to send. Fewer and longer ones draw better."; return; }
    const a = document.createElement("a"); a.href = FORM + encodeURIComponent(PAGE + "#" + t.text); a.target = "_blank"; a.rel = "noopener"; a.textContent = "Open it here";
    window.open(a.href, "_blank", "noopener");
    say.textContent = `A form opens at GitHub with your drawing in it${t.tol ? `, made a little simpler to fit (at most ${t.tol === 10 ? "1 cm" : t.tol + " mm"} off)` : ""}. Tick the box and press Create there; that is when it is handed in. No form? `;
    say.append(a, ".");
  });
  function centred(got) {                                          // any strokes, made to fill most of the sheet
    const b = DrawPlan.box(got), s = SIDE * 0.86 / Math.max(b.wide, b.high, 1), l = (SIDE - b.wide * s) / 2, t = (SIDE - b.high * s) / 2;
    return got.map(q => q.map(([px, py]) => [l + (px - b.left) * s, t + (py - b.top) * s]));
  }
  function fromLink() {
    if (!location.hash.startsWith("#d1_")) return;
    const got = DrawPlan.unpack(location.hash.slice(1));
    if (got) { const b = DrawPlan.box(got); $("size").value = Math.round(Math.max(b.wide, b.high) / 100) * 10; strokes = centred(got); note = "This drawing came with the link."; }
    else note = "That link holds no drawing this page can read.";
    changed();
  }
  addEventListener("hashchange", fromLink);
  $("size").addEventListener("input", changed);
  $("file").addEventListener("change", e => {
    const f = e.target.files[0]; if (!f) return;
    const img = new Image(), url = URL.createObjectURL(f); e.target.value = "";
    img.onerror = () => { URL.revokeObjectURL(url); note = "Your browser cannot open that file as a picture."; changed(); };
    img.onload = () => {
      const k = 360 / Math.max(img.naturalWidth, img.naturalHeight, 1), w = Math.max(3, Math.round(img.naturalWidth * k)), h = Math.max(3, Math.round(img.naturalHeight * k));
      const c = document.createElement("canvas"); c.width = w; c.height = h; const x = c.getContext("2d"); x.imageSmoothingQuality = "high"; x.drawImage(img, 0, 0, w, h); URL.revokeObjectURL(url);
      const got = DrawPlan.fromPicture(x.getImageData(0, 0, w, h).data, w, h);
      if (got.length) { strokes = centred(got); note = ""; } else note = "No dark lines found in that picture. A drawing in dark pen on white paper works best.";
      changed();
    };
    img.src = url;
  });
  addEventListener("resize", fit); fit(); changed(); fromLink();
})();
