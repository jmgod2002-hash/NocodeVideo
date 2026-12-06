// Rendu des miniatures : miniature.html → renders/miniature-tiktok-1080x1920.png et renders/miniature-youtube-1280x720.png
// Usage (depuis video-XXX/) : node scripts/miniature.js [suffixe]
const path = require("path");
const puppeteer = require(path.join(__dirname, "../node_modules/puppeteer-core"));
const suf = process.argv[2] ? "-" + process.argv[2] : "";
(async () => {
  const b = await puppeteer.launch({ executablePath: "/opt/pw-browsers/chromium", headless: true, args: ["--no-sandbox"] });
  const p = await b.newPage();
  await p.setViewport({ width: 1400, height: 2800, deviceScaleFactor: 1 });
  await p.goto("file://" + path.join(__dirname, "../miniature.html"), { waitUntil: "load" });
  await p.evaluate(() => document.fonts.ready);
  for (const [id, nom] of [["tk", "tiktok-1080x1920"], ["tk2", "tiktok-v2-1080x1920"], ["yt", "youtube-1280x720"], ["ev", "evenement-1600x900"]]) {
    if (!(await p.$("#" + id))) continue;
    const out = path.join(__dirname, `../renders/miniature-${nom}${suf}.png`);
    await (await p.$("#" + id)).screenshot({ path: out });
    console.log("ok", out);
  }
  await b.close();
})();
