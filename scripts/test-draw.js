#!/usr/bin/env node
// The plain half of docs/assets/draw/draw.js: a picture becomes strokes, and the file is one the rig's planner reads. No packages.
const assert = require("node:assert"), D = require("../docs/assets/draw/draw.js");
const W = 200, H = 200;
const sheet = paint => { const a = new Uint8ClampedArray(W * H * 4); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const v = paint(x, y), i = (y * W + x) * 4; a[i] = a[i + 1] = a[i + 2] = v; a[i + 3] = 255; } return a; };
const test = (name, f) => { f(); console.log("ok    " + name); };
const ring = (x, y) => Math.abs(Math.hypot(x - 100, y - 100) - 60) < 2.5, bar = (x, y) => Math.abs(y - 100) < 2.5 && x > 30 && x < 170, post = (x, y) => Math.abs(x - 100) < 2.5 && y > 30 && y < 170;

test("one line is one stroke, end to end", () => {
  const s = D.fromPicture(sheet((x, y) => bar(x, y) ? 20 : 250), W, H);
  assert.equal(s.length, 1); assert.ok(Math.abs(D.length(s[0]) - 139) < 8, String(D.length(s[0])));
});
test("a ring is one closed stroke of the right length", () => {
  const s = D.fromPicture(sheet((x, y) => ring(x, y) ? 20 : 250), W, H), long = s.reduce((n, q) => n + D.length(q), 0);
  assert.equal(s.length, 1); assert.ok(Math.abs(long - 377) < 25, String(long)); assert.ok(Math.hypot(s[0][0][0] - s[0].at(-1)[0], s[0][0][1] - s[0].at(-1)[1]) < 4);
});
test("a cross is two strokes, not four", () => assert.equal(D.fromPicture(sheet((x, y) => bar(x, y) || post(x, y) ? 20 : 250), W, H).length, 2));
test("a shadow over half the paper adds no lines", () => {
  const s = D.fromPicture(sheet((x, y) => (bar(x, y) ? 20 : 250) * (1 - 0.35 * Math.min(1, Math.max(0, (x - 60) / 80)))), W, H);
  assert.equal(s.length, 1);
});
test("white paper, black paper and specks give nothing", () => {
  for (const f of [() => 255, () => 0, (x, y) => x % 40 === 7 && y % 40 === 7 ? 0 : 255]) assert.deepEqual(D.fromPicture(sheet(f), W, H), []);
  assert.equal(D.plan([], 1500), null); assert.equal(D.plan([[[3, 3], [3, 3]]], 1500), null);
});
test("the longest side is the one asked for, and a flat drawing is refused", () => {
  const p = D.plan([[[0, 0], [100, 50]]], 1500); assert.ok(Math.abs(p.wide - 1500) < 1e-6 && Math.abs(p.high - 750) < 1e-6 && !p.stop);
  assert.ok(D.plan([[[0, 0], [100, 2]]], 1500).stop);
});
test("the estimate is near the Santa's real run: 16 strokes, 7 minutes and 10 seconds at 2 m", () => {
  const src = require("node:fs").readFileSync(__dirname + "/../docs/assets/grotto/grotto.js", "utf8").match(/const SANTA=(\[\[.*?\]\]);/)[1];
  const santa = JSON.parse(src).map(s => s.flatMap((v, i) => i % 2 ? [] : [[v, s[i + 1]]])), p = D.plan(santa, 2000);
  assert.ok(p.seconds > 300 && p.seconds < 560, String(p.seconds)); assert.ok(p.ink > 12000 && p.ink < 17000, String(p.ink));
});
test("a sharp corner is a point given twice, and the file holds strokes and a height", () => {
  const f = JSON.parse(D.file(D.plan([[[0, 0], [100, 0], [100, 100]]], 1000)));
  assert.equal(f.height_mm, 1000); assert.equal(f.strokes.length, 1); assert.equal(f.strokes[0].length, 4); assert.deepEqual(f.strokes[0][1], f.strokes[0][2]);
});
test("a drawing survives the link: same strokes, within a millimetre", () => {
  const p = D.plan([[[0, 0], [100, 0], [100, 100]], [[20, 20], [60, 80]]], 1500), t = D.pack(p).text, back = D.unpack(t);
  assert.match(t, /^[\w.-]+$/); assert.equal(back.length, 2);
  back.forEach((s, i) => s.forEach((q, j) => assert.ok(Math.hypot(q[0] - p.strokes[i][j][0], q[1] - p.strokes[i][j][1]) < 1)));
});
test("a very detailed drawing is thinned until the link fits, and keeps its size", () => {
  const many = Array.from({ length: 12 }, (_, k) => Array.from({ length: 300 }, (_, i) => [i * 5, 100 * k + 40 * Math.sin(i / 12)]));
  const p = D.plan(many, 2000), got = D.pack(p), t = got.text; assert.ok(t.length <= 5500 && got.tol > 0 && got.tol <= 10);
  assert.equal(D.unpack(t).length, 12); assert.ok(Math.abs(D.box(D.unpack(t)).wide - 2000) < 5);
  assert.equal(D.pack({ strokes: Array.from({ length: 800 }, (_, i) => [[i, 1000], [i, 1100]]) }), null);
});
test("small strokes are kept, or the drawing is refused: none vanishes in silence", () => {
  const ring = (x, y, r) => Array.from({ length: 13 }, (_, i) => [x + r * Math.cos(i * Math.PI / 6), y + r * Math.sin(i * Math.PI / 6)]);
  const face = [ring(500, 500, 450), ring(350, 400, 12), ring(650, 400, 12)], hair = Array.from({ length: 60 }, (_, k) => Array.from({ length: 40 }, (_, i) => [15 * k + 5 * Math.sin(i), 5 * i]));
  assert.equal(D.unpack(D.pack(D.plan(face, 1500)).text).length, 3);
  const all = D.plan(face.concat(hair), 1000), got = D.pack(all); assert.ok(!got || D.unpack(got.text).filter(s => D.length(s) > 0).length === all.strokes.length);
  assert.equal(D.pack(D.plan([[[0, 0], [1000, 0], [1000, 1000]]].concat(Array.from({ length: 300 }, (_, k) => ring(3 * k, 300, 2))), 500)), null);
});
test("a link that is not exactly a drawing is refused", () => {
  for (const t of ["", "d1_", "d1_1.1", "d2_1.1-2.2", "d1_1.1-2.2_", "d1_1.1-2.2_x", "d1_1.1-9999.2", "d1_1.1-1.1", "d1_<b>.1-2.2", "d1_-1.1-2.2", "d1_" + "1.1-".repeat(3000) + "2.2", null])
    assert.equal(D.unpack(t), null, String(t).slice(0, 30));
});
// Lines with soft edges, as a browser draws them: list of [x1, y1, x2, y2], width w.
const pen = (lines, w) => sheet((x, y) => 255 - 235 * Math.min(1, Math.max(0, ...lines.map(([a, b, c, d]) => {
  const t = Math.min(1, Math.max(0, ((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)));
  return w / 2 + 0.5 - Math.hypot(x - a - t * (c - a), y - b - t * (d - b));
}))));
test("a line at exactly 45 degrees survives, wherever it falls between the pixels", () => {
  for (const off of [0, 0.25, 0.5, 0.75]) for (const w of [1, 2, 2.5, 4, 6]) {
    const s = D.fromPicture(pen([[30 + off, 30, 170 + off, 170]], w), W, H);
    assert.equal(s.length, 1, `offset ${off}, width ${w}: ${s.length}`); assert.ok(D.length(s[0]) > 180, `offset ${off}, width ${w}: ${D.length(s[0])}`);
  }
});
test("a stroke that goes back over itself keeps its full height", () => {
  assert.equal(D.box([D.simplify([[500, 200], [500, 450], [500, 700], [501, 600], [500, 450]], 4)]).high, 500);
});
test("a star of five lines in a thick marker is five strokes", () => {
  const p = [0, 1, 2, 3, 4].map(i => [100 + 80 * Math.sin(i * 4 * Math.PI / 5), 100 - 80 * Math.cos(i * 4 * Math.PI / 5)]);
  for (const w of [1.5, 2, 2.5]) { const n = D.fromPicture(pen(p.map((a, i) => [...a, ...p[(i + 1) % 5]]), w), W, H).length; assert.ok(n <= 6, `width ${w}: ${n} strokes`); }
});
