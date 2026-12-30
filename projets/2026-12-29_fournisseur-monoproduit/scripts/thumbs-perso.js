// Miniatures (DA papier) : détoure le présentateur de index.html dans une expression choisie, puis photographie les pages de miniature.
//   node scripts/thumbs-perso.js [expression] [pose] [-vN]  → assets/thumb-perso.png, SORTIES/…/miniature-vN-tiktok.png
const puppeteer = require("puppeteer-core");
const path = require("path");
const fs = require("fs");

const ROOT = path.resolve(__dirname, "..");
const SORTIE_DU_JOUR = (() => { const d = new Date(); return path.join(ROOT, "..", "..", "SORTIES", `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}_${path.basename(ROOT).replace(/^(video-|\d{4}-\d{2}-\d{2}_)/, "")}`); })();
const CHROME = process.env.CHROME || { win32: "C:/Program Files/Google/Chrome/Application/chrome.exe", darwin: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" }[process.platform] || "/usr/bin/google-chrome";
const url = (f, q = "") => "file:///" + path.join(ROOT, f).replace(/\\/g, "/") + q;
const EXPR = process.argv[2] || "surpris", POSE = process.argv[3] || "pointe", V = process.argv[4] || "", TT = +(process.argv[5] || 0.5); // V : suffixe de version, ex. "-v2"

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, args: [...(process.getuid && process.getuid() === 0 ? ["--no-sandbox"] : []), "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=1"] });
  const page = await browser.newPage();
  page.on("pageerror", (e) => console.error("[page]", e.message));
  await page.setViewport({ width: 1080, height: 1920 });
  await page.goto(url("index.html", "?render=1"), { waitUntil: "load" });
  await page.evaluate(() => window.__ready);
  await page.evaluate((expr, pose, tt) => {
    window.__seek(tt);
    const $ = (id) => document.getElementById(id);
    ["paper", "ui", "prog", "hud", "bgs", "mid", "fg", "streak"].forEach((id) => $(id) && ($(id).style.visibility = "hidden"));
    document.documentElement.style.background = document.body.style.background = "transparent";
    Object.assign($("stage").style, { background: "transparent", filter: "none", opacity: "1" });
    if ($("scene")) Object.assign($("scene").style, { filter: "none", clipPath: "none", visibility: "visible", opacity: "1" });
    $("cam").style.transform = "none"; Object.assign($("persoW").style, { transform: "none", filter: "none" });
    ["whip", "persoFlip", "persoPop"].forEach((id) => $(id) && ($(id).style.transform = "none"));
    const p = $("perso"); if (tt !== 0.5) { expr = p.getAttribute("data-expr"); pose = p.getAttribute("data-pose"); } p.setAttribute("data-expr", expr); p.setAttribute("data-pose", pose); p.setAttribute("data-talk", "0"); p.setAttribute("data-parle", "oui"); p.setAttribute("data-trame", "non"); // fond noir : sans l'ombre à points, qui salit le contour blanc
    // le jeu d'acteur a posé ses réglages sur chaque pièce : on les enlève, sinon les yeux gardent l'expression de la vidéo
    p.querySelectorAll(".tete, .vz, .nez, .coiffe, .or-g, .or-d, .barbe-g, .barbe-fonce, .oeil, .pup, .ph, .pb, .sc, .bouche").forEach((e) => ["transform", "translate", "rotate", "scale"].forEach((k) => (e.style[k] = "")));
    p.querySelectorAll(".extra").forEach((e) => (e.style.opacity = "1"));
  }, EXPR, POSE, TT);
  await page.screenshot({ path: path.join(ROOT, "assets/thumb-perso.png"), omitBackground: true, clip: { x: 0, y: 700, width: 1080, height: 1220 } });
  for (const [file, w, h, out] of [[`thumb${V}-tiktok.html`, 1080, 1920, `miniature${V}-tiktok.png`]]) {
    await page.setViewport({ width: w, height: h });
    await page.goto(url(file), { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready.then(() => true));
    await page.screenshot({ path: (fs.mkdirSync(SORTIE_DU_JOUR, { recursive: true }), path.join(SORTIE_DU_JOUR, out)) });
  }
  await browser.close();
  console.log("miniatures OK");
})();
