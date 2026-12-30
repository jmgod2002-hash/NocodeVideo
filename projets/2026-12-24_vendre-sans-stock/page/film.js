  // =====================================================================
  // LE FILM : style rouge, noir et blanc cassé
  //  scènes A, B, C… : chacune a un fond (sous les objets 3D) et un texte (au-dessus) qui bougent ensemble
  // =====================================================================
  const M = window.S3D.creer($("gl")), G = M.G, DEV = $("devant");
  const lin = (a, b, t) => clamp((t - a) / (b - a)), expo = (u) => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * u)), inC = (u) => u * u * u, io = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
  const ressort = (u, k = 1.5) => (u <= 0 ? 0 : u >= 1 ? 1 : 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2)), mix = (a, b, u) => a + (b - a) * u, X = (px) => (px - 540) / 100, Y = (py) => (960 - py) / 100;
  let g0 = 5; const gr = () => ((g0 = (g0 * 48271) % 2147483647) / 2147483647);

  // texte : chaque mot arrive flou puis devient net, au moment où la voix le dit
  document.querySelectorAll("#textes [data-m]").forEach((e) => { const t = Math.max(0.02, +e.dataset.m - 0.05); tl.set(e, { autoAlpha: 0 }, 0);
    tl.fromTo(e, { autoAlpha: 0, y: 46, scale: 1.16, filter: B(24) }, { autoAlpha: 1, y: 0, scale: 1, filter: B(0), duration: 0.36, ease: "power3.out", immediateRender: false }, t); });

  // passages : [début, durée, type, scène qui sort, scène qui entre]
  const PASS = window.PASSAGES, SC_ = [...document.querySelectorAll("#cam > .sc[data-s]")].map((e) => e.dataset.s), DEC = {};
  const FE = document.querySelector("#mb feGaussianBlur");
  const passages = (t) => { let sx = 0, sy = 0; SC_.forEach((s) => (DEC[s] = { on: false, x: 0, y: 0, clip: "", asp: 1 })); let cur = SC_[0];
    for (const [a, d, k, , e] of PASS) if (t >= a + d) cur = e; DEC[cur].on = true;
    // avant le rond, le texte de la scène est aspiré par le point de départ du rond
    for (const [a, d, k, s, , ...o] of PASS) if (k === "rond" && t >= a - 0.17 && t < a + d) { DEC[s].asp = Math.max(0.001, 1 - inC(lin(a - 0.17, a + 0.01, t))); DEC[s].pt = o; }
    for (const [a, d, k, s, e, ...o] of PASS) if (t >= a && t < a + d) { const u = (t - a) / d; DEC[s].on = DEC[e].on = true;
      if (k === "glisse") { const v = io(u), f = Math.pow(Math.sin(Math.PI * u), 2); DEC[s].x = -1080 * v; DEC[e].x = 1080 * (1 - v); sx = 62 * f; }
      if (k === "monte") { const v = io(u), f = Math.pow(Math.sin(Math.PI * u), 2); DEC[s].y = -1920 * v; DEC[e].y = 1920 * (1 - v); sy = 80 * f; }
      if (k === "rond") DEC[e].clip = `circle(${(1500 * inC(u) + 40).toFixed(1)}px at ${o[0]}px ${o[1]}px)`; }
    document.querySelectorAll("#cam [data-s]").forEach((el) => { const q = DEC[el.dataset.s]; el.style.visibility = q.on ? "visible" : "hidden"; el.style.transform = `translate(${q.x.toFixed(1)}px, ${q.y.toFixed(1)}px)`; el.style.clipPath = q.clip || "none";
      if (q.asp < 1 && el.parentNode.id === "textes") { el.style.transformOrigin = `${q.pt[0]}px ${q.pt[1]}px`; el.style.transform = `scale(${q.asp.toFixed(4)})`; if (q.asp < 0.01) el.style.visibility = "hidden"; } });
    if (sx > 0.5 || sy > 0.5) { FE.setAttribute("stdDeviation", `${sx.toFixed(1)} ${sy.toFixed(1)}`); $("cam").style.filter = "url(#mb)"; } else $("cam").style.filter = "none"; };
  const st = (id, o) => { const e = $(id); if (e) Object.assign(e.style, o); };
  // place un objet 3D : scène, centre en points de l'image, taille, rotations
  const pose = (n, s, x, y, e, rx, ry, rz = 0) => { const p = G[n].pose, q = DEC[s]; p.visible = q.on && e > 0.001; if (!p.visible) return; p.position.set(X(x + q.x), Y(y + q.y), 0); p.scale.setScalar(e); p.rotation.set(rx, ry, rz); };

  // pièces : partent du téléphone au moment où il paie, retombent
  const PI_ = G.pieces.objet.children.map((o, i) => ({ o, t: 3.67 + (i % 5) * 0.012, an: (i / 30) * 2 * Math.PI + gr() * 0.25, R: (i % 4 ? 3.4 : 5.6) + ((i * 7) % 10) * (i % 4 ? 0.42 : 0.2), z: i % 4 ? -2.4 + gr() : 1.6 + gr(), r: 0.5 + gr() * 0.36, wx: (gr() - 0.5) * 1.2, wy: (gr() < 0.5 ? -1 : 1) * (3 + gr() * 4), a: (gr() - 0.5) * 1.2 }));
  const DV_ = G.devant.objet.children.map((o, i) => ({ o, t: 3.66 + i * 0.05, x0: [-4.0, 4.2, -4.5, 4.6, 3.9][i], vy: 27 + gr() * 6, r: 1.15 + gr() * 0.5, wx: 3 + gr() * 4, wy: 2 + gr() * 3 }));

  window.__upd = (t) => {
    passages(t); Object.values(G).forEach((g) => (g.pose.visible = false));
    // A · lui, le rond rouge, le mot géant
    const batt = 0.09 * Math.exp(-Math.max(0, t - 0.45) * 7) * (t > 0.45 ? 1 : 0); st("a-rond", { transform: `scale(${(1 + 0.05 * lin(0, 1.2, t) + batt).toFixed(4)})` }); st("a-gh", { transform: `translateX(${(60 - 120 * t).toFixed(1)}px)` }); st("persoW", { transform: `scale(${(1 + 0.035 * lin(0, 1.2, t)).toFixed(4)})` });
    // B · le produit dans son cadre
    { const u = expo(lin(0.66, 1.7, t)), d = ressort(lin(0.98, 1.4, t)); st("b-rouge", { transform: `translate(${(52 * d).toFixed(1)}px, ${(52 * d).toFixed(1)}px)` }); st("b-cadre", { transform: `scale(${(1 + 0.03 * lin(0.7, 2.7, t)).toFixed(4)})` });
      pose("corde", "B", 520, 1000, 1.2 + 0.05 * lin(0.7, 2.7, t), 0.06 + 0.1 * (1 - u), mix(-2.6, -0.42, u) + 0.34 * lin(0.9, 2.7, t), 0.05); st("b-ombre", { opacity: 0.5 }); }
    // C · le client paie : téléphone, puis pièces
    { const u = expo(lin(2.42, 3.5, t)), f = inC(lin(4.36, 4.56, t)), app = lin(3.42, 3.58, t) * (1 - lin(3.66, 3.78, t)), p = t >= 3.66 ? 1 : 0, choc = t > 3.68 ? 0.07 * Math.exp(-(t - 3.68) * 8) * Math.cos((t - 3.68) * 22) : 0;
      M.ecran(p, app); pose("tel", "C", 540, 1010, (0.97 + 0.05 * lin(2.5, 4.3, t) + choc) * (1 - f), 0.05 - 0.12 * (1 - u), mix(3.9, 0.34, u) - 0.5 * lin(2.9, 4.4, t), -0.05 + 0.05 * lin(2.6, 4.3, t));
      st("c-r1", { transform: `rotate(${(-15 + 10 * lin(2.4, 4.5, t)).toFixed(2)}deg)` }); st("c-r2", { transform: `rotate(${(15 - 10 * lin(2.4, 4.5, t)).toFixed(2)}deg)` }); st("c-rond", { transform: `scale(${(ressort(lin(3.66, 3.98, t), 2) * (1 - f)).toFixed(4)})` });
      const on = DEC.C.on && t > 3.68 && f < 1; pose("pieces", "C", 540, 1010, on ? 1 : 0, 0, 0); pose("devant", "C", 540, 1010, on ? 1 : 0, 0, 0);
      PI_.forEach((q) => { const s = Math.max(0, t - q.t), k = Math.min(1, s * 12) * (1 - f), D = q.R * (1 - Math.exp(-7 * s)) * (1 - f); q.o.visible = s > 0; q.o.position.set(Math.cos(q.an) * D * 0.92, (Math.sin(q.an) * D * (Math.sin(q.an) > 0 ? 0.52 : 1.15) + 0.9 * s - 2.6 * s * s) * (1 - f), q.z); q.o.scale.setScalar(Math.max(0.001, q.r * k)); q.o.rotation.set(q.a + q.wx * s, 0.8 * q.a + q.wy * s, 0.3 * q.a); });
      DV_.forEach((q) => { const s = Math.max(0, t - q.t); q.o.visible = s > 0; q.o.position.set(q.x0 * (1 + 0.5 * s), -11 + q.vy * s - 8 * s * s, 9); q.o.scale.setScalar(q.r); q.o.rotation.set(q.wx * s, q.wy * s, 0.4); }); }
    // D · l'étagère se vide : vendre sans stock
    { const u = ressort(lin(4.72, 5.2, t), 1.2), v = lin(4.7, 7.4, t); pose("etagere", "D", 540, 1070, t > 4.7 ? mix(0.55, 0.86, u) + 0.03 * v : 0, 0.13, mix(-1.1, -0.5, expo(lin(4.7, 5.7, t))) + 0.3 * v); st("d-gh", { transform: `translateX(${(-60 * v).toFixed(1)}px)` });
      G.etagere.objet.userData.cartons.forEach((m, i) => { const q = m.userData, ordre = [8, 6, 7, 5, 3, 4, 2, 0, 1].indexOf(i), d = 5.68 + ordre * 0.036, s = Math.max(0, t - d), w = lin(0, 0.44, s), dir = (i % 3) - 1 || (i % 2 ? 0.5 : -0.5); m.visible = w < 1; m.position.set(q.x + dir * 13 * w * w, q.y + 3.2 * w - 1.5 * w * w, q.z + 1.5 * Math.min(1, w * 5) + 11 * w * w); m.rotation.set(-2.2 * w * w, q.ry + dir * 2.4 * w, dir * -1.4 * w); }); }
    M.rendre(DEV);
  };

  // jeu du personnage et sons
  LOOK(0, 0, -4); LOOK(0.42, 5, -8);
  SFX("whoosh-in", 0.62, -19); SFX("thud", 0.98, -22); SFX("whoosh-out", 2.26, -19); SFX("uipop", 3.46, -18); SFX("coins", 3.7, -17); SFX("ding1", 3.68, -20); SFX("whoosh-in", 4.3, -20); SFX("boom", 4.52, -16);
  [0, 3, 6].forEach((i) => SFX("whip", 5.68 + i * 0.036, -22)); SFX("subimpact", 6.14, -17);

  tl.set({}, {}, DURATION); window.__duration = DURATION; window.__sfx = CUES.sort((a, b) => a.t - b.t);
  // life() est rappelé à la main : GSAP ne le fait pas si le temps n'a pas changé (première image)
  window.__seek = (t) => { const x = Math.max(t, 0.001); tl.seek(x, false); life(x); };
  window.__ready = document.fonts.ready.then(() => { window.__seek(0); return true; });
})();
