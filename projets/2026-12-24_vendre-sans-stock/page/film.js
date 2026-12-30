  // =====================================================================
  // LE FILM : style rouge, noir et blanc cassé
  //  chaque scène a un fond (sous les objets 3D) et un texte (au-dessus) qui bougent ensemble
  // =====================================================================
  const M = window.S3D.creer($("gl")), G = M.G; G.bocal.u.pieces.forEach((o) => (o.userData.s0 = o.scale.x)); const DEV = $("devant"), PI = Math.PI;
  const lin = (a, b, t) => clamp((t - a) / (b - a)), expo = (u) => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * u)), inC = (u) => u * u * u, io = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
  const ressort = (u, k = 1.5) => (u <= 0 ? 0 : u >= 1 ? 1 : 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2)), mix = (a, b, u) => a + (b - a) * u, X = (px) => (px - 540) / 100, Y = (py) => (960 - py) / 100;
  const amorti = (t, a, k = 7, f = 20) => (t > a ? Math.exp(-(t - a) * k) * Math.cos((t - a) * f) : 0);
  let g0 = 5; const gr = () => ((g0 = (g0 * 48271) % 2147483647) / 2147483647);

  // texte : une ligne trop large rétrécit ; chaque mot arrive flou puis devient net, au moment où la voix le dit
  document.querySelectorAll("#textes .t").forEach((e) => { const l = e.querySelector(".l"), dispo = Math.min(940, e.clientWidth), w = l.offsetWidth; if (w > dispo) (e.classList.contains("bulle") ? l : e).style.fontSize = `${(parseFloat(getComputedStyle(l).fontSize) * dispo / w).toFixed(1)}px`; });
  document.querySelectorAll("#textes [data-m]").forEach((e) => { const t = Math.max(0.02, +e.dataset.m - 0.05); tl.set(e, { autoAlpha: 0 }, 0);
    tl.fromTo(e, { autoAlpha: 0, y: 46, scale: 1.16, filter: B(24) }, { autoAlpha: 1, y: 0, scale: 1, filter: B(0), duration: 0.36, ease: "power3.out", immediateRender: false }, t); });
  document.querySelectorAll("#textes [data-fin]").forEach((e) => { const t = +e.dataset.fin; tl.set(e, { autoAlpha: 1 }, 0); tl.fromTo(e, { autoAlpha: 1, y: 0, filter: B(0) }, { autoAlpha: 0, y: -40, filter: B(18), duration: 0.18, ease: "power2.in", immediateRender: false }, t - 0.18); });
  // la bulle de l'ami arrive d'un bloc
  tl.fromTo(".bulle .l", { scale: 0.6, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, duration: 0.4, ease: SPRING, immediateRender: false }, 64.2); tl.set(".bulle .l", { autoAlpha: 0 }, 0);

  // ---------- passages entre les scènes
  const PASS = window.PASSAGES, SC_ = [...document.querySelectorAll("#cam > .sc[data-s]")].map((e) => e.dataset.s), ELS = [...document.querySelectorAll("#cam [data-s]")], DEC = {}, FE = document.querySelector("#mb feGaussianBlur");
  const HOTE = { A: [0, 0, 1], E: [0, 0, 0.74], I1: [0, 0, 1], J: [0, 0, 0.8], L1: [0, 0, 0.78], Z: [0, 0, 1] }; // scènes avec le personnage : x, y, taille
  const passages = (t) => { let sx = 0, sy = 0; SC_.forEach((s) => (DEC[s] = { on: false, x: 0, y: 0, z: 1, clip: "", asp: 1 })); let cur = SC_[0];
    for (const [a, d, , , e] of PASS) if (t >= a + d) cur = e; DEC[cur].on = true;
    // avant le rond, le texte de la scène est aspiré par le point de départ du rond
    for (const [a, d, k, s, , ...o] of PASS) if (k === "rond" && t >= a - 0.17 && t < a + d) { DEC[s].asp = Math.max(0.001, 1 - inC(lin(a - 0.17, a + 0.01, t))); DEC[s].pt = o; }
    for (const [a, d, k, s, e, ...o] of PASS) if (t >= a && t < a + d) { const u = (t - a) / d, v = io(u), f = Math.pow(Math.sin(PI * u), 2); DEC[s].on = DEC[e].on = true;
      if (k === "glisse") { DEC[s].x = -1080 * v; DEC[e].x = 1080 * (1 - v); sx = 62 * f; }
      if (k === "monte") { DEC[s].y = -1920 * v; DEC[e].y = 1920 * (1 - v); sy = 80 * f; }
      if (k === "zoom") { if (u < 0.5) { DEC[e].on = false; DEC[s].z = 1 + 1.5 * inC(u * 2); } else { DEC[s].on = false; DEC[e].z = mix(1.5, 1, expo((u - 0.5) * 2)); } sx = sy = 26 * f; }
      if (k === "rond") DEC[e].clip = `circle(${(1500 * inC(u) + 40).toFixed(1)}px at ${o[0]}px ${o[1]}px)`; }
    const met = (el, q, texte) => { el.style.visibility = q.on ? "visible" : "hidden"; el.style.transformOrigin = "540px 960px"; el.style.transform = `translate(${q.x.toFixed(1)}px, ${q.y.toFixed(1)}px) scale(${q.z.toFixed(4)})`; el.style.clipPath = q.clip || "none";
      if (texte && q.asp < 1) { el.style.transformOrigin = `${q.pt[0]}px ${q.pt[1]}px`; el.style.transform = `scale(${q.asp.toFixed(4)})`; if (q.asp < 0.01) el.style.visibility = "hidden"; } };
    ELS.forEach((el) => met(el, DEC[el.dataset.s], el.parentNode.id === "textes"));
    const h = Object.keys(HOTE).find((s) => DEC[s].on); met($("persoS"), h ? DEC[h] : { on: false, x: 0, y: 0, z: 1 }); if (h) { const [x, y, e] = HOTE[h], k = h === "A" ? 1 + 0.035 * lin(0, 1.2, t) : 1; $("persoW").style.transform = `translate(${x}px, ${y}px) scale(${(e * k).toFixed(4)})`; }
    if (sx > 0.5 || sy > 0.5) { FE.setAttribute("stdDeviation", `${sx.toFixed(1)} ${sy.toFixed(1)}`); $("cam").style.filter = "url(#mb)"; } else $("cam").style.filter = "none"; };
  const st = (id, o) => { const e = $(id); if (!e) throw new Error("absent : " + id); Object.assign(e.style, o); };
  const glisseGh = (id, t, a) => st(id, { transform: `translateX(${(60 - 45 * (t - a)).toFixed(1)}px)` });
  const cadre = (id, t, a) => { const d = ressort(lin(a, a + 0.42, t)); st(id + "-dec", { transform: `translate(${(52 * d).toFixed(1)}px, ${(52 * d).toFixed(1)}px)` }); st(id + "-cadre", { transform: `scale(${(1 + 0.03 * lin(a, a + 2, t)).toFixed(4)})` }); };
  const OMB2 = [...document.querySelectorAll('#cam > .sc[data-s="H2"] .om')], rayons = [...document.querySelectorAll(".rs")];
  // place un objet 3D : scène, centre en points de l'image, taille, rotations, profondeur
  const pose = (n, s, x, y, e, rx, ry, rz = 0, z = 0) => { const p = G[n].pose, q = DEC[s]; if (!q.on || e <= 0.001) return false; p.visible = true; const w = (36 - z) / 36; p.position.set(X(540 + (x + q.x - 540) * q.z) * w, Y(960 + (y + q.y - 960) * q.z) * w, z); p.scale.setScalar(e * q.z); p.rotation.set(rx, ry, rz); return true; };
  const vis = (s) => DEC[s].on;

  // ---------- écrans
  const bouton = (x, cx, cy, w, h, txt, fond, taille, coche) => { x.fillStyle = fond; x.beginPath(); x.roundRect(cx - w / 2, cy - h / 2, w, h, h * 0.3); x.fill(); x.fillStyle = "#fff"; x.font = `800 ${taille}px Inter`; x.textAlign = "center"; x.textBaseline = "middle"; if (!coche) return x.fillText(txt, cx, cy + 6); x.fillText(txt, cx + 62, cy + 6); x.strokeStyle = "#fff"; x.lineWidth = 22; x.lineCap = x.lineJoin = "round"; x.beginPath(); x.moveTo(cx - 190, cy + 4); x.lineTo(cx - 158, cy + 38); x.lineTo(cx - 100, cy - 34); x.stroke(); };
  const boutique = (E, paye, appui, prix) => E.dessine(`b${paye}|${appui.toFixed(3)}|${prix}`, (x, vue) => { x.fillStyle = "#F4F0E8"; x.fillRect(0, 0, 840, 1740); x.textAlign = "center"; x.textBaseline = "middle"; x.fillStyle = "#141414"; x.font = "800 70px Inter"; x.fillText("Ta boutique", 420, 200); x.fillStyle = "#E4DED2"; x.beginPath(); x.roundRect(60, 290, 720, 780, 56); x.fill(); x.drawImage(vue, 150, 300, 540, 760);
    x.fillStyle = "#141414"; x.font = "800 74px Inter"; x.fillText("Corde à sauter", 420, 1160); if (prix) { x.fillStyle = "#D81712"; x.font = "800 130px Inter"; x.fillText("25 €", 420, 1288); } else { x.fillStyle = "#CFC8BA"; [[180, 480], [250, 340]].forEach(([a, l], i) => { x.beginPath(); x.roundRect(a, 1236 + i * 52, l, 26, 13); x.fill(); }); }
    const e = 1 - 0.07 * appui; x.save(); x.translate(420, 1490); x.scale(e, e); bouton(x, 0, 0, 680, 210, paye ? "Payé" : "Acheter", paye ? "#D81712" : "#141414", 96, paye); x.restore(); if (appui > 0) { x.strokeStyle = `rgba(216,23,18,${0.9 * (1 - paye)})`; x.lineWidth = 16; x.beginPath(); x.arc(420, 1490, 60 + 170 * appui, 0, 7); x.stroke(); } });
  // vidéo dans un téléphone : la corde bouge ; rec = appareil photo en train de filmer
  const video = (E, t, p, rec) => E.dessine(`v${rec}|${t.toFixed(3)}`, (x, vue) => { const g = x.createRadialGradient(420, 780, 60, 420, 780, 1100); g.addColorStop(0, rec ? "#e9e5dc" : "#6a645c"); g.addColorStop(1, rec ? "#a7a196" : "#191614"); x.fillStyle = g; x.fillRect(0, 0, 840, 1740); x.save(); x.translate(420, 800); x.rotate(0.1 * Math.sin(t * 5)); const k = 1.28 + 0.07 * Math.sin(t * 3.1); x.scale(k, k); if (!rec) { x.fillStyle = "#D81712"; x.beginPath(); x.arc(0, 0, 270, 0, 7); x.fill(); x.filter = "brightness(0) invert(1)"; } x.drawImage(vue, -270, -380, 540, 760); x.restore(); x.textBaseline = "middle";
    if (rec) { x.strokeStyle = "#141414"; x.lineWidth = 14; [[90, 300, 1, 1], [750, 300, -1, 1], [90, 1330, 1, -1], [750, 1330, -1, -1]].forEach(([a, b, i, j]) => { x.beginPath(); x.moveTo(a, b + 110 * j); x.lineTo(a, b); x.lineTo(a + 110 * i, b); x.stroke(); }); if (t % 0.7 < 0.45) { x.fillStyle = "#D81712"; x.beginPath(); x.arc(300, 200, 28, 0, 7); x.fill(); } x.fillStyle = "#141414"; x.font = "800 74px Inter"; x.textAlign = "left"; x.fillText("REC", 350, 204); x.lineWidth = 16; x.beginPath(); x.arc(420, 1520, 110, 0, 7); x.stroke(); x.fillStyle = "#D81712"; x.beginPath(); x.arc(420, 1520, 82, 0, 7); x.fill(); }
    else { x.fillStyle = "rgba(255,255,255,.35)"; x.beginPath(); x.roundRect(80, 1590, 680, 18, 9); x.fill(); x.fillStyle = "#fff"; x.beginPath(); x.roundRect(80, 1590, 680 * p, 18, 9); x.fill(); x.beginPath(); x.arc(80 + 680 * p, 1599, 24, 0, 7); x.fill(); x.font = "800 82px Inter"; x.textAlign = "left"; x.fillText("Corde à sauter", 80, 1440); x.beginPath(); x.moveTo(80, 1510); x.lineTo(80, 1564); x.lineTo(128, 1537); x.fill(); } });
  const page = (E, t) => { const p = [16.55, 16.8, 17.1, 17.95, 18.25].map((a) => expo(lin(a, a + 0.4, t))); E.dessine(p.map((v) => v.toFixed(3)).join(), (x, vue) => { x.fillStyle = "#F4F0E8"; x.fillRect(0, 0, 1440, 900); x.textBaseline = "middle"; const A = (v, dy, f) => { if (v <= 0) return; x.save(); x.globalAlpha = v; x.translate(0, dy * (1 - v)); f(); x.restore(); };
    A(p[0], -80, () => { x.fillStyle = "#141414"; x.fillRect(0, 0, 1440, 120); x.fillStyle = "#fff"; x.font = "800 58px Inter"; x.textAlign = "left"; x.fillText("Ta boutique", 60, 64); x.fillStyle = "#D81712"; x.beginPath(); x.arc(1360, 60, 30, 0, 7); x.fill(); });
    A(p[1], 120, () => { x.fillStyle = "#E4DED2"; x.beginPath(); x.roundRect(60, 170, 600, 670, 44); x.fill(); x.drawImage(vue, 125, 185, 460, 647); }); A(p[2], 90, () => { x.fillStyle = "#141414"; x.textAlign = "left"; x.font = "800 84px Inter"; x.fillText("Corde à sauter", 740, 250); x.fillStyle = "#CFC8BA"; [[560], [470]].forEach(([l], i) => { x.beginPath(); x.roundRect(740, 330 + i * 46, l, 22, 11); x.fill(); }); });
    A(p[3], 60, () => { x.fillStyle = "#D81712"; x.textAlign = "left"; x.font = "800 210px Inter"; x.fillText("25 €", 730, 545); }); A(p[4], 60, () => bouton(x, 1030, 745, 580, 150, "Acheter", "#141414", 78)); }); };
  const mois = (E, t) => { const n = Math.floor(lin(25.75, 27.0, t) * 14); E.dessine("m" + n, (x) => { x.fillStyle = "#fbf9f4"; x.fillRect(0, 0, 920, 1040); x.fillStyle = "#D81712"; x.fillRect(0, 0, 920, 250); x.fillStyle = "#fff"; x.font = "800 130px Inter"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("Janvier", 460, 145); for (let i = 0; i < 31; i++) { const a = 100 + (i % 7) * 120, b = 345 + Math.floor(i / 7) * 145, f = i < n; if (f) { x.fillStyle = "#141414"; x.beginPath(); x.arc(a, b, 52, 0, 7); x.fill(); } x.fillStyle = f ? "#fff" : "#77726a"; x.font = "800 50px Inter"; x.fillText(String(i + 1), a, b + 4); } }); };

  // ---------- pièces du passage C : jaillissent du téléphone au moment où le client paie
  const PI_ = G.pieces.objet.children.map((o, i) => ({ o, t: 3.67 + (i % 5) * 0.012, an: (i / 30) * 2 * PI + gr() * 0.25, R: (i % 4 ? 3.4 : 5.6) + ((i * 7) % 10) * (i % 4 ? 0.42 : 0.2), z: i % 4 ? -2.4 + gr() : 1.6 + gr(), r: 0.5 + gr() * 0.36, wx: (gr() - 0.5) * 1.2, wy: (gr() < 0.5 ? -1 : 1) * (3 + gr() * 4), a: (gr() - 0.5) * 1.2 }));
  const DV_ = G.devant.objet.children.map((o, i) => ({ o, t: 3.66 + i * 0.05, x0: [-4.0, 4.2, -4.5, 4.6, 3.9][i], vy: 27 + gr() * 6, r: 1.15 + gr() * 0.5, wx: 3 + gr() * 4, wy: 2 + gr() * 3 }));
  // ---------- les 25 pièces : 8 pour le fournisseur, 17 pour toi, puis 4 + 4 + 4 et il en reste 5
  const LOT = G.lot.objet.children, grille = (i, n, cx, cy, p) => [cx + ((i % n) - (n - 1) / 2) * p, cy + Math.floor(i / n) * p];
  const place25 = (i, t) => { const [a, b] = grille(i, 5, 540, 660, 122), u = expo(lin(32.7 + i * 0.012, 33.5 + i * 0.012, t)), [c, d] = i < 8 ? grille(i, 2, 250, 640, 106) : i === 24 ? [730, 640 + 4 * 106] : grille(i - 8, 4, 730, 640, 106); return [mix(a, c, u), mix(b, d, u), u]; };
  const PILES = [200, 480, 760];
  const place17 = (k, t) => { // k = 0…16
    const [a, b] = k < 12 ? grille(k, 6, 540, 720, 122) : grille(k - 12, 5, 540, 964, 122); const w = k < 12 ? Math.floor(k / 4) : 3; if (w === 3) { const u = expo(lin(43.0, 43.9, t)), [c, d] = [540 + (k - 14) * 122, 700]; return [mix(a, c, u), mix(b, d, u), 0, 0, 0]; }
    const n = k % 4, t0 = [43.5, 44.3, 45.02][w] + n * 0.06, u = lin(t0, t0 + 0.42, t), v = io(u), h = n * 13; return [mix(a, PILES[w], v), mix(b, 1080 - h, v) - 150 * Math.sin(PI * u), v, n, u]; };

  // ---------- parcours de la scène E
  const TR = $("e-tr"), FIL = $("e-fil"), LG = FIL.getTotalLength(), NOEUDS = [[0, "", "#141414", 7.0], [0.27, "1", "#E0201C", 7.55], [0.53, "2", "#E0201C", 7.95], [0.78, "3", "#E0201C", 8.6], [1, "✓", "#141414", 9.25]].map(([u, n, c, a]) => { const p = FIL.getPointAtLength(LG * u), g = document.createElementNS("http://www.w3.org/2000/svg", "g"); g.innerHTML = `<circle r="${n ? 56 : 30}" fill="${c}" stroke="#F1ECE3"/><text y="20">${n}</text>`; $("e-n").appendChild(g); return { g, p, a }; });

  window.__upd = (t) => {
    passages(t); Object.values(G).forEach((g) => (g.pose.visible = false)); rayons.forEach((r, i) => (r.style.transform = `rotate(${((i % 2 ? 1 : -1) * (13 + 3 * Math.sin(t * 0.9))).toFixed(2)}deg)`));
    // A · lui, le rond rouge, le mot géant
    if (vis("A")) { const batt = 0.09 * Math.exp(-Math.max(0, t - 0.45) * 7) * (t > 0.45 ? 1 : 0); st("a-rond", { transform: `scale(${(1 + 0.05 * lin(0, 1.2, t) + batt).toFixed(4)})` }); st("a-gh", { transform: `translateX(${(60 - 120 * t).toFixed(1)}px)` }); }
    // B · le produit dans son cadre
    if (vis("B")) { const u = expo(lin(0.66, 1.7, t)); cadre("b", t, 0.98); pose("corde", "B", 520, 1000, 1.2 + 0.05 * lin(0.7, 2.7, t), 0.06 + 0.1 * (1 - u), mix(-2.6, -0.42, u) + 0.34 * lin(0.9, 2.7, t), 0.05); }
    // C · le client paie : téléphone, puis pièces
    if (vis("C")) { const u = expo(lin(2.42, 3.5, t)), f = inC(lin(4.36, 4.56, t)), app = lin(3.42, 3.58, t) * (1 - lin(3.66, 3.78, t)), choc = 0.07 * amorti(t, 3.68, 8, 22);
      boutique(G.tel.u.ecran, t >= 3.66 ? 1 : 0, app, 0); pose("tel", "C", 540, 1010, (0.97 + 0.05 * lin(2.5, 4.3, t) + choc) * (1 - f), 0.05 - 0.12 * (1 - u), mix(3.9, 0.34, u) - 0.5 * lin(2.9, 4.4, t), -0.05 + 0.05 * lin(2.6, 4.3, t));
      st("c-rond", { transform: `scale(${(ressort(lin(3.66, 3.98, t), 2) * (1 - f)).toFixed(4)})` }); const on = t > 3.68 && f < 1 ? 1 : 0; pose("pieces", "C", 540, 1010, on, 0, 0); pose("devant", "C", 540, 1010, on, 0, 0);
      PI_.forEach((q) => { const s = Math.max(0, t - q.t), k = Math.min(1, s * 12) * (1 - f), D = q.R * (1 - Math.exp(-7 * s)) * (1 - f); q.o.visible = s > 0; q.o.position.set(Math.cos(q.an) * D * 0.92, (Math.sin(q.an) * D * (Math.sin(q.an) > 0 ? 0.52 : 1.15) + 0.9 * s - 2.6 * s * s) * (1 - f), q.z); q.o.scale.setScalar(Math.max(0.001, q.r * k)); q.o.rotation.set(q.a + q.wx * s, 0.8 * q.a + q.wy * s, 0.3 * q.a); });
      DV_.forEach((q) => { const s = Math.max(0, t - q.t); q.o.visible = s > 0; q.o.position.set(q.x0 * (1 + 0.5 * s), -11 + q.vy * s - 8 * s * s, 9); q.o.scale.setScalar(q.r); q.o.rotation.set(q.wx * s, q.wy * s, 0.4); }); }
    // D · l'étagère se vide : vendre sans stock
    const cartons = (vide) => G.etagere.u.cartons.forEach((m, i) => { const q = m.userData, ordre = [8, 6, 7, 5, 3, 4, 2, 0, 1].indexOf(i), d = 5.68 + ordre * 0.036, w = vide ? lin(0, 0.44, Math.max(0, t - d)) : 0, dir = (i % 3) - 1 || (i % 2 ? 0.5 : -0.5); m.visible = w < 1; m.position.set(q.x + dir * 13 * w * w, q.y + 3.2 * w - 1.5 * w * w, q.z + 1.5 * Math.min(1, w * 5) + 11 * w * w); m.rotation.set(-2.2 * w * w, q.ry + dir * 2.4 * w, dir * -1.4 * w); });
    if (vis("D")) { const u = ressort(lin(4.72, 5.2, t), 1.2), v = lin(4.7, 7.4, t); pose("etagere", "D", 540, 1070, t > 4.7 ? mix(0.55, 0.86, u) + 0.03 * v : 0, 0.13, mix(-1.1, -0.5, expo(lin(4.7, 5.7, t))) + 0.3 * v); st("d-gh", { transform: `translateX(${(-60 * v).toFixed(1)}px)` }); cartons(true); }
    // E · une seule vente, du début à la fin : le parcours en trois étapes
    if (vis("E")) { const u = io(lin(6.95, 9.35, t)); TR.style.strokeDasharray = "1"; TR.style.strokeDashoffset = (1 - u).toFixed(4); NOEUDS.forEach((n) => n.g.setAttribute("transform", `translate(${n.p.x.toFixed(1)} ${n.p.y.toFixed(1)}) scale(${ressort(lin(n.a, n.a + 0.35, t), 2.2).toFixed(4)})`)); glisseGh("e-gh", t, 6.6); }
    // 1, 2, 3
    [["N1", "n1", 9.74], ["N2", "n2", 15.2], ["N3", "n3", 22.5]].forEach(([s, n, a]) => { if (vis(s)) { const u = expo(lin(a, a + 0.75, t)); pose(n, s, 530, 960, mix(0.7, 1.12, u), 0.1, mix(-2.4, -0.28, u) + 0.35 * (t - a), 0.04); st(n + "-gh", { transform: `translateX(${(40 - 90 * (t - a)).toFixed(1)}px)` }); } });
    // G1 · le choix du produit chez le fournisseur
    if (vis("G1")) { const an = mix(-4.9, 0, io(lin(10.2, 11.72, t))), ch = ressort(lin(11.55, 11.95, t)); [["haltere", 1, 0.86, 0.35], ["corde2", 0, 0.62, 0], ["gourde", 2, 0.84, 0.1], ["tapis", 3, 0.8, 0.18]].forEach(([n, i, e, rz]) => { const a = an + i * PI / 2, z = Math.cos(a), el = i === 0; pose(n, "G1", 540 + Math.sin(a) * 335, (el ? 1080 : 1130) - 26 * z - (el ? 60 * ch : 0), e * (1 + 0.14 * z) * (el ? 1 + 0.42 * ch : 1 - inC(lin(11.7, 12.0, t))), 0.12, (el ? -0.35 : -0.5) + 0.8 * (t - 11.5) * (el ? 0.25 : 1), rz, 3 * z); });
      cartons(false); const v = expo(lin(11.75, 12.3, t)); if (v > 0) pose("etagere", "G1", 540, mix(1900, 1010, v), 0.98, 0.1, -0.25 + 0.1 * (t - 11.7), 0, -6); st("g1-el", { transform: `scale(${(ch * 0.75).toFixed(3)})`, opacity: "1" }); }
    // G2 · la corde à sauter, 8 €
    if (vis("G2")) { cadre("g2", t, 12.85); glisseGh("g2-gh", t, 12.6); const u = expo(lin(12.5, 13.6, t)); pose("corde", "G2", 400, 1010, 1.12, 0.06, mix(-2.4, -0.4, u) + 0.16 * (t - 13), 0.05); const v = lin(14.42, 14.8, t); pose("prix", "G2", 725, mix(330, 1020, ressort(v, 1.1)), v > 0 ? 1.02 : 0, 0, 0.35 * amorti(t, 14.6, 3.5, 11), 0.3 * amorti(t, 14.55, 3.2, 9), 2); }
    // H1 · la boutique en ligne
    if (vis("H1")) { const u = expo(lin(15.95, 16.9, t)); G.ordi.u.capot.rotation.x = mix(1.5, -0.2, io(lin(15.95, 16.62, t))); page(G.ordi.u.ecran, t); pose("ordi", "H1", 530, 1215, 1.0 + 0.035 * lin(16, 19, t), 0.3, mix(-0.9, -0.3, u) + 0.2 * lin(16.4, 19, t)); glisseGh("h1-gh", t, 15.9); }
    // H2 · belle page, bonne vidéo
    if (vis("H2")) { const a = expo(lin(19.2, 20.1, t)), b = expo(lin(21.3, 22.05, t)); OMB2.forEach((o, i) => (o.style.opacity = i ? b : a)); boutique(G.tel.u.ecran, 0, 0, 1); video(G.tel2.u.ecran, t, lin(21.4, 24, t), 0); pose("tel", "H2", 290, mix(1960, 1010, a), a > 0 ? 0.8 : 0, 0.02, mix(-1.6, 0.3, a) - 0.12 * (t - 20.5), 0.02); pose("tel2", "H2", 750, mix(1960, 1010, b), b > 0 ? 0.8 : 0, 0.02, mix(1.6, -0.3, b) + 0.12 * (t - 22), -0.02); }
    // P1 · Marc, à Paris
    if (vis("P1")) { const u = expo(lin(23.0, 24.2, t)), z = io(lin(23.75, 24.35, t)), f = expo(lin(24.25, 24.85, t)); G.globe.u.epingle.scale.setScalar(Math.max(0.001, 1.15 * ressort(lin(23.86, 24.16, t), 2.4))); pose("globe", "P1", mix(540, 430, z), mix(1010, 1080, z), mix(1.02, 1.42, z), mix(0.3, 0.62, u), -PI / 2 - 0.04 + mix(-3.4, 0, u) + 0.06 * (t - 24)); video(G.tel2.u.ecran, t, lin(24.3, 27, t), 0); pose("tel2", "P1", 745, mix(2050, 1130, f), f > 0 ? 0.66 : 0, 0.02, mix(1.3, -0.32, f), -0.06, 5); }
    // P2 · janvier, il se remet au sport
    if (vis("P2")) { const u = expo(lin(25.3, 26.2, t)); mois(G.calendrier.u.ecran, t); glisseGh("p2-gh", t, 25.4); pose("calendrier", "P2", 540, 920, 1.08, 0.04, mix(-1.4, -0.24, u) + 0.2 * lin(25.6, 27.4, t)); const a = ressort(lin(26.72, 27.05, t), 2), b = ressort(lin(26.86, 27.2, t), 2); pose("haltere2", "P2", 290, 1275, 1.0 * a, 0.2, -0.55, 0.18 + 0.4 * (1 - a), 4); pose("gourde2", "P2", 800, 1190, 0.84 * b, 0.12, -0.3, -0.1 + 0.4 * (1 - b), 4); }
    // P3 · il paie 25 €
    if (vis("P3")) { const u = expo(lin(27.35, 28.2, t)), k = 0.08 * amorti(t, 28.4, 7, 18), n = Math.round(25 * expo(lin(28.68, 29.45, t))), f = inC(lin(29.6, 29.76, t)); st("p3-rond", { transform: `scale(${(ressort(lin(27.45, 27.95, t), 1.8) + 0.05 * amorti(t, 29.38, 8, 20)).toFixed(4)})` }); $("compte").textContent = n + " €"; pose("carte", "P3", mix(-500, 540, u), mix(1700, 1330, u) - 60 * Math.sin(PI * lin(28.25, 28.6, t)), (0.98 + k) * (1 - f), mix(-1.5, 0.1, u), mix(-1.2, -0.3, u) + 0.12 * (t - 28), mix(-0.9, 0.08, u), 2); }
    // I1 · et voilà le secret
    if (vis("I1")) st("i1-rond", { transform: `scale(${(ressort(lin(29.86, 30.3, t), 1.6) + 0.05 * amorti(t, 30.75, 7, 20)).toFixed(4)})` });
    // I2 · 8 € au fournisseur, 17 € pour toi
    if (vis("I2")) { glisseGh("i2-gh", t, 31.3); pose("lot", "I2", 540, 960, 1, 0, 0); LOT.forEach((o, i) => { const [x, y, u] = place25(i, t), a = lin(31.3 + (i % 5) * 0.03 + Math.floor(i / 5) * 0.03, 31.75 + (i % 5) * 0.03 + Math.floor(i / 5) * 0.03, t); o.visible = true; o.position.set(X(x), Y(y), 0); o.scale.setScalar(Math.max(0.001, mix(0.52, 0.47, u) * ressort(a, 1.8))); o.rotation.set(0.1, -0.22 + 2 * PI * u + 0.12 * Math.sin(t * 2 + i), 0); M.rougir(o, i < 8 && u > 0.35); }); }
    // I3 · il prépare le colis
    if (vis("I3")) { const u = expo(lin(34.3, 35.0, t)), c = io(lin(35.42, 35.8, t)), r = lin(35.78, 35.98, t), q = lin(34.86, 35.36, t), k = 0.05 * amorti(t, 35.34, 9, 22); G.boite.u.volets.forEach((v) => { const o = v.userData, a = 2.25 * (1 - (o.a ? io(lin(35.36, 35.62, t)) : c)); if (o.a) v.rotation.z = -o.a * a; else v.rotation.x = o.c * a; }); G.boite.u.ruban.visible = r > 0; G.boite.u.ruban.scale.x = Math.max(0.001, r);
      const ry = mix(-1.5, -0.5, u) + 0.12 * (t - 35); pose("boite", "I3", 540, 1090 + 12 * k, 1.12 + k, 0.42, ry); if (q > 0 && c < 1) pose("corde", "I3", 540, mix(420, 1090, q * q), 0.42, 0.42, ry + 2 * (1 - q), 0.2 * (1 - q)); }
    // I4 · directement chez Marc
    if (vis("I4")) { glisseGh("i4-gh", t, 36.1); const u = expo(lin(36.1, 36.9, t)), v = lin(36.35, 37.4, t), k = amorti(t, 37.4, 9, 20); G.porte.u.battant.rotation.y = -0.95 * io(lin(37.5, 37.9, t)); pose("porte", "I4", 620, 960, 0.98, 0.06, mix(-1.0, -0.36, u) + 0.05 * (t - 37)); pose("colis", "I4", mix(-260, 545, v), mix(980, 1290, v) - 330 * Math.sin(PI * Math.pow(v, 0.8)) + (v >= 1 ? 6 * k : 0), v <= 0 ? 0 : 0.52 * (1 + (v >= 1 ? 0.05 * k : 0)), 0.2 + (1 - v) * 3.6, -0.42 - (1 - v) * 1.4, (1 - v) * -1.2, 4); }
    if (vis("J")) st("j-rond", { transform: `scale(${ressort(lin(38.0, 38.45, t), 1.4).toFixed(4)})` });
    // K1 · les 17 pièces paient la pub, les frais, les taxes
    if (vis("K1")) { glisseGh("k1-gh", t, 41); const f = inC(lin(45.42, 45.62, t)); pose("lot", "K1", 540, 960, 1, 0, 0); LOT.forEach((o, i) => { const k = i - 8; o.visible = k >= 0; if (k < 0) return; const [x, y, v, n] = place17(k, t), a = lin(40.95 + (k % 6) * 0.03, 41.4 + (k % 6) * 0.03, t), rest = k >= 12; o.position.set(X(rest ? mix(x, 540, f) : x), Y(y), v > 0.5 ? n * 0.08 : 0); o.scale.setScalar(Math.max(0.001, mix(0.52, 0.78, v) * ressort(a, 1.8) * (rest ? 1 - f : 1))); o.rotation.set(mix(0.1, -PI / 2 + 0.52, v), (1 - v) * (-0.22 + 0.12 * Math.sin(t * 2 + i)), 0); M.rougir(o, false); }); }
    // K3 · ce qui reste : le bénéfice
    if (vis("K3")) { const u = ressort(lin(45.74, 46.25, t), 1.5); st("k3-rond", { transform: `scale(${(u + 0.05 * amorti(t, 47.42, 7, 20)).toFixed(4)})` }); pose("reste", "K3", 540, 980, t > 45.72 ? 1 : 0, 0, 0); G.reste.objet.children.forEach((o, i) => { const a = i * 2 * PI / 5 + PI / 2 + 0.5 * (t - 46), R = 1.95 * u; o.position.set(Math.cos(a) * R, Math.sin(a) * R, 0.5); o.scale.setScalar(Math.max(0.001, 0.92 * u)); o.rotation.set(0.12, 2.6 * (t - 46) + i, 0); }); }
    // K4 · quelques jours
    if (vis("K4")) { glisseGh("k4-gh", t, 48); const u = expo(lin(48.0, 48.8, t)); G.chrono.u.aiguille.rotation.z = -2 * PI * 3 * io(lin(48.1, 50.2, t)); pose("chrono", "K4", 540, 970, 1.12, 0.05, mix(-1.8, -0.34, u) + 0.22 * (t - 48.6), 0.05); }
    // K5 · la réserve
    if (vis("K5")) { const u = expo(lin(50.15, 50.95, t)); pose("bocal", "K5", 540, 1040, 1.12, 0.16, mix(-1.2, -0.08, u) + 0.05 * (t - 51)); G.bocal.u.pieces.forEach((o, i) => { const q = o.userData, v = lin(50.72 + i * 0.075, 51.1 + i * 0.075, t); o.visible = v > 0; o.position.set(mix(q.x * 0.5, q.x * 0.72, v), mix(4.3, q.y, v * v), mix(q.z * 0.5, q.z * 0.72, v)); o.scale.setScalar(Math.max(0.001, q.s0 * Math.min(1, v * 5))); o.rotation.set(q.a + 5 * (1 - v), q.b, 0); }); }
    // L1 · une pour toi
    if (vis("L1")) { st("l1-rond", { transform: `scale(${ressort(lin(52.95, 53.4, t), 1.4).toFixed(4)})` }); const v = lin(54.05, 54.46, t), k = amorti(t, 54.46, 8, 20); pose("colis2", "L1", mix(-260, 540, v), 865 - 90 * Math.sin(PI * v) + 10 * (v >= 1 ? k : 0), v > 0 ? 0.92 * (1 + (v >= 1 ? 0.06 * k : 0)) : 0, 0.3 + (1 - v) * 1.2, -0.5 + 0.25 * (t - 54) - (1 - v) * 2.4, (1 - v) * 0.8, 3); }
    // L2 · qualité, L3 · délai, L4 · vrai produit
    if (vis("L2")) { cadre("l2", t, 55.3); pose("corde", "L2", 480, 1010, 1.12, 0.05, -0.5 + 0.3 * (t - 55.2), 0.05); const u = expo(lin(55.3, 56.0, t)), a = 1.8 * (t - 55.4); pose("loupe", "L2", mix(1300, 610, u) + 70 * Math.cos(a), 930 + 90 * Math.sin(a), 1.12, 0, -0.25, 0.55, 4); }
    if (vis("L3")) { cadre("l3", t, 56.72); G.chrono.u.aiguille.rotation.z = -2 * PI * 0.72 * io(lin(56.7, 57.6, t)); pose("chrono", "L3", 520, 1035, 1.05, 0.05, -0.75 + 0.6 * expo(lin(56.6, 57.5, t)) + 0.08 * (t - 57), 0.05); }
    if (vis("L4")) { glisseGh("l4-gh", t, 57.8); const u = expo(lin(57.8, 58.6, t)); pose("corde2", "L4", 330, 1010, 0.98, 0.05, -0.3 + 0.35 * (t - 58), 0.05, -1); video(G.tel.u.ecran, t, 0, 1); pose("tel", "L4", mix(1500, 700, u), 1030, 0.84, 0.03, mix(-1.4, -0.36, u) + 0.05 * (t - 59), 0.04, 3); }
    // M · enregistre, envoie
    if (vis("M")) { const u = lin(59.62, 60.1, t), f = inC(lin(60.92, 61.12, t)); pose("signet", "M", 540, mix(300, 970, ressort(u, 1.3)), t > 59.6 ? (1.12 + 0.12 * amorti(t, 60.36, 7, 18)) * (1 - f) : 0, 0.05, mix(-2.6, -0.35, expo(lin(59.6, 60.5, t))) + 0.3 * (t - 60.4), 0.04); const v = expo(lin(61.1, 61.75, t)), w = inC(lin(62.45, 62.86, t)); pose("avion", "M", mix(-420, 520, v) + 1100 * w, mix(1420, 980, v) - 620 * w + 16 * Math.sin(t * 5), t > 61.08 ? 1.55 : 0, 0.5 + 0.12 * Math.sin(t * 4), -0.35, 0.34 + 0.08 * Math.sin(t * 3.3) + 0.2 * w, 2); }
    // Z · retour à la première image
    if (vis("Z")) st("z-gh", { transform: `translateX(${mix(-30, 60, io(lin(63, DURATION - 0.1, t))).toFixed(1)}px)` });
    M.rendre(DEV);
  };

  // ---------- jeu du personnage
  [[6.55, "content", "pointe"], [29.7, "malin", "croise"], [37.85, "content", "salue"], [52.8, "insiste", "pointe"], [62.8, "wow", "pointe"]].forEach(([t, e, p]) => ACT(t, e, p));
  [[0, 0, -4], [0.42, 5, -8], [6.6, 0, -10], [7.3, -5, -12], [8.3, 5, -12], [9.3, 6, -12], [29.8, 0, -4], [30.7, 4, -2], [37.9, 0, -8], [38.7, -5, -12], [39.6, 5, -10], [52.9, 0, -4], [54.1, 0, -14], [54.9, 0, -4], [62.9, 0, -4], [64.2, 3, -13], [65.2, 0, -4]].forEach((k) => LOOK(...k));

  // ---------- sons
  PASS.forEach(([a, d, k], i) => { if (k === "rond") { SFX("whoosh-in", a - 0.2, -20); SFX("boom", a + 0.02, -16); } else if (k === "zoom") { SFX("whoosh-in", a - 0.1, -20); SFX("subimpact", a + 0.16, -15); } else SFX(i % 2 ? "whoosh-out" : "whoosh-in", a + 0.02, -20); });
  [["thud", 0.98, -22], ["uipop", 3.46, -18], ["coins", 3.7, -17], ["ding1", 3.68, -20], ["whip", 5.68, -22], ["whip", 5.79, -22], ["whip", 5.9, -22], ["subimpact", 6.14, -17], ["pop", 7.55, -21], ["pop", 7.95, -21], ["pop", 8.6, -21], ["ding0", 9.25, -21], ["uipop", 11.6, -19], ["thud", 12.05, -21], ["stamp", 14.62, -20], ["lock", 16.6, -22], ["keys", 16.85, -24], ["ding1", 18.02, -20], ["card", 19.3, -21], ["card", 21.45, -21], ["pop", 23.92, -18], ["notif", 24.45, -21], ["paperflip", 25.8, -21], ["thud", 26.8, -20], ["thud", 26.95, -21], ["card", 27.55, -20], ["bip", 28.42, -21], ["kaching", 29.36, -17], ["reveal", 30.3, -21], ["coins", 32.75, -19], ["thud", 35.34, -18], ["paperflip", 35.5, -21], ["scratch", 35.8, -22], ["thud", 37.4, -16], ["ding2", 37.6, -21], ["notif", 38.72, -20], ["uipop", 39.62, -19], ["coins", 43.55, -21], ["coins", 44.35, -21], ["coins", 45.05, -21], ["chime1", 46.95, -19], ["tick", 48.4, -20], ["tick", 48.8, -20], ["tick", 49.2, -20], ["tick", 49.6, -20], ["coins", 50.95, -19], ["coins", 51.45, -20], ["thud", 54.46, -16], ["ding0", 56.17, -20], ["ding1", 57.42, -20], ["bip", 58.45, -20], ["shutter", 59.1, -20], ["stamp", 60.05, -19], ["whip", 61.12, -20], ["whoosh-out", 62.5, -20], ["notif", 64.28, -20]].forEach((q) => SFX(...q));

  for (let i = 1; i < GK.length; i++) { const d = Math.hypot(GK[i][1][0] - GK[i - 1][1][0], GK[i][1][1] - GK[i - 1][1][1]); if (d > 8 && GK[i][0] > 1.5 && GK[i][0] < DURATION - 1.2) BLINK.push(GK[i][0] - 0.02); }
  BLINK.sort((a, b) => a - b); for (let i = BLINK.length - 1; i > 0; i--) if (BLINK[i] - BLINK[i - 1] < 0.9) BLINK.splice(i, 1);
  tl.set({}, {}, DURATION); window.__duration = DURATION; window.__sfx = CUES.sort((a, b) => a.t - b.t);
  // life() est rappelé à la main : GSAP ne le fait pas si le temps n'a pas changé (première image)
  window.__seek = (t) => { const x = Math.max(t, 0.001); tl.seek(x, false); life(x); };
  window.__seek(0); return true;
