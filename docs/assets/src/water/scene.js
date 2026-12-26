/* One deterministic function, render(t), draws the 8 s loop from four plates that share one camera:
   kit-basin (empty), kit-dry (tube above the water), kit-leak (under water, one bubble stream), kit-pass (patched).
   ?w=&h=  frame size      &words=1  live type on top (banner and share cards), &words=2  FAIL and PASS only
   &lang=ar mirrored scene  &mark=0  no ring and no check (the website draws those itself over its video)
   &still=1 no shimmer (GIFs compress far better)
   A plate that is missing from art/ is drawn here as a stand-in of the same name and size. */
"use strict";
const Q = new URLSearchParams(location.search), AR = Q.get("lang") === "ar", WORDS = +Q.get("words") > 0,
  MARK = Q.get("mark") !== "0", STILL = Q.get("still") === "1", FLAT = Q.get("flat") === "1";
const W = +Q.get("w") || 1280, H = +Q.get("h") || 720, D = 8, PW = 1600, PH = 900, TAU = Math.PI * 2;
/* geometry of the plates, as fractions of the frame: waterline, hole, patch, and where the dry tube hangs */
const G = { wl: .405, hx: .2925, hy: .697, px: .2965, py: .721, fly: -.45, flyx: .027, drop: .09 };   /* drop: the dry tube hangs low, so a short screen shows all of it */
const NAMES = ["basin", "dry", "leak", "pass"];
const mk = (w, h) => Object.assign(document.createElement("canvas"), { width: w, height: h });
const clamp = v => v < 0 ? 0 : v > 1 ? 1 : v;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const ease = v => v * v * (3 - 2 * v);
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

/* ---------- stand-ins ---------- */
function standIn(name) {
  const c = mk(PW, PH), g = c.getContext("2d"), wl = G.wl * PH;
  const air = g.createLinearGradient(0, 0, 0, wl); air.addColorStop(0, "#cfe6e2"); air.addColorStop(1, "#e6f3ef");
  g.fillStyle = air; g.fillRect(0, 0, PW, PH);
  const w = g.createLinearGradient(0, wl, 0, PH); w.addColorStop(0, "#1596a0"); w.addColorStop(.45, "#075f69"); w.addColorStop(1, "#03262b");
  g.fillStyle = w; g.fillRect(0, wl, PW, PH - wl);
  g.fillStyle = "#fff"; g.globalAlpha = .7; g.fillRect(0, wl - 2, PW, 4); g.globalAlpha = 1;
  if (name === "basin") return c;
  const dy = name === "dry" ? -(G.hy - .20) * PH : 0, y = G.hy * PH + dy, x = G.hx * PW;
  const tube = () => { g.beginPath(); g.moveTo(-60, y - 80); g.bezierCurveTo(160, y - 130, x - 250, y + 6, x, y); g.bezierCurveTo(x + 260, y - 6, 720, y - 130, 930, y - 70); g.bezierCurveTo(1150, y - 10, 1250, y + 40, 1400, y - 30); g.bezierCurveTo(1520, y - 90, 1600, y - 130, 1680, y - 120); };
  g.lineCap = "round";
  [["#4a0f0c", 96, 0], ["#a92c1f", 84, 0], ["#d6472f", 54, -9]].forEach(([col, lw, off]) => { g.save(); g.translate(0, off); tube(); g.strokeStyle = col; g.lineWidth = lw; g.stroke(); g.restore(); });
  g.save(); g.translate(0, -24); g.filter = "blur(5px)"; tube(); g.strokeStyle = "rgba(255,195,174,.7)"; g.lineWidth = 12; g.stroke(); g.restore();
  g.save(); g.translate(1452, y - 52); g.rotate(-.47); g.fillStyle = "#4a0f0c"; g.fillRect(-30, -58, 60, 22); g.fillStyle = "#d9e1e3"; g.fillRect(-11, -112, 22, 62); g.fillStyle = "#1b1f20"; g.fillRect(-16, -130, 32, 22); g.restore();
  if (name === "leak") { seed = 11; for (let i = 0; i < 90; i++) { const k = rnd(), by = y - 40 - k * (y - 40 - wl), bx = x + Math.sin(k * 9) * 20 * k + (rnd() - .5) * 60 * k; bubble(g, bx, by, 2 + rnd() * rnd() * 18 * (.3 + k), 1); } }
  if (name === "pass") { g.save(); g.translate(x, y - 6); g.rotate(.06); g.fillStyle = "#c2ea4e"; g.beginPath(); g.roundRect(-46, -40, 92, 80, 18); g.fill(); g.restore(); }
  return c;
}
function bubble(g, x, y, r, a) {
  g.globalAlpha = a; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = "rgba(216,255,250,.14)"; g.fill();
  g.strokeStyle = "rgba(234,255,252,.9)"; g.lineWidth = Math.max(1, r * .12); g.stroke();
  g.beginPath(); g.arc(x - r * .35, y - r * .35, r * .22, 0, TAU); g.fillStyle = "#fff"; g.fill(); g.globalAlpha = 1;
}

