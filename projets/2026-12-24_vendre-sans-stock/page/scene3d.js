// Objets 3D de la vidéo (three.js, licence MIT). 1 unité = 100 points de l'image ; (0,0) = centre de l'écran.
// Assemblage : voir scripts/construire-page.py → assets/lib/scene3d.min.js, qui expose window.S3D
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
const W = 1080, H = 1920, ROUGE = "#D81712";
const V = (x, y, z) => new THREE.Vector3(x, y, z);
let sd = 7; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
const cnv = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
const tex = (c, srgb = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
const mat = (o) => new THREE.MeshStandardMaterial(o);
const rrect = (w, h, r) => { const s = new THREE.Shape(), x = -w / 2, y = -h / 2; s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0); s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2); s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, 1.5 * Math.PI); return s; };

export function creer(canvas) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(W, H, false); r.toneMapping = THREE.NoToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  const sc = new THREE.Scene(), pm = new THREE.PMREMGenerator(r); sc.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; sc.environmentIntensity = 0.5;
  const cam = new THREE.PerspectiveCamera(2 * Math.atan(9.6 / 36) * 180 / Math.PI, W / H, 1, 90); cam.position.z = 36;
  const key = new THREE.DirectionalLight("#fff", 2.1); key.position.set(-7, 12, 14); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.radius = 5; key.shadow.bias = -0.0006; key.shadow.normalBias = 0.03;
  Object.assign(key.shadow.camera, { left: -9, right: 9, top: 11, bottom: -11, near: 1, far: 50 }); const rim = new THREE.DirectionalLight("#fff", 1.1); rim.position.set(9, 3, -8); sc.add(key, rim);
  const metal = mat({ color: "#b9b9b9", metalness: 1, roughness: 0.28 }), noir = mat({ color: "#191919", roughness: 0.55, metalness: 0.1, envMapIntensity: 0.8 }), rouge = mat({ color: ROUGE, roughness: 0.42, envMapIntensity: 0.45 });

  // ---- corde à sauter
  const corde = () => {
    const g = new THREE.Group(), prof = [[0, 0], [0.2, 0], [0.27, 0.06], [0.27, 0.3]];
    for (let i = 0; i < 9; i++) prof.push([0.27, 0.34 + i * 0.17], [0.235, 0.38 + i * 0.17], [0.235, 0.44 + i * 0.17], [0.27, 0.48 + i * 0.17]);
    prof.push([0.27, 2.05], [0.21, 2.2]); const geo = new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 48), bague = new THREE.CylinderGeometry(0.2, 0.225, 0.34, 48), bille = new THREE.CylinderGeometry(0.1, 0.15, 0.2, 32);
    const poignee = (x, y, z, rz, rx) => { const h = new THREE.Group(), a = new THREE.Mesh(geo, noir), b = new THREE.Mesh(bague, rouge), c = new THREE.Mesh(bille, metal); b.position.y = 2.36; c.position.y = 2.62; h.add(a, b, c); h.position.set(x, y, z); h.rotation.set(rx, 0, rz); g.add(h); h.updateMatrixWorld(true); return h; };
    const h1 = poignee(-1.05, -2.9, 0.75, 0.16, 0.12), h2 = poignee(1.05, -2.9, 0.95, -0.16, 0.12);
    const bout = (h, y) => V(0, y, 0).applyMatrix4(h.matrixWorld), P = [bout(h1, 2.68), bout(h1, 3.1)];
    // la corde fait deux tours et demi entre les deux poignées
    const N = 34, T = 2.5; for (let i = 1; i < N; i++) { const u = i / N, a = -Math.PI * 0.72 - u * 2 * Math.PI * T, k = Math.sin(Math.PI * Math.min(1, u * 5) / 2) * Math.sin(Math.PI * Math.min(1, (1 - u) * 5) / 2), R = 1.95 + 0.16 * Math.sin(i * 1.7); P.push(V(Math.cos(a) * (R + 0.18) * (0.8 + 0.2 * k), 1.35 + Math.sin(a) * R * (0.9 + 0.1 * k), 0.55 - 1.0 * u + 0.12 * Math.sin(i * 2.3) + 0.4 * (1 - k))); }
    P.push(bout(h2, 3.1), bout(h2, 2.68));
    const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P, false, "centripetal"), 520, 0.085, 18), rouge); g.add(m);
    g.traverse((o) => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); return g; };

  // ---- pièces
  const face = cnv(1024, 1024), bump = cnv(1024, 1024);
  [[face, "#c9c9c9", "#8a8a8a", "#3d3d3d"], [bump, "#000", "#fff", "#fff"]].forEach(([c, f, b, e]) => { const x = c.getContext("2d"); x.fillStyle = f; x.fillRect(0, 0, 1024, 1024); x.strokeStyle = b; x.lineWidth = 34; x.beginPath(); x.arc(512, 512, 452, 0, 7); x.stroke(); x.fillStyle = e; x.font = "800 640px Inter"; x.textAlign = "center"; x.textBaseline = "middle"; x.translate(512, 512); x.rotate(-Math.PI / 2); x.fillText("€", 0, 30); });
  const tr = cnv(1024, 16), tx = tr.getContext("2d"); for (let i = 0; i < 128; i++) { tx.fillStyle = i % 2 ? "#fff" : "#000"; tx.fillRect(i * 8, 0, 8, 16); }
  const face2 = (rot) => { const a = tex(face), b = tex(bump, false); [a, b].forEach((q) => { q.center.set(0.5, 0.5); q.rotation = rot; }); return mat({ map: a, bumpMap: b, bumpScale: 5, metalness: 0.9, roughness: 0.3 }); }, mf = face2(0), mt = mat({ color: "#a8a8a8", metalness: 1, roughness: 0.32, bumpMap: tex(tr, false), bumpScale: 4 }), geoP = new THREE.CylinderGeometry(1, 1, 0.17, 96);
  const piece = () => { const m = new THREE.Mesh(geoP, [mt, mf, mf]), g = new THREE.Group(); m.rotation.x = Math.PI / 2; g.add(m); return g; };

  // ---- téléphone : l'écran est dessiné à part, il change quand le client paie
  const ec = cnv(840, 1740), ex = ec.getContext("2d"), et = tex(ec); let vue = null, etat = "";
  const ecran = (paye, appui) => { const cle = paye.toFixed(3) + "|" + appui.toFixed(3); if (cle === etat) return; etat = cle; const x = ex; x.fillStyle = "#F4F0E8"; x.fillRect(0, 0, 840, 1740);
    x.textAlign = "center"; x.textBaseline = "middle"; x.fillStyle = "#141414"; x.font = "800 70px Inter"; x.fillText("Ta boutique", 420, 200); x.fillStyle = "#E4DED2"; x.beginPath(); x.roundRect(60, 290, 720, 780, 56); x.fill(); if (vue) x.drawImage(vue, 150, 300, 540, 760);
    x.fillStyle = "#141414"; x.font = "800 74px Inter"; x.fillText("Corde à sauter", 420, 1160); x.fillStyle = "#CFC8BA"; [[180, 480], [250, 340]].forEach(([a, l], i) => { x.beginPath(); x.roundRect(a, 1236 + i * 52, l, 26, 13); x.fill(); });
    const e = 1 - 0.07 * appui; x.save(); x.translate(420, 1490); x.scale(e, e); x.fillStyle = paye > 0 ? "#D81712" : "#141414"; x.beginPath(); x.roundRect(-340, -105, 680, 210, 62); x.fill(); x.fillStyle = "#fff"; x.font = "800 96px Inter"; if (paye > 0) { x.fillText("Payé", 62, 6); x.strokeStyle = "#fff"; x.lineWidth = 22; x.lineCap = x.lineJoin = "round"; x.beginPath(); x.moveTo(-190, 4); x.lineTo(-158, 38); x.lineTo(-100, -34); x.stroke(); } else x.fillText("Acheter", 0, 6); x.restore();
    if (appui > 0) { x.strokeStyle = `rgba(216,23,18,${0.9 * (1 - paye)})`; x.lineWidth = 16; x.beginPath(); x.arc(420, 1490, 60 + 170 * appui, 0, 7); x.stroke(); } et.needsUpdate = true; };
  const tel = () => { const g = new THREE.Group(), w = 4.3, h = 8.7, c = new THREE.Mesh(new THREE.ExtrudeGeometry(rrect(w - 0.12, h - 0.12, 0.62), { depth: 0.28, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 6, curveSegments: 24 }), mat({ color: "#8f8f8f", metalness: 1, roughness: 0.25 })); c.position.z = -0.2;
    const plaque = (a, b, rr, z, m) => { const q = new THREE.ShapeGeometry(rrect(a, b, rr), 24), p = q.attributes.position, uv = q.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / a + 0.5, p.getY(i) / b + 0.5); const o = new THREE.Mesh(q, m); o.position.z = z; return o; };
    const bt = new THREE.Mesh(new RoundedBoxGeometry(0.1, 1, 0.16, 3, 0.04), mat({ color: "#777", metalness: 1, roughness: 0.3 })); bt.position.set(w / 2 + 0.02, 1.4, -0.03);
    g.add(c, plaque(w - 0.06, h - 0.06, 0.62, 0.145, new THREE.MeshBasicMaterial({ color: "#0b0b0b" })), plaque(w - 0.32, h - 0.32, 0.5, 0.152, new THREE.MeshBasicMaterial({ map: et })), plaque(1.15, 0.3, 0.15, 0.158, new THREE.MeshBasicMaterial({ color: "#0b0b0b" })), bt); g.children[3].position.y = h / 2 - 0.5; return g; };

  // ---- étagère et cartons
  const carton = (i) => { const k = (ruban, et) => { const c = cnv(512, 512), x = c.getContext("2d"); x.fillStyle = ["#c9c1b2", "#beb6a7", "#d2cabc"][i % 3]; x.fillRect(0, 0, 512, 512); for (let n = 0; n < 2600; n++) { const v = rnd() < 0.5 ? 0 : 255; x.fillStyle = `rgba(${v},${v},${v},${0.07 * rnd()})`; x.fillRect(rnd() * 512, rnd() * 512, 2 + rnd() * 22, 1.4); }
      if (ruban) { x.fillStyle = "#D81712"; x.fillRect(218, 0, 76, ruban === 1 ? 512 : 130); } if (et) { x.fillStyle = "#fff"; x.fillRect(296, 318, 160, 124); x.fillStyle = "#141414"; for (let n = 0; n < 22; n++) x.fillRect(312 + n * 6, 392, 1 + rnd() * 3.4, 36); x.fillRect(312, 336, 92, 9); x.fillRect(312, 354, 124, 6); x.fillRect(312, 368, 108, 6); } return mat({ map: tex(c), roughness: 0.85, envMapIntensity: 0.7 }); };
    const a = k(0, 0); return new THREE.Mesh(new RoundedBoxGeometry(1.95, 1.62, 1.6, 4, 0.03), [a, a, k(1, 0), a, k(2, 1), a]); };
  const ETG = { L: 7.1, y: [-3.9, -1.25, 1.4, 4.05] };
  const etagere = () => { const g = new THREE.Group(), bois = mat({ color: "#e9e4da", roughness: 0.6, envMapIntensity: 0.6 }), pm2 = mat({ color: "#1c1c1c", roughness: 0.4, metalness: 0.7 }), b = []; ETG.y.forEach((y) => { const p = new THREE.Mesh(new RoundedBoxGeometry(ETG.L, 0.16, 2.3, 3, 0.04), bois); p.position.y = y; g.add(p); });
    [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([a, c]) => { const p = new THREE.Mesh(new THREE.BoxGeometry(0.15, 8.8, 0.15), pm2); p.position.set(a * (ETG.L / 2 - 0.02), 0.05, c * 1.08); g.add(p); });
    for (let l = 0; l < 3; l++) for (let c = 0; c < 3; c++) { const m = carton(l * 3 + c), y0 = ETG.y[l] + 0.08 + 0.81; m.userData = { x: (c - 1) * 2.25 + (rnd() - 0.5) * 0.12, y: y0, z: 0.1 + (rnd() - 0.5) * 0.25, ry: (rnd() - 0.5) * 0.28, s: rnd() }; g.add(m); b.push(m); }
    g.traverse((o) => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); g.userData.cartons = b; return g; };

  const O = { corde: corde(), tel: tel(), etagere: etagere(), pieces: new THREE.Group(), devant: new THREE.Group() };
  for (let i = 0; i < 30; i++) O.pieces.add(piece()); for (let i = 0; i < 5; i++) O.devant.add(piece());
  const G = {}; for (const [n, o] of Object.entries(O)) { const p = new THREE.Group(); p.add(o); p.visible = false; sc.add(p); G[n] = { pose: p, objet: o }; }
  // photo de la corde pour la page de la boutique
  G.corde.pose.visible = true; G.corde.pose.rotation.set(0.05, -0.35, 0); r.render(sc, cam); vue = cnv(540, 760); vue.getContext("2d").drawImage(canvas, 540 - 330, 960 - 460, 660, 929, 0, 0, 540, 760); G.corde.pose.visible = false;
  let dessine = true;
  return { G, ecran, etagere: ETG, V,
    // devant = toile 2D floue placée au premier plan (pièces proches de la caméra)
    rendre(devant) { const actif = Object.values(G).some((g) => g.pose.visible); if (!actif && !dessine) return; const d = G.devant.pose.visible, x = devant.getContext("2d"); x.clearRect(0, 0, devant.width, devant.height);
      if (d) { const av = Object.values(G).map((g) => g.pose.visible); Object.values(G).forEach((g) => (g.pose.visible = g === G.devant)); r.render(sc, cam); x.drawImage(canvas, 0, 0, devant.width, devant.height); Object.values(G).forEach((g, i) => (g.pose.visible = av[i])); G.devant.pose.visible = false; }
      r.render(sc, cam); G.devant.pose.visible = d; dessine = actif; } };
}
