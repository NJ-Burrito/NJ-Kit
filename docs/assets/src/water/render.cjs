/* One command rebuilds every picture of the site and the README from this folder:
     node docs/assets/src/water/render.cjs [--art <folder with the raw kit-*.png>] [--only stills|video|gif]
   Needs ffmpeg and Playwright (set PLAYWRIGHT to its package path if it is not installed here). Headless only. */
const fs = require("fs"), path = require("path"), http = require("http"), os = require("os");
const { execFileSync } = require("child_process");
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");
const HERE = __dirname, ROOT = path.resolve(HERE, "../../../.."), ART = path.join(HERE, "art");
const arg = n => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : null; };
const only = arg("--only"), want = k => !only || only === k;
const ff = (...a) => execFileSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", ...a], { stdio: "inherit" });
const out = (...p) => path.join(ROOT, ...p);
const kb = f => Math.round(fs.statSync(f).size / 1024) + " KB";

const raw = arg("--art");
if (raw) for (const n of ["basin", "dry", "leak", "pass"]) {
  const src = path.join(raw, "kit-" + n + ".png");
  if (fs.existsSync(src)) ff("-i", src, "-vf", "scale=1600:900:force_original_aspect_ratio=increase,crop=1600:900", "-quality", "82", path.join(ART, "kit-" + n + ".webp"));
}

const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".webp": "image/webp", ".png": "image/png", ".woff2": "font/woff2" };
const server = http.createServer((q, r) => {
  const f = path.join(ROOT, decodeURIComponent(q.url.split("?")[0]));
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" }); r.end(e ? "" : d); });
});

(async () => {
  await new Promise(ok => server.listen(0, "127.0.0.1", ok));
  const base = "http://127.0.0.1:" + server.address().port + "/docs/assets/src/water/scene.html";
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "njk-water-"));
  const browser = await chromium.launch({ channel: "chrome", headless: true });
  try {
    const page = await browser.newPage();
    page.on("pageerror", e => { console.error(e.message); process.exitCode = 1; });
    const open = async (w, h, q) => {
      await page.setViewportSize({ width: w, height: h });
      await page.goto(base + "?w=" + w + "&h=" + h + q);
      const used = await page.evaluate(() => window.ready);
      console.log(q, JSON.stringify(used));
    };
    const shot = async (t, file) => { await page.evaluate(t => window.render(t), t); await page.screenshot({ path: file }); };
    const frames = async (name, fps) => {
      const d = path.join(tmp, name); fs.mkdirSync(d);
      for (let i = 0; i < 8 * fps; i++) {
        const url = await page.evaluate(t => { window.render(t); return document.getElementById("c").toDataURL("image/jpeg", .95); }, i / fps);
        fs.writeFileSync(path.join(d, String(i).padStart(4, "0") + ".jpg"), Buffer.from(url.slice(url.indexOf(",") + 1), "base64"));
      }
      return d;
    };
    const shots = async (name, fps) => {
      const d = path.join(tmp, name); fs.mkdirSync(d);
      for (let i = 0; i < 8 * fps; i++) await shot(i / fps, path.join(d, String(i).padStart(4, "0") + ".png"));
      return d;
    };
    const gif = (dir, ext, fps, width, file) => ff("-framerate", String(fps), "-i", path.join(dir, "%04d." + ext), "-vf",
      "scale=" + width + ":-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle", "-loop", "0", file);

    if (want("stills")) {
      /* page pictures cut from the plates: the two close-ups, the tiled wall, the depths, the rubber, the surface */
      const cut = (plate, vf, name, q = "78") => ff("-i", path.join(ART, "kit-" + plate + ".webp"), "-vf", vf, "-quality", q, out("site/assets/" + name + ".webp"));
      cut("leak", "crop=384:387:280:360,scale=640:-2:flags=lanczos", "close-fail");
      cut("pass", "crop=384:387:280:360,scale=640:-2:flags=lanczos", "close-pass");
      cut("basin", "crop=400:510:0:390", "wall", "70");
      cut("basin", "crop=1600:510:0:390,split[a][b];[b]vflip[c];[a][c]vstack,gblur=sigma=2.5,scale=1280:-2", "deep", "55");
      cut("dry", "crop=704:234:464:92,scale=1280:-2:flags=lanczos", "rubber");
      cut("dry", "null", "surface", "74");
      await open(1280, 640, "&words=1&still=1");
      await shot(3.6, out("site/banner.png")); fs.copyFileSync(out("site/banner.png"), out("docs/assets/banner.png"));
      ff("-i", out("site/banner.png"), "-quality", "80", out("site/assets/banner-poster.webp"));
      await open(1280, 640, "&words=1&still=1&lang=ar");
      await shot(3.6, out("site/og-ar.png"));
      await open(1280, 720, "&mark=0");
      await shot(3.6, path.join(tmp, "p.png"));
      ff("-i", path.join(tmp, "p.png"), "-quality", "74", out("site/assets/hero-poster.webp"));
    }
    if (want("video")) {
      await open(1280, 720, "&mark=0");
      const d = await frames("v", 24), seq = ["-framerate", "24", "-i", path.join(d, "%04d.jpg"), "-an", "-vf", "scale=in_range=full:out_range=tv,format=yuv420p", "-color_range", "tv"];
      ff(...seq, "-c:v", "libx264", "-preset", "slow", "-crf", "29", "-movflags", "+faststart", out("site/assets/hero.mp4"));
      ff(...seq, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "42", "-row-mt", "1", out("site/assets/hero.webm"));
    }
    if (want("gif")) {
      await open(1280, 640, "&words=1&still=1&flat=1");
      const d = await shots("g", 10);
      gif(d, "png", 10, 880, out("docs/assets/banner.gif")); fs.copyFileSync(out("docs/assets/banner.gif"), out("site/assets/banner.gif"));
      await open(1280, 720, "&words=2&still=1&flat=1");
      const h = await shots("h", 10);
      gif(h, "png", 10, 640, out("docs/assets/hero.gif")); fs.copyFileSync(out("docs/assets/hero.gif"), out("site/assets/hero.gif"));
    }
  } finally {
    await browser.close(); server.close();
    console.log("frames left in " + tmp);
  }
  for (const f of ["site/banner.png", "site/og-ar.png", "site/assets/hero-poster.webp", "site/assets/banner-poster.webp", "site/assets/hero.mp4", "site/assets/hero.webm", "docs/assets/banner.gif", "docs/assets/hero.gif"])
    if (fs.existsSync(out(f))) console.log(f, kb(out(f)));
})();