/* ---------- plates ---------- */
const plates = {}, used = {};
let leakQuiet;
function load(name) {
  return new Promise(res => {
    const i = new Image();
    i.onload = () => { const c = mk(PW, PH), s = Math.max(PW / i.width, PH / i.height); c.getContext("2d").drawImage(i, (PW - i.width * s) / 2, (PH - i.height * s) / 2, i.width * s, i.height * s); used[name] = "art"; res(c); };
    i.onerror = () => { used[name] = "stand-in"; res(standIn(name)); };
    i.src = "art/kit-" + name + ".webp";
  });
}
/* a tube alone, cut out of its plate along its traced outline, so it can travel through the water.
   Points are [x, y] on the 1672 x 941 originals, doubled and offset as traced on a 2x crop. */
const at = (ox, oy, list) => list.match(/\d+,\d+/g).map(p => { const [a, b] = p.split(",").map(Number); return [(ox + a / 2) / 1672 * PW, (oy + b / 2) / 941 * PH]; });
const DRY = at(400, 30, "875,33 1080,40 1280,58 1440,85 1560,125 1640,175 1668,235 1660,300 1610,360 1520,415 1380,455 1200,484 950,496 700,494 500,470 330,430 200,380 122,320 100,262 117,200 172,147 282,97 422,62 650,41");
const DRYVALVE = at(400, 30, "1625,240 1720,224 1735,206 1788,203 1797,238 1782,262 1730,276 1645,298");
const SUNK = at(380, 500, "865,47 1060,51 1250,69 1420,101 1558,146 1658,206 1706,270 1716,330 1703,400 1658,464 1578,519 1450,568 1300,608 1100,630 900,638 700,626 520,598 360,558 232,509 142,449 97,390 84,320 97,261 142,201 232,142 352,97 520,67 700,52");
const OPENING = at(380, 500, "475,303 560,282 700,266 870,261 1060,264 1200,278 1322,305 1250,325 1100,342 930,348 750,338 600,325");
const VALVE = at(380, 500, "1665,345 1760,322 1775,306 1850,304 1866,370 1785,398 1700,412 1672,400");
const PATCH = at(380, 500, "190,276 312,290 268,436 146,412");
const trace = (g, pts) => { pts.forEach((p, i) => g[i ? "lineTo" : "moveTo"](p[0], p[1])); g.closePath(); };
function sprite(src, shapes) {
  const c = mk(PW, PH), g = c.getContext("2d");
  g.filter = "blur(.8px)"; g.beginPath(); shapes.forEach(p => trace(g, p)); g.fill("evenodd"); g.filter = "none";
  g.globalCompositeOperation = "source-in"; g.drawImage(src, 0, 0); return c;
}
function both(a, b) { const c = mk(PW, PH), g = c.getContext("2d"); g.drawImage(a, 0, 0); g.drawImage(b, 0, 0); return c; }
let spr = {};
function sprites() {
  spr.dry = both(sprite(plates.dry, [DRY]), sprite(plates.dry, [DRYVALVE]));
  spr.pass = both(sprite(plates.pass, [SUNK, OPENING]), sprite(plates.pass, [VALVE]));
  spr.leak = both(spr.pass, sprite(plates.leak, [PATCH]));   /* the same tube before the patch: the hole */
  spr.patch = sprite(plates.pass, [PATCH]);
  const low = mk(PW, PH); low.getContext("2d").drawImage(spr.dry, 0, G.drop * PH); spr.dry = low;
  const dry = mk(PW, PH), g = dry.getContext("2d"); g.drawImage(plates.basin, 0, 0);
  g.save(); g.beginPath(); g.rect(0, G.wl * PH - 40, PW, 70); g.clip(); g.globalAlpha = .28; g.filter = "blur(3px)"; g.translate(0, 2 * (G.wl - .012) * PH); g.scale(1, -1); g.drawImage(low, 0, 0); g.restore();
  g.drawImage(low, 0, 0); plates.dry = dry;
}
/* the leak plate with its painted stream hidden: the water above the tube comes from the empty basin */
function quiet() {
  const c = mk(PW, PH), g = c.getContext("2d"), top = mk(PW, PH), t = top.getContext("2d");
  g.drawImage(plates.leak, 0, 0);
  t.filter = "blur(8px)"; t.fillStyle = "#000"; t.fillRect(.225 * PW, .30 * PH, .125 * PW, .325 * PH); t.filter = "none";
  t.globalCompositeOperation = "source-in"; t.drawImage(plates.basin, 0, 0); g.drawImage(top, 0, 0); g.drawImage(sprite(plates.leak, [SUNK, OPENING]), 0, 0); return c;
}

