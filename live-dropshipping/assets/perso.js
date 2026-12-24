// Personnage officiel (scripts/personnage.svg) : moteur repris de projets/2026-12-24_page-de-paiement/index.html
(() => {
  const $ = (i) => document.getElementById(i), DURATION = 80, WORDS = window.WORDS, INIT_EXPR = "parle", INIT_POSE = "pointe"; window.ENV_FPS = 30;
  const tl = gsap.timeline({ paused: true });
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), smooth = (a, b, x) => { const u = clamp((x - a) / (b - a)); return u * u * (3 - 2 * u); };
  const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");
  let sd = 11; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const P_ = $("perso"), Q = (s) => [...P_.querySelectorAll(s)], Q1 = (s) => P_.querySelector(s);
  const TETE = Q1(".tete"), VZ = Q(".vz"), NEZ = Q1(".nez"), COIFFE = Q1(".coiffe"), ORG = Q1(".or-g"), ORD = Q1(".or-d"), BARBE = Q1(".barbe-g"), MENTON = Q1(".barbe-fonce");
  const EYG = Q1(".oeil-g"), EYD = Q1(".oeil-d"), PUPS = Q(".pup"), PHG = Q1(".ph-g"), PHD = Q1(".ph-d"), PHS = Q(".ph"), PBS = Q(".pb"), SCG = Q1(".sc-g"), SCD = Q1(".sc-d");
  const MP = Q1(".main-pointe"), MO = Q1(".main-ouverte"), MOUTHS = Q(".b-parle, .b-grande"), RIRE = Q1(".b-rire"), FRN = Q1(".b-froncee");
  const PER = (p) => DURATION / Math.round(DURATION / p);
  const lerpA = (a, b, u) => a.map((x, i) => x + (b[i] - x) * u);
  const eIO = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
  const eOut = (u) => 1 - Math.pow(1 - u, 3);
  // piste lissée : chaque clé part de la valeur réellement atteinte (pas de saut si deux clés se suivent de près)
  const track = (keys, d, ease = eIO, delay = 0) => { let st = null;
    const at = (t, i) => (i === 0 ? keys[0][1] : lerpA(st[i], keys[i][1], ease(clamp((t - keys[i][0] - delay) / d))));
    return (t) => { if (!st) { keys.sort((a, b) => a[0] - b[0]); st = [keys[0][1]]; for (let i = 1; i < keys.length; i++) st[i] = at(keys[i][0], i - 1); }
      let i = 0; while (i + 1 < keys.length && keys[i + 1][0] <= t) i++; return at(t, i); }; };

  // expressions : [pupille x, y, échelle, paupière G y, rot, paupière D y, rot, paupière basse y, sourcil G y, rot, sourcil D y, rot]
  const EX = {
    neutre:    [0, 0, 1,    8, 0,   8, 0,    0,    0, 0,    0, 0],
    parle:     [0, 2, 1,    10, 0,  10, 0,   0,   -4, 0,   -4, 0],
    insiste:   [2, 2, 1,    24, 8,  20, -6,  0,    4, 10,   2, -14],
    sceptique: [5, 3, 1,    30, -4, 27, 5,   0,  -10, -4,   7, -12],
    surpris:   [0, 0, 0.72, 0, 0,   0, 0,    0,  -17, 0,  -17, 0],
    content:   [0, 4, 1,    20, 0,  20, 0,  -16,  -6, 0,   -6, 0],
    inquiet:   [0, 5, 1.1,  14, -12, 14, 12, 0,   -6, -16, -6, 16],
    malin:     [2, 6, 1,    32, 0,  32, 0,  -8,    4, 0,    4, 0],
    question:  [-2, 0, 1,   16, 0,  16, 0,   0,  -13, 0,    0, -6],
    determine: [2, 2, 1,    22, 8,  20, -6,  0,    6, 12,   4, -14],
    refus:     [0, 4, 1,    24, 10, 22, -8, -4,    9, 16,   7, -18],
    wow:       [0, -1, 0.82, -6, 0,  -6, 0,   6,  -20, -4, -20, 4],
  };
  const cubicBezier = (x1, y1, x2, y2) => {
    const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
    const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    const sampleX = (t) => ((ax * t + bx) * t + cx) * t;
    const sampleY = (t) => ((ay * t + by) * t + cy) * t;
    const sampleDX = (t) => (3 * ax * t + 2 * bx) * t + cx;
    return (x) => {
      if (x <= 0) return 0; if (x >= 1) return 1;
      let t = x;
      for (let i = 0; i < 6; i++) { const dx = sampleX(t) - x; if (Math.abs(dx) < 1e-5) break; const d = sampleDX(t); if (Math.abs(d) < 1e-5) break; t -= dx / d; }
      return sampleY(clamp(t, 0, 1));
    };
  };
  const SPRING = cubicBezier(0.34, 1.56, 0.64, 1);

  const EK = [[0, EX[INIT_EXPR]]], GK = [], POSES = [];
  // bras : rotation depuis l'épaule (210,610) et repli des bras croisés (330,740), en CSS rotate/translate/scale
  const ARM = { r: 0, y: 0 }, CRS = { y: 0, s: 1 }, BL = Q1(".bras-leve"), BC = Q1(".bras-croise");
  const armApply = () => { BL.style.rotate = `${ARM.r.toFixed(2)}deg`; BL.style.translate = `0 ${ARM.y.toFixed(2)}px`;
    BC.style.translate = `0 ${CRS.y.toFixed(2)}px`; BC.style.scale = `1 ${CRS.s.toFixed(4)}`; };
  const EXTRAS = { surpris: ".x-rayons", content: ".x-etincelle", question: ".x-question" };
  let lastPose = INIT_POSE;
  const ACT = (t, expr, pose) => { t = Math.max(0.02, t); EK.push([t, EX[expr] || EX.insiste]);
    tl.set(P_, { attr: { "data-expr": expr } }, t);
    if (EXTRAS[expr]) tl.fromTo(P_.querySelectorAll(EXTRAS[expr]), { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, t);
    if (pose && pose !== lastPose) { tl.set(P_, { attr: { "data-pose": pose } }, t); POSES.push(t);
      if (pose === "croise") tl.fromTo(CRS, { y: 60, s: 0.86 }, { y: 0, s: 1, duration: 0.42, ease: SPRING, immediateRender: false, onUpdate: armApply }, t);
      else tl.fromTo(ARM, { r: -58, y: 24 }, { r: 0, y: 0, duration: 0.46, ease: SPRING, immediateRender: false, onUpdate: armApply }, t);
      tl.fromTo("#persoPop", { scale: 1 }, { keyframes: [{ scale: 1.03, duration: 0.06, ease: "power2.out" }, { scale: 1, duration: 0.06, ease: "power2.in" }], immediateRender: false }, t);
      lastPose = pose; } };
  // regard : [moment, x, y] en pixels de pupille (x > 0 = vers la droite de l'image)
  const LOOK = (t, x, y) => GK.push([t, [x, y]]);
  // état de la première image (= dernière image) posé à 0 : le retour en arrière dans la timeline ne le casse pas
  tl.set(P_, { attr: { "data-expr": INIT_EXPR, "data-pose": INIT_POSE } }, 0);
  tl.set(ARM, { r: 0, y: 0, onComplete: armApply }, 0);
  tl.set(CRS, { y: 0, s: 1, onComplete: armApply }, 0);
  tl.set("#persoPop", { scaleX: 1, scaleY: 1 }, 0);
  if (EXTRAS[INIT_EXPR]) tl.set(P_.querySelectorAll(EXTRAS[INIT_EXPR]), { opacity: 1 }, 0);

  // syllabes accentuées : fin de groupe (ponctuation) ou mot long
  const ACC = []; WORDS.forEach((w) => { const n = norm(w.text).length, fin = /[.,!?…:]$/.test(w.text); if (!fin && n < 8) return;
    const t = w.start + 0.55 * (w.end - w.start); if (ACC.length && t - ACC[ACC.length - 1].t < 0.42) return;
    ACC.push({ t, a: fin ? 1 : 0.6, s: ACC.length % 2 ? 1 : -1, br: ACC.length % 3 === 0 }); });
  const pulse = (x) => (x < 0 ? 0 : x < 0.1 ? Math.sin(((x / 0.1) * Math.PI) / 2) : x < 0.55 ? 0.5 + 0.5 * Math.cos(((x - 0.1) / 0.45) * Math.PI) : 0);
  const QW = []; // questions : la tête penche et reste penchée
  const qTilt = (t) => QW.reduce((s, [a, b, g]) => s + g * smooth(a - 0.15, a + 0.25, t) * (1 - smooth(b - 0.1, b + 0.3, t)), 0);
  // bouche : volume réel de la voix, seulement pendant les mots
  const ENV = window.ENV || [], EF = window.ENV_FPS || 60;
  const envAt = (t) => { const x = t * EF, i = Math.floor(x); return i < 0 || i + 1 >= ENV.length ? 0 : ENV[i] + (ENV[i + 1] - ENV[i]) * (x - i); };
  const SEGS = []; WORDS.forEach((w) => { const s = SEGS[SEGS.length - 1]; if (s && w.start - s[1] < 0.3) s[1] = w.end; else SEGS.push([Math.max(0.06, w.start), w.end]); });
  const talking = (t) => SEGS.some(([a, b]) => t >= a - 0.03 && t <= b + 0.05);
  // clignements : réguliers mais irréguliers, plus un à chaque grand changement de regard (comme un vrai regard)
  const BLINK = []; for (let t = 1.7; t < DURATION - 1.2; t += 2.6 + rnd() * 1.8) BLINK.push(t);
  const blinkAt = (t) => { for (const b of BLINK) { const x = t - b; if (x >= 0 && x < 0.18) return x < 0.06 ? Math.sin((x / 0.06) * Math.PI / 2) : Math.cos(((x - 0.06) / 0.12) * Math.PI / 2); } return 0; };
  const MSK = [[0, [0, 0]]]; { let t = 1.0; while (t < DURATION - 1.4) { MSK.push([t, [(rnd() - 0.5) * 3.4, (rnd() - 0.5) * 2.4]]); t += 0.55 + rnd() * 0.9; } MSK.push([DURATION - 1.2, [0, 0]]); }
  let eyeT, headT, exprT, msT;
  // v3 · reactions de tete : non (secoue) et oui (hoche), amorties
  const SHK = [], NODS = [];
  const wobble = (list, t, f, k) => list.reduce((s, a) => { const x = t - a; return x > 0 && x < 1 ? s + Math.sin(x * 2 * Math.PI * f) * Math.exp(-x * k) : s; }, 0);

  const life = (t) => {
    if (!eyeT) { eyeT = track(GK, 0.13, eOut); headT = track(GK.map(([a, v]) => [a, v]), 0.5, eIO, 0.06); exprT = track(EK, 0.26, eIO); msT = track(MSK, 0.05, eOut); }
    const br = 0.5 + 0.5 * Math.sin((2 * Math.PI * t) / PER(3.4)), sway = Math.sin((2 * Math.PI * t) / PER(7.4));
    let nod = 0, roll = 0, lift = 0, beat = 0;
    for (const a of ACC) { const p = pulse(t - a.t); if (!p) continue; nod += p * a.a; roll += p * a.s * a.a; if (a.br) lift += p * a.a; beat += p * a.a; }
    armApply();
    const o = talking(t) ? clamp(envAt(t) * 1.1) : 0;
    const [gx, gy] = eyeT(t), [hx, hy] = headT(t), [mx, my] = msT(t), e = exprT(t);
    const shk = wobble(SHK, t, 3.2, 4), ndy = wobble(NODS, t, 2.6, 4.5);
    const yaw = hx * 0.95 + 9 * shk, pitch = hy * 0.5 + 8 * nod + 7 * ndy;
    // corps dynamique v3 : respiration, balancement, elan
    P_.style.translate = `${(6 * sway + 3 * roll).toFixed(2)}px ${(-9 * br - 4 * beat).toFixed(2)}px`;
    P_.style.rotate = `${(1.4 * sway + 0.8 * roll).toFixed(3)}deg`;
    // tete : roulis, suivi du regard, hochements
    TETE.style.rotate = `${(-0.8 * sway + 2.6 * roll + 2.5 * shk + qTilt(t) + 0.8 * Math.sin((2 * Math.PI * t) / PER(4.7))).toFixed(3)}deg`;
    TETE.style.translate = `${(hx * 0.35).toFixed(2)}px ${(2 * br + 2.4 * nod + 1.3 * o + hy * 0.18).toFixed(2)}px`;
    // tete en 3/4
    VZ.forEach((g) => (g.style.translate = `${yaw.toFixed(2)}px ${pitch.toFixed(2)}px`));
    NEZ.style.translate = `${(yaw * 0.35).toFixed(2)}px ${(pitch * 0.25).toFixed(2)}px`;
    BARBE.style.translate = `${(yaw * 0.45).toFixed(2)}px ${(pitch * 0.5).toFixed(2)}px`;
    COIFFE.style.translate = `${(yaw * 0.3).toFixed(2)}px ${(-pitch * 0.35).toFixed(2)}px`;
    ORG.style.translate = `${(-0.6 * Math.min(yaw, 0)).toFixed(2)}px ${(-pitch * 0.5).toFixed(2)}px`;
    ORD.style.translate = `${(-0.6 * Math.max(yaw, 0)).toFixed(2)}px ${(-pitch * 0.5).toFixed(2)}px`;
    EYG.style.scale = `${(1 - 0.006 * Math.max(0, -yaw)).toFixed(4)} 1`;
    EYD.style.scale = `${(1 - 0.006 * Math.max(0, yaw)).toFixed(4)} 1`;
    // yeux
    PUPS.forEach((p) => { p.style.transform = `translate(${e[0].toFixed(2)}px, ${e[1].toFixed(2)}px) scale(${e[2].toFixed(3)})`; p.style.translate = `${(gx + mx).toFixed(2)}px ${(gy * 0.8 + my).toFixed(2)}px`; });
    PHG.style.transform = `translateY(${e[3].toFixed(2)}px) rotate(${e[4].toFixed(2)}deg)`;
    PHD.style.transform = `translateY(${e[5].toFixed(2)}px) rotate(${e[6].toFixed(2)}deg)`;
    const bl = blinkAt(t); PHS.forEach((p) => (p.style.translate = `0 ${(72 * bl).toFixed(1)}px`));
    PBS.forEach((p) => { p.style.transform = `translateY(${e[7].toFixed(2)}px)`; p.style.translate = `0 ${(-6 * bl).toFixed(1)}px`; });
    SCG.style.transform = `translateY(${(e[8] - 7 * lift - 2 * bl).toFixed(2)}px) rotate(${e[9].toFixed(2)}deg)`;
    SCD.style.transform = `translateY(${(e[10] - 7 * lift - 2 * bl).toFixed(2)}px) rotate(${e[11].toFixed(2)}deg)`;
    // bouche
    P_.setAttribute('data-talk', o > 0 || talking(t) ? '1' : '0');
    MOUTHS.forEach((m) => (m.style.scale = `${(1 - 0.08 * o).toFixed(3)} ${(0.25 + 0.75 * o).toFixed(3)}`));
    MENTON.style.translate = `0 ${(5 * o).toFixed(2)}px`;
    RIRE.style.scale = `${(1 + 0.04 * o).toFixed(3)} ${(0.55 + 0.45 * o).toFixed(3)}`;
    FRN.style.scale = `1 ${(1 + 0.8 * o).toFixed(3)}`;
    // mains
    let tp = -9; for (const p of POSES) if (p <= t) tp = p; const dt = t - tp, settle = dt < 1 ? 11 * Math.exp(-dt * 6) * Math.cos(dt * 15) : 0;
    MP.style.translate = `0 ${(8 * beat + 3 * (1 - Math.sin((2 * Math.PI * t) / PER(2.3)))).toFixed(2)}px`;
    MP.style.rotate = `${(-8 * beat + settle).toFixed(2)}deg`;
    MO.style.rotate = `${(6 * Math.sin((2 * Math.PI * t) / PER(2.4)) - 6 * beat + settle).toFixed(2)}deg`;
    if (window.__upd) window.__upd(t);
  };
  

  [[2.5, "insiste", "pointe"], [3.7, "content", "repos"], [7.6, "parle", "pointe"], [11.2, "malin", "repos"], [12.4, "content", "salue"], [15.9, "determine", "repos"], [18.8, "parle", "pointe"],
   [23.8, "parle", "pointe"], [27.7, "malin", "croise"], [31.9, "malin", "repos"], [32.9, "parle", "pointe"], [36.55, "content", "salue"], [39.9, "inquiet", "repos"], [41.8, "refus", "pointe"], [43.4, "sceptique", "croise"],
   [47.9, "determine", "pointe"], [51.2, "malin", "repos"], [52.5, "determine", "pointe"], [55.9, "question", "salue"], [57.7, "content", "pointe"], [59.8, "content", "salue"], [63.9, "malin", "repos"], [65.3, "insiste", "pointe"], [67.5, "wow", "salue"], [69.4, "content", "salue"], [71.6, "question", "pointe"], [74.2, "parle", "pointe"], [76.1, "content", "salue"], [78.9, INIT_EXPR, INIT_POSE]].forEach((a) => ACT(...a));
  [[0, 0, -7], [2.5, -4, -9], [4.6, 0, -3], [7.4, 0, -9], [9.6, 0, -3], [12.4, 5, -9], [13.6, 0, -4], [15.6, 0, -9], [19.3, 5, -8], [21, 0, -4], [25, -6, -8], [26.8, 2, -9], [28.4, 6, -7], [30, 0, -4], [32.3, 0, -2], [34.3, 3, -9], [35.5, -3, -8], [36.6, 5, -8], [38.3, 0, -3],
   [40.5, -3, -9], [41.8, 0, -2], [43.3, 3, -8], [45, 0, -4], [49.6, -4, -9], [53.5, 0, -3], [56.8, 0, -9], [58.6, 0, -9], [59.8, 0, -2], [60.8, -7, -7], [62.9, 0, -4], [65.3, -5, -9], [66.3, 5, -9], [67.8, 0, -9], [69.4, 0, -3], [71.6, 0, -4], [73.4, 4, -9], [75, 0, -3], [76.6, 3, -9], [78.9, 0, -7]].forEach((a) => LOOK(...a));
  for (let i = BLINK.length; i--;) if (BLINK[i] > 71.5 && BLINK[i] < 72.8) BLINK.splice(i, 1); // yeux ouverts sur la 1re image
  BLINK.sort((a, b) => a - b); tl.set({}, {}, DURATION);
  window.__perso = (t) => { t = Math.max(t, 0.001); tl.seek(t, false); life(t); };
})();