/* ---------- the loop ---------- */
const cv = document.getElementById("c"), x = cv.getContext("2d"), work = mk(W, H), wg = work.getContext("2d");
cv.width = W; cv.height = H;
const S = Math.max(W / PW, H / PH), OX = (W - PW * S) / 2, OY = (H - PH * S) / 2;
const put = (g, img, a = 1, dy = 0) => { if (a <= 0) return; g.globalAlpha = a; g.drawImage(img, OX, OY + dy * S, PW * S, PH * S); g.globalAlpha = 1; };

function timeline(t) {
  return {
    go: seg(t, .95, 1.15),                                       /* the dry plate hands over to the tube alone */
    push: ease(seg(t, 1.05, 2.0)),                               /* and it goes under */
    wet: seg(t, 1.85, 2.15),                                     /* the leak plate */
    stream: ease(seg(t, 2.3, 2.9)),                              /* the painted stream climbs from the hole */
    off: seg(t, 3.95, 4.2),                                      /* the stream stops: the tube is lifted */
    lift: ease(seg(t, 4.05, 4.65)) * (1 - ease(seg(t, 5.15, 5.8))),
    patch: ease(seg(t, 4.6, 4.95)),                              /* the patch is pressed on */
    still: seg(t, 5.65, 5.95),                                   /* the pass plate: flat water */
    back: ease(seg(t, 7.1, 7.8)),                                /* out again: the loop closes on the dry tube */
    home: seg(t, 7.72, 7.98),
    ring: seg(t, 2.7, 3.0) * (1 - seg(t, 3.9, 4.1)),
    check: ease(seg(t, 4.95, 5.35)) * (1 - seg(t, 7.0, 7.25)),
    fail: seg(t, 2.8, 3.1) * (1 - seg(t, 4.0, 4.2)),
    pass: seg(t, 5.9, 6.2) * (1 - seg(t, 7.0, 7.3))
  };
}

/* one tube sprite, moved by (dx, dy) plate fractions; what is under the line takes the water's colour */
const wet = mk(PW, PH), wt = wet.getContext("2d");
function tube(img, dx, dy, a = 1, patch = 0) {
  wt.globalCompositeOperation = "source-over"; wt.globalAlpha = 1; wt.clearRect(0, 0, PW, PH); wt.drawImage(img, dx * PW, dy * PH);
  if (patch > 0) {
    const z = 1 + .7 * (1 - patch), cx = (G.px + dx) * PW, cy = (G.py + dy) * PH;
    wt.globalAlpha = patch; wt.save(); wt.translate(cx, cy); wt.scale(z, z); wt.drawImage(spr.patch, -G.px * PW, -G.py * PH); wt.restore(); wt.globalAlpha = 1;
  }
  wt.globalCompositeOperation = "source-atop"; wt.fillStyle = "rgba(6,92,104,.1)"; wt.fillRect(0, G.wl * PH, PW, PH);
  put(wg, wet, a);
}

function scene(t) {
  const k = timeline(t), wl = OY + G.wl * PH * S;
  wg.clearRect(0, 0, W, H); put(wg, plates.basin);
  if (t < 1.15) { put(wg, plates.dry, 1 - k.go); if (k.go > 0) tube(spr.dry, 0, 0, k.go); }
  else if (t < 2.15) { put(wg, leakQuiet, k.wet); if (k.wet < 1) tube(spr.dry, -G.flyx * k.push, -G.fly * k.push, 1 - k.wet); }
  else if (t < 4.0) {
    put(wg, leakQuiet);
    const bottom = OY + (G.hy * PH + 14) * S, top = bottom - (bottom - (OY + .3 * PH * S)) * k.stream;
    wg.save(); wg.beginPath(); wg.rect(0, top, W, bottom - top); wg.clip(); put(wg, plates.leak); wg.restore();
  } else if (t < 5.65) {
    put(wg, leakQuiet, 1 - k.off); put(wg, plates.leak, 1 - k.off);
    tube(spr.leak, 0, -.13 * k.lift, 1, k.patch);
  } else if (t < 7.1) { tube(spr.pass, 0, 0); put(wg, plates.pass, k.still); }
  else {
    put(wg, plates.pass, 1 - seg(t, 7.1, 7.25));
    if (t >= 7.2) tube(spr.pass, G.flyx * k.back, G.fly * k.back, 1 - k.home);
    else tube(spr.pass, 0, 0, seg(t, 7.1, 7.2));
    put(wg, plates.dry, k.home);
  }

  /* water: slow refraction below the line, a splash of it when the tube goes through */
  x.drawImage(work, 0, 0);
  const splash = Math.max(Math.sin(Math.PI * seg(t, 1.45, 2.45)), Math.sin(Math.PI * seg(t, 7.2, 7.9)) * .6);
  const amp = FLAT ? 0 : (STILL ? 0 : 1.2 * (1 - .9 * k.still * (1 - k.back))) + 8 * splash;
  if (amp > .05) for (let y = Math.ceil(wl) + 2; y < H; y += 3) {
    const d = (y - wl) / (H - wl), dx = amp * S * (1 - d * .6) * Math.sin(y * .055 + t / D * TAU * 6);
    x.drawImage(work, 0, y, W, 3, dx - 12, y, W + 24, 3);
  }
  bubbles(t, k, wl);
  if (splash > 0) ripples(t, wl, splash);
  return k;
}

/* a few live bubbles ride the painted stream; each is a function of t, so any frame renders alone */
const B = (() => { seed = 29; return Array.from({ length: 13 }, (_, i) => ({ o: i / 13, j: rnd() - .5, r: 2 + rnd() * rnd() * 7, p: rnd() * TAU })); })();
function bubbles(t, k, wl) {
  const on = k.stream * (1 - k.off);
  if (on <= 0) return;
  const hx = OX + G.hx * PW * S, y0 = OY + (G.hy * PH - 12) * S, rise = y0 - wl;
  for (const b of B) {
    const age = ((t - 2.3) * .7 + b.o) % 1;
    if (age > k.stream) continue;
    const dx = (Math.sin(age * 13 + b.p) * 7 + b.j * 14) * (.3 + age) - 9 * age;
    bubble(x, hx + dx * S, y0 - rise * age, b.r * (.5 + age * .6) * S, on * (age > .93 ? (1 - age) / .07 : .9));
  }
}
function ripples(t, wl, a) {
  x.strokeStyle = "#fff"; x.lineWidth = 2 * S;
  for (let i = 0; i < 4; i++) {
    const f = (t * 1.1 + i / 4) % 1;
    x.globalAlpha = a * (1 - f) * .55; x.beginPath(); x.ellipse(OX + G.hx * PW * S, wl, (40 + f * 420) * S, (4 + f * 16) * S, 0, 0, TAU); x.stroke();
  }
  x.globalAlpha = 1;
}

/* the ring finds the hole; the check of the logo lands on the patch (never mirrored) */
function marks(k, mx) {
  if (k.ring > 0) { x.globalAlpha = k.ring; x.strokeStyle = "#ff8a70"; x.lineWidth = 5 * S; x.beginPath(); x.arc(mx(OX + G.hx * PW * S), OY + G.hy * PH * S, (50 + 46 * (1 - k.ring)) * S, 0, TAU); x.stroke(); x.globalAlpha = 1; }
  if (k.check > 0) {
    const u = 1.45 * S;
    x.save(); x.translate(mx(OX + G.px * PW * S) - 32 * u, OY + (G.py - .13 * k.lift) * PH * S - 32 * u); x.scale(u, u); x.setLineDash([60 * k.check, 99]);
    x.strokeStyle = "#0e1311"; x.lineWidth = 7; x.lineCap = x.lineJoin = "round"; x.stroke(new Path2D("M18 33.5l9.5 9.5L46.5 21")); x.restore();
  }
}

/* ---------- words ---------- */
const words = document.getElementById("words");
const MARKSVG = '<svg viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="13" fill="#c2ea4e"/><path d="M18 33.5l9.5 9.5L46.5 21" fill="none" stroke="#0e1311" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function buildWords() {
  const L = n => "<bdi dir='ltr'>" + n + "</bdi>";
  words.hidden = false; if (Q.get("words") === "2") words.className = "verdicts"; words.dir = AR ? "rtl" : "ltr"; document.documentElement.lang = AR ? "ar" : "en";
  words.innerHTML = '<div class="scrim"></div><div class="brand">' + MARKSVG + "NJ-Kit</div>" +
    (AR ? "<h1>ضعها تحت<br>الماء.</h1><p class='sub'>مهارات لـ " + L("Claude Code") + "<br>تنتهي كلٌّ منها بـ " + L("PASS") + " أو " + L("FAIL") + "</p>"
        : "<h1>Put it under<br>water.</h1><p class='sub'>Claude Code skills that end<br>in a script: PASS or FAIL.</p>") +
    "<div class='v fail'>FAIL</div><div class='cap cf'>" + (AR ? "يُسمّي الملف<br>والسطر والقاعدة." : "It names the file,<br>the line, the rule.") + "</div>" +
    "<div class='v pass'>PASS</div><div class='cap cp'>" + (AR ? "إصلاح واحد،<br>ثم فحص من جديد." : "One fix,<br>run again.") + "</div>" +
    "<img class='sig' src='art/signature.png' alt=''>";
}

window.render = function (t) {
  t = ((t % D) + D) % D;
  x.save(); if (AR) { x.translate(W, 0); x.scale(-1, 1); }
  const k = scene(t); x.restore();
  if (MARK) marks(k, AR ? v => W - v : v => v);
  if (WORDS) for (const [sel, a] of [[".fail", k.fail], [".cf", k.fail], [".pass", k.pass], [".cp", k.pass]]) words.querySelector(sel).style.opacity = a;
  return true;
};

document.getElementById("stage").style.cssText = "width:" + W + "px;height:" + H + "px";
window.ready = (async () => {
  for (const n of NAMES) plates[n] = await load(n);
  sprites(); leakQuiet = quiet();
  if (FLAT) {                                   /* GIFs: one basin all through, so only the tube changes from frame to frame */
    const on = (...layers) => { const c = mk(PW, PH), g = c.getContext("2d"); for (const l of layers) g.drawImage(l, 0, 0); return c; };
    const column = mk(PW, PH), cg = column.getContext("2d");        /* the stream alone, soft-edged, so no box shows */
    cg.filter = "blur(14px)"; cg.fillStyle = "#000"; cg.beginPath(); cg.ellipse(G.hx * PW, .385 * PH, .045 * PW, .045 * PH, 0, 0, TAU); cg.rect((G.hx - .016) * PW, .39 * PH, .032 * PW, .25 * PH); cg.fill();
    cg.filter = "none"; cg.globalCompositeOperation = "source-in"; cg.drawImage(plates.leak, 0, 0);
    leakQuiet = on(plates.basin, spr.leak);
    Object.assign(plates, { dry: plates.dry, leak: on(plates.basin, column, spr.leak), pass: on(plates.basin, spr.pass) });
  }
  if (WORDS) buildWords();
  await document.fonts.load("900 40px 'NJ Sans'", "PASS تم"); await document.fonts.ready;
  if (WORDS) await Promise.all([...words.querySelectorAll("img")].map(i => i.decode()));
  render(3.6); return used;
})();
