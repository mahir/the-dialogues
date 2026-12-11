#!/usr/bin/env node
/**
 * Generate 1200×630 Open Graph / social share card PNGs for The Dialogues.
 *
 * Writes:
 *   site/og.png                 homepage share card
 *   site/<slug>/og.png          per-dialogue share card using its stage lens & data
 *
 * Usage:
 *   node tools/og.mjs
 *   node tools/og.mjs --slug what-gives-life-meaning
 */
import { createServer } from 'node:http';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { launch } from './lib/chrome.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = join(ROOT, 'site');
const WIDTH = 1200;
const HEIGHT = 630;

function parseArgs(argv) {
  const opts = { slug: null };
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--slug' && argv[i + 1]) opts.slug = argv[++i];
  }
  return opts;
}

function roman(n) {
  const vals = [
    [1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'],
    [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'],
    [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I'],
  ];
  let out = '';
  for (const [v, s] of vals) {
    while (n >= v) { out += s; n -= v; }
  }
  return out;
}

function buildRendererHtml() {
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;1,8..60,400&display=swap">
<style>
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0;
    width: 1200px; height: 630px; overflow: hidden;
    background: #0e1013; color: #f0ede6;
    font-family: "Schibsted Grotesk", -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  #stage {
    position: fixed; inset: 0; width: 1200px; height: 630px; display: block; z-index: 0;
  }
  .card {
    position: relative; z-index: 1;
    width: 1200px; height: 630px;
    padding: 58px 68px 52px;
    display: flex; flex-direction: column; justify-content: space-between;
  }
  .head {
    display: flex; align-items: center; gap: 13px;
  }
  .dots {
    display: inline-flex; align-items: center; gap: 6px;
  }
  .dot {
    width: 8px; height: 8px; border-radius: 50%;
  }
  .brand {
    font-size: 19px; font-weight: 500; letter-spacing: -0.015em; color: #f0ede6;
  }
  .body {
    max-width: 650px;
    margin: auto 0;
    padding: 12px 0 18px;
  }
  .title {
    margin: 0 0 22px;
    font-family: "Schibsted Grotesk", -apple-system, BlinkMacSystemFont, sans-serif;
    font-weight: 500;
    font-size: 54px;
    line-height: 1.06;
    letter-spacing: -0.03em;
    color: #f0ede6;
    text-wrap: balance;
  }
  .title.md { font-size: 48px; }
  .title.sm { font-size: 43px; line-height: 1.08; }
  .summary {
    margin: 0;
    max-width: 590px;
    font-family: "Source Serif 4", Georgia, serif;
    font-size: 22px;
    line-height: 1.48;
    color: #b4b0a8;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
  .foot {
    display: flex; justify-content: space-between; align-items: center;
    padding-top: 22px;
    border-top: 1px solid rgba(240, 237, 230, 0.12);
    font-size: 16.5px; font-weight: 400; color: #8c8880;
  }
  .foot-left {
    display: flex; align-items: center; gap: 10px;
  }
  .foot-left .strong { color: #d5d1c8; font-weight: 500; }
  .foot-left .sep { opacity: 0.45; }
  .foot-right { color: #b4b0a8; font-weight: 500; letter-spacing: -0.01em; }
</style>
</head>
<body>
<canvas id="stage" width="2400" height="1260"></canvas>
<div class="card">
  <header class="head">
    <span class="dots" aria-hidden="true">
      <span class="dot" id="dot-h"></span>
      <span class="dot" id="dot-a"></span>
    </span>
    <span class="brand" id="brand">The Dialogues</span>
  </header>
  <main class="body">
    <h1 class="title" id="title"></h1>
    <p class="summary" id="summary"></p>
  </main>
  <footer class="foot">
    <div class="foot-left" id="foot-left"></div>
    <div class="foot-right" id="foot-right">the-dialogues.com</div>
  </footer>
</div>
<script>
const STAGES = {
  orbit:   { name: 'Celestial Orbit',    void: '#0e1013', human: [232, 162, 100], ai: [141, 185, 230], shared: [220, 199, 156] },
  waves:   { name: 'Wave Interference',  void: '#0d1113', human: [234, 150, 118], ai: [128, 206, 198], shared: [222, 206, 168] },
  prism:   { name: 'Optical Refraction', void: '#100f14', human: [238, 184, 110], ai: [188, 168, 238], shared: [236, 224, 200] },
  fulcrum: { name: 'The Balance',        void: '#101012', human: [230, 154, 104], ai: [142, 194, 212], shared: [220, 204, 164] },
  score:   { name: 'Graphic Score',      void: '#0e1013', human: [234, 168, 100], ai: [118, 200, 190], shared: [158, 184, 236] },
  topo:    { name: 'Topographic Relief', void: '#0d1110', human: [228, 148, 106], ai: [142, 194, 210], shared: [222, 204, 154] },
  arch:    { name: 'Architecture',       void: '#101012', human: [236, 162, 96],  ai: [132, 172, 228], shared: [226, 214, 188] },
};

function rng(seed) {
  return () => {
    seed |= 0;
    seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function hashStr(s) {
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function rgba(rgb, a) { return \`rgba(\${rgb[0]},\${rgb[1]},\${rgb[2]},\${a})\`; }

function drawGlowBody(g, x, y, r, rgb) {
  const gr = g.createRadialGradient(x, y, 0, x, y, r * 6.5);
  gr.addColorStop(0, rgba(rgb, 0.55));
  gr.addColorStop(0.32, rgba(rgb, 0.16));
  gr.addColorStop(1, rgba(rgb, 0));
  g.fillStyle = gr;
  g.beginPath(); g.arc(x, y, r * 6.5, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#fffaf2';
  g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
}

function drawConstellation(g, cx, cy, rx, ry, concepts, edges, st, seed) {
  if (!concepts || !concepts.length) return;
  const r = rng(seed + 77);
  const pts = concepts.map((c, i) => {
    const a = (i / concepts.length) * Math.PI * 2 - Math.PI * 0.42 + (r() - 0.5) * 0.28;
    const rad = 0.62 + (i % 3) * 0.14 + r() * 0.12;
    return {
      x: cx + Math.cos(a) * rx * rad,
      y: cy + Math.sin(a) * ry * rad,
      c,
    };
  });
  for (const edge of (edges || []).slice(0, 26)) {
    const [a, b, rel = 'seq'] = edge;
    const p1 = pts[a], p2 = pts[b];
    if (!p1 || !p2) continue;
    const mx = (p1.x + p2.x) / 2, my = (p1.y + p2.y) / 2;
    const bend = ((a * 5 + b * 3) % 2 ? 1 : -1) * 0.14;
    const qx = mx - (p2.y - p1.y) * bend, qy = my + (p2.x - p1.x) * bend;
    g.save();
    if (rel === 'contrast') g.setLineDash([4, 6]);
    g.strokeStyle = rel === 'bridge' ? rgba(st.shared, 0.34) : rel === 'contrast' ? rgba(st.human, 0.24) : 'rgba(240,237,230,0.13)';
    g.lineWidth = rel === 'bridge' ? 1.3 : 0.9;
    g.beginPath(); g.moveTo(p1.x, p1.y); g.quadraticCurveTo(qx, qy, p2.x, p2.y); g.stroke();
    g.restore();
  }
  for (const p of pts) {
    const shared = p.c.shared;
    const col = shared ? st.shared : (p.c.speakers && p.c.speakers[0] === 'human' ? st.human : st.ai);
    const sz = (shared ? 3.2 : 2.3) + Math.min(2.4, Math.sqrt(p.c.count || 1) * 0.65);
    const gr = g.createRadialGradient(p.x, p.y, 0, p.x, p.y, sz * 5);
    gr.addColorStop(0, rgba(col, 0.52)); gr.addColorStop(1, rgba(col, 0));
    g.fillStyle = gr; g.beginPath(); g.arc(p.x, p.y, sz * 5, 0, Math.PI * 2); g.fill();
    if (shared) {
      g.strokeStyle = rgba(st.shared, 0.65); g.lineWidth = 1;
      g.beginPath(); g.arc(p.x, p.y, sz + 4.5, 0, Math.PI * 2); g.stroke();
    }
    g.fillStyle = '#fffaf2';
    g.beginPath(); g.arc(p.x, p.y, sz, 0, Math.PI * 2); g.fill();
  }
}

function drawStageArtwork(g, W, H, data, st) {
  const stage = data.stage || 'orbit';
  const seed = hashStr(data.slug || 'home');
  const r = rng(seed);
  const cx = 928, cy = 296;
  const tensions = (data.tensions && data.tensions.length) ? data.tensions : [0.24, 0.38, 0.55, 0.72, 0.64, 0.42, 0.22];
  const concepts = data.concepts || [];
  const edges = data.edges || [];

  // Background ground + soft ambient atmospheric washes
  g.fillStyle = st.void;
  g.fillRect(0, 0, W, H);

  const washA = g.createRadialGradient(cx + 40, cy - 30, 10, cx + 40, cy - 30, 480);
  washA.addColorStop(0, rgba(st.ai, 0.15));
  washA.addColorStop(0.55, rgba(st.ai, 0.04));
  washA.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = washA; g.fillRect(0, 0, W, H);

  const washH = g.createRadialGradient(cx - 120, cy + 70, 10, cx - 120, cy + 70, 420);
  washH.addColorStop(0, rgba(st.human, 0.13));
  washH.addColorStop(0.55, rgba(st.human, 0.03));
  washH.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = washH; g.fillRect(0, 0, W, H);

  // Subtle star dust across the studio darkroom
  for (let i = 0; i < 180; i++) {
    const x = r() * W, y = r() * H;
    const bias = x > 560 ? 1 : 0.45;
    const sz = Math.pow(r(), 3) * 1.45 + 0.35;
    g.fillStyle = \`rgba(240,237,230,\${(0.06 + r() * 0.24) * bias})\`;
    g.beginPath(); g.arc(x, y, sz, 0, Math.PI * 2); g.fill();
  }

  // Subtle outer architectural hairline frame
  g.strokeStyle = 'rgba(240, 237, 230, 0.075)';
  g.lineWidth = 1;
  g.strokeRect(26.5, 26.5, W - 53, H - 53);

  if (stage === 'prism') {
    const sz = 112;
    const vs = [0, 1, 2].map((k) => {
      const a = -Math.PI / 2 + (k * Math.PI * 2) / 3;
      return [cx - 10 + Math.cos(a) * sz, cy + 12 + Math.sin(a) * sz];
    });
    const inX = (vs[0][0] + vs[2][0]) * 0.5, inY = (vs[0][1] + vs[2][1]) * 0.5;
    const outX = (vs[0][0] + vs[1][0]) * 0.5, outY = (vs[0][1] + vs[1][1]) * 0.5;

    // Incoming warm human beam
    const inGrad = g.createLinearGradient(cx - 250, inY + 18, inX, inY);
    inGrad.addColorStop(0, rgba(st.human, 0.05));
    inGrad.addColorStop(1, rgba(st.human, 0.85));
    g.strokeStyle = inGrad; g.lineWidth = 2.4;
    g.beginPath(); g.moveTo(cx - 240, inY + 16); g.lineTo(inX, inY); g.stroke();

    // Refracted internal beam
    g.strokeStyle = rgba(st.shared, 0.38); g.lineWidth = 8;
    g.beginPath(); g.moveTo(inX, inY); g.lineTo(outX, outY); g.stroke();

    // Spectral dispersion fan weighted by tensions
    for (let i = -5; i <= 5; i++) {
      const frac = i / 5;
      const ang = frac * 0.42 - 0.04;
      const len = 240 + (tensions[Math.abs(i) % tensions.length] || 0.5) * 80;
      const col = frac < -0.2 ? st.human : frac > 0.2 ? st.ai : st.shared;
      const rayG = g.createLinearGradient(outX, outY, outX + Math.cos(ang) * len, outY + Math.sin(ang) * len);
      rayG.addColorStop(0, rgba(col, i === 0 ? 0.68 : 0.45));
      rayG.addColorStop(1, rgba(col, 0));
      g.strokeStyle = rayG; g.lineWidth = i === 0 ? 2.2 : 1.3;
      g.beginPath(); g.moveTo(outX, outY); g.lineTo(outX + Math.cos(ang) * len, outY + Math.sin(ang) * len); g.stroke();
    }

    // Prism glass body
    const pGrad = g.createLinearGradient(vs[2][0], vs[0][1], vs[1][0], vs[1][1]);
    pGrad.addColorStop(0, 'rgba(240,237,230,0.08)');
    pGrad.addColorStop(1, 'rgba(240,237,230,0.015)');
    g.fillStyle = pGrad;
    g.beginPath(); g.moveTo(vs[0][0], vs[0][1]); g.lineTo(vs[1][0], vs[1][1]); g.lineTo(vs[2][0], vs[2][1]); g.closePath();
    g.fill();
    g.strokeStyle = rgba(st.shared, 0.68); g.lineWidth = 1.6; g.stroke();

    drawConstellation(g, cx, cy, 220, 210, concepts, edges, st, seed);
    drawGlowBody(g, cx - 190, inY + 12, 5.5, st.human);
    drawGlowBody(g, outX + 150, outY + 26, 5.2, st.ai);

  } else if (stage === 'waves') {
    const hx = cx - 96, ax = cx + 96;
    for (let i = 1; i <= 11; i++) {
      const rr = i * 24;
      const alpha = Math.max(0.05, 0.34 - i * 0.024);
      g.strokeStyle = rgba(st.human, alpha); g.lineWidth = 1.1;
      g.beginPath(); g.ellipse(hx, cy, rr, rr * 0.72, 0, 0, Math.PI * 2); g.stroke();
      g.strokeStyle = rgba(st.ai, alpha);
      g.beginPath(); g.ellipse(ax, cy, rr, rr * 0.72, 0, 0, Math.PI * 2); g.stroke();
    }
    // Standing nodal axis
    g.save();
    g.setLineDash([4, 6]);
    g.strokeStyle = rgba(st.shared, 0.42); g.lineWidth = 1.1;
    g.beginPath(); g.moveTo(cx, cy - 195); g.lineTo(cx, cy + 195); g.stroke();
    g.restore();
    // Wave tension profile across equator
    g.strokeStyle = rgba(st.shared, 0.45); g.lineWidth = 1.3;
    g.beginPath();
    for (let x = cx - 220; x <= cx + 220; x += 3) {
      const u = (x - (cx - 220)) / 440;
      const env = Math.sin(u * Math.PI);
      const y = cy + Math.sin(u * Math.PI * 9) * 26 * env;
      if (x === cx - 220) g.moveTo(x, y); else g.lineTo(x, y);
    }
    g.stroke();
    drawConstellation(g, cx, cy, 225, 200, concepts, edges, st, seed);
    drawGlowBody(g, hx, cy, 6, st.human);
    drawGlowBody(g, ax, cy, 6, st.ai);

  } else if (stage === 'fulcrum') {
    // Calibration protractor arc
    const arcR = 165;
    g.strokeStyle = rgba(st.shared, 0.28); g.lineWidth = 1.2;
    g.beginPath(); g.arc(cx, cy - 10, arcR, Math.PI * 0.14, Math.PI * 0.86); g.stroke();
    for (let i = 0; i < tensions.length; i++) {
      const f = i / Math.max(1, tensions.length - 1);
      const ang = Math.PI * (0.18 + f * 0.64);
      const len = 8 + tensions[i] * 14;
      g.strokeStyle = rgba(i % 2 === 0 ? st.human : st.ai, 0.55); g.lineWidth = 1.2;
      g.beginPath();
      g.moveTo(cx + Math.cos(ang) * arcR, cy - 10 + Math.sin(ang) * arcR);
      g.lineTo(cx + Math.cos(ang) * (arcR + len), cy - 10 + Math.sin(ang) * (arcR + len));
      g.stroke();
    }
    // Tilted counterweight beam
    const tilt = 0.09;
    const arm = 190;
    const lx = cx - Math.cos(tilt) * arm, ly = cy - 10 - Math.sin(tilt) * arm;
    const rx = cx + Math.cos(tilt) * arm, ry = cy - 10 + Math.sin(tilt) * arm;
    g.strokeStyle = rgba(st.shared, 0.72); g.lineWidth = 2;
    g.beginPath(); g.moveTo(lx, ly); g.lineTo(rx, ry); g.stroke();
    // Fulcrum triangle
    g.strokeStyle = rgba(st.shared, 0.75); g.lineWidth = 1.5;
    g.beginPath(); g.moveTo(cx, cy - 6); g.lineTo(cx - 18, cy + 28); g.lineTo(cx + 18, cy + 28); g.closePath(); g.stroke();
    // Suspended weights
    g.strokeStyle = rgba(st.human, 0.55); g.lineWidth = 1.3;
    g.beginPath(); g.moveTo(lx, ly); g.lineTo(lx, ly + 86); g.stroke();
    g.strokeStyle = rgba(st.ai, 0.55);
    g.beginPath(); g.moveTo(rx, ry); g.lineTo(rx, ry + 104); g.stroke();

    drawConstellation(g, cx, cy - 20, 215, 195, concepts, edges, st, seed);
    drawGlowBody(g, lx, ly + 86, 6.2, st.human);
    drawGlowBody(g, rx, ry + 104, 6.2, st.ai);

  } else if (stage === 'score') {
    const x0 = 708, x1 = 1132, w = x1 - x0;
    const yH = cy - 82, yA = cy + 82;
    // Polyphonic 5-line staves
    g.strokeStyle = 'rgba(240,237,230,0.12)'; g.lineWidth = 1;
    for (const dy of [-28, -14, 0, 14, 28]) {
      g.beginPath(); g.moveTo(x0, yH + dy); g.lineTo(x1, yH + dy); g.stroke();
      g.beginPath(); g.moveTo(x0, yA + dy); g.lineTo(x1, yA + dy); g.stroke();
    }
    const nT = Math.max(8, tensions.length);
    const tx = (i) => x0 + 18 + (i / Math.max(1, nT - 1)) * (w - 36);
    // Woven concept ligature arcs between turns
    concepts.slice(0, 14).forEach((c, ci) => {
      const m = c.mentions || [];
      for (let k = 0; k < m.length - 1; k++) {
        const t1 = m[k][0], t2 = m[k + 1][0];
        if (t1 === t2 || t1 >= nT || t2 >= nT) continue;
        const xA = tx(t1), xB = tx(t2);
        const y1 = t1 % 2 === 0 ? yH : yA;
        const y2 = t2 % 2 === 0 ? yH : yA;
        g.strokeStyle = rgba(c.shared ? st.shared : (t1 % 2 === 0 ? st.human : st.ai), 0.32);
        g.lineWidth = 1.25;
        const bend = ((ci + k) % 2 ? -1 : 1) * (58 + (ci % 3) * 28);
        g.beginPath(); g.moveTo(xA, y1); g.quadraticCurveTo((xA + xB) / 2, cy + bend, xB, y2); g.stroke();
      }
    });
    // Tension stems & noteheads
    for (let i = 0; i < nT; i++) {
      const ten = tensions[i] ?? 0.4;
      const isH = i % 2 === 0;
      const x = tx(i), y = isH ? yH : yA;
      const col = isH ? st.human : st.ai;
      const stem = 24 + ten * 54;
      g.strokeStyle = rgba(col, 0.78); g.lineWidth = 2;
      g.beginPath(); g.moveTo(x, y - stem * 0.5); g.lineTo(x, y + stem * 0.5); g.stroke();
      if (ten >= 0.65) {
        g.strokeStyle = rgba(st.shared, 0.25); g.lineWidth = 1;
        g.beginPath(); g.moveTo(x - 10, yH - 42); g.lineTo(x + 10, yA + 42); g.stroke();
      }
      drawGlowBody(g, x, y, 3.2 + ten * 2.2, col);
    }

  } else if (stage === 'topo') {
    // Cartographic neatline box
    const bx = 708, by = 92, bw = 424, bh = 408;
    g.strokeStyle = 'rgba(240,237,230,0.13)'; g.lineWidth = 1;
    g.strokeRect(bx, by, bw, bh);
    for (let i = 1; i < 6; i++) {
      const gx = bx + (bw / 6) * i, gy = by + (bh / 6) * i;
      g.beginPath();
      g.moveTo(gx, by); g.lineTo(gx, by + 6); g.moveTo(gx, by + bh - 6); g.lineTo(gx, by + bh);
      g.moveTo(bx, gy); g.lineTo(bx + 6, gy); g.moveTo(bx + bw - 6, gy); g.lineTo(bx + bw, gy);
      g.stroke();
    }
    g.save();
    g.beginPath(); g.rect(bx + 1, by + 1, bw - 2, bh - 2); g.clip();
    const peaks = (concepts.length ? concepts : [
      { count: 5, shared: true }, { count: 4, speakers: ['human'] }, { count: 4, speakers: ['ai'] },
      { count: 3, shared: true }, { count: 3, speakers: ['ai'] }, { count: 2, speakers: ['human'] },
    ]).slice(0, 9);
    const topoRng = rng(seed + 313);
    const angleShift = topoRng() * Math.PI * 2;
    peaks.forEach((c, ci) => {
      const ang = (ci / peaks.length) * Math.PI * 2 + angleShift + (topoRng() - 0.5) * 0.42;
      const dist = ci === 0 ? (0.08 + topoRng() * 0.14) : (0.28 + (ci % 3) * 0.13 + topoRng() * 0.09);
      const px = cx + Math.cos(ang) * bw * dist * 0.84;
      const py = cy + Math.sin(ang) * bh * dist * 0.80;
      const col = c.shared ? st.shared : (c.speakers && c.speakers[0] === 'human' ? st.human : st.ai);
      const rings = Math.min(7, 3 + Math.round(Math.sqrt(c.count || 2)));
      const phase = topoRng() * Math.PI * 2;
      for (let k = 1; k <= rings; k++) {
        g.strokeStyle = rgba(col, Math.max(0.12, 0.56 - k * 0.065));
        g.lineWidth = k === 1 ? 1.5 : 1.05;
        g.beginPath();
        for (let a = 0; a <= 64; a++) {
          const th = (a / 64) * Math.PI * 2;
          const wob = 1 + 0.14 * Math.sin(th * 3 + phase) + 0.08 * Math.cos(th * 2 - phase * 0.7);
          const x = px + Math.cos(th) * k * 19 * wob * 1.18;
          const y = py + Math.sin(th) * k * 19 * wob * 0.84;
          if (a === 0) g.moveTo(x, y); else g.lineTo(x, y);
        }
        g.closePath(); g.stroke();
      }
      drawGlowBody(g, px, py, c.shared ? 3.8 : 2.8, col);
    });
    g.restore();

  } else if (stage === 'arch') {
    const x0 = 708, x1 = 1132, w = x1 - x0;
    const nT = Math.max(8, tensions.length);
    const gap = 8;
    const colW = Math.max(8, (w - gap * (nT - 1)) / nT);
    // Horizon datum
    g.strokeStyle = rgba(st.shared, 0.5); g.lineWidth = 1.4;
    g.beginPath(); g.moveTo(x0 - 12, cy); g.lineTo(x1 + 12, cy); g.stroke();
    // Subtle elevation gridlines
    g.strokeStyle = 'rgba(240,237,230,0.06)'; g.lineWidth = 1;
    for (const dy of [-140, -70, 70, 140]) {
      g.beginPath(); g.moveTo(x0, cy + dy); g.lineTo(x1, cy + dy); g.stroke();
    }
    const durations = data.durations || [];
    const maxD = Math.max(15, ...durations);
    for (let i = 0; i < nT; i++) {
      const ten = tensions[i] ?? 0.4;
      const isH = i % 2 === 0;
      const x = x0 + i * (colW + gap);
      const col = isH ? st.human : st.ai;
      const dScale = durations[i] ? Math.sqrt(durations[i] / maxD) : (0.55 + (i % 3) * 0.15);
      const h = (48 + dScale * 110) * (0.68 + ten * 0.52);
      const gr = g.createLinearGradient(0, isH ? cy - h : cy, 0, isH ? cy : cy + h);
      gr.addColorStop(0, rgba(col, isH ? 0.82 : 0.22));
      gr.addColorStop(1, rgba(col, isH ? 0.22 : 0.82));
      g.fillStyle = gr;
      g.fillRect(x, isH ? cy - h : cy, colW, h);
      g.fillStyle = rgba(col, 0.95);
      g.fillRect(x, isH ? cy - h : cy + h - 2.5, colW, 2.5);
    }
    // Cantilevered concept bridges
    concepts.slice(0, 6).forEach((c, ci) => {
      const m = c.mentions || [];
      if (m.length < 2) return;
      const t1 = Math.min(nT - 1, m[0][0]), t2 = Math.min(nT - 1, m[m.length - 1][0]);
      if (t1 === t2) return;
      const xa = x0 + t1 * (colW + gap) + colW / 2;
      const xb = x0 + t2 * (colW + gap) + colW / 2;
      const yB = cy + (ci % 2 === 0 ? -1 : 1) * (155 + (ci % 3) * 16);
      g.strokeStyle = rgba(st.shared, 0.34); g.lineWidth = 1.1;
      g.beginPath(); g.moveTo(xa, cy); g.lineTo(xa, yB); g.lineTo(xb, yB); g.lineTo(xb, cy); g.stroke();
    });

  } else {
    // Celestial Orbit (default + homepage)
    g.strokeStyle = rgba(st.shared, 0.14); g.lineWidth = 1;
    for (const mult of [0.48, 0.86, 1.24]) {
      g.beginPath(); g.ellipse(cx, cy, 155 * mult, 155 * mult * 0.44, -0.18, 0, Math.PI * 2); g.stroke();
    }
    // Barycenter brass reticle
    g.strokeStyle = rgba(st.shared, 0.34); g.lineWidth = 1;
    g.beginPath();
    g.moveTo(cx - 22, cy); g.lineTo(cx + 22, cy);
    g.moveTo(cx, cy - 22); g.lineTo(cx, cy + 22);
    g.stroke();
    g.beginPath(); g.arc(cx, cy, 4.5, 0, Math.PI * 2); g.stroke();

    // Orbital precession rosette traces driven by episode tensions
    for (const [sgn, col, scale] of [[1, st.human, 1.0], [-1, st.ai, 0.88]]) {
      g.beginPath();
      const steps = 220;
      for (let i = 0; i <= steps; i++) {
        const f = i / steps;
        const pos = f * (tensions.length - 1);
        const i0 = Math.floor(pos), i1 = Math.min(tensions.length - 1, i0 + 1);
        const ten = tensions[i0] + (tensions[i1] - tensions[i0]) * (pos - i0);
        const th = f * Math.PI * 5.2 - 0.5;
        const rad = (76 + ten * 92) * scale;
        const rx = Math.cos(th) * rad, ry = Math.sin(th) * rad * 0.46;
        const x = cx + sgn * (rx * Math.cos(-0.18) - ry * Math.sin(-0.18));
        const y = cy + sgn * (rx * Math.sin(-0.18) + ry * Math.cos(-0.18));
        if (i === 0) g.moveTo(x, y); else g.lineTo(x, y);
      }
      g.strokeStyle = rgba(col, 0.38); g.lineWidth = 1.35; g.stroke();
    }
    drawConstellation(g, cx, cy, 222, 206, concepts, edges, st, seed);
    drawGlowBody(g, cx - 122, cy - 42, 6.2, st.human);
    drawGlowBody(g, cx + 114, cy + 48, 5.8, st.ai);
  }
}

window.renderCard = function renderCard(data) {
  const st = STAGES[data.stage] || STAGES.orbit;
  document.documentElement.style.background = st.void;
  document.body.style.background = st.void;
  document.getElementById('dot-h').style.background = \`rgb(\${st.human.join(',')})\`;
  document.getElementById('dot-h').style.boxShadow = \`0 0 12px \${rgba(st.human, 0.65)}\`;
  document.getElementById('dot-a').style.background = \`rgb(\${st.ai.join(',')})\`;
  document.getElementById('dot-a').style.boxShadow = \`0 0 12px \${rgba(st.ai, 0.65)}\`;
  document.getElementById('brand').textContent = data.series || 'The Dialogues';

  const titleEl = document.getElementById('title');
  titleEl.textContent = data.title;
  titleEl.className = 'title' + (data.title.length > 42 ? ' sm' : data.title.length > 30 ? ' md' : '');
  document.getElementById('summary').textContent = data.summary || '';

  const left = document.getElementById('foot-left');
  left.innerHTML = (data.metaParts || []).map((part, idx) =>
    (idx > 0 ? '<span class="sep">·</span>' : '') +
    \`<span class="\${idx === 0 ? 'strong' : ''}">\${String(part).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]))}</span>\`
  ).join('');
  document.getElementById('foot-right').textContent = data.domain || 'the-dialogues.com';

  const cv = document.getElementById('stage');
  const g = cv.getContext('2d');
  g.save();
  g.setTransform(2, 0, 0, 2, 0, 0);
  g.clearRect(0, 0, 1200, 630);
  drawStageArtwork(g, 1200, 630, data, st);
  g.restore();
};
</script>
</body>
</html>`;
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const indexPath = join(SITE, 'episodes', 'index.json');
  const index = JSON.parse(readFileSync(indexPath, 'utf8'));
  const episodes = index.episodes || [];
  const cnamePath = join(SITE, 'CNAME');
  const domain = existsSync(cnamePath) ? readFileSync(cnamePath, 'utf8').trim() : 'the-dialogues.com';

  const targets = opts.slug
    ? episodes.filter((e) => e.slug === opts.slug)
    : episodes;
  if (opts.slug && targets.length === 0) {
    throw new Error(`Unknown episode slug: ${opts.slug}`);
  }

  const html = buildRendererHtml();
  const server = createServer((req, res) => {
    res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' });
    res.end(html);
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const url = `http://127.0.0.1:${server.address().port}/`;

  const { page, close } = await launch({ width: WIDTH, height: HEIGHT });
  try {
    await page.send('Page.enable');
    await page.send('Runtime.enable');
    await page.send('Emulation.setDeviceMetricsOverride', {
      width: WIDTH,
      height: HEIGHT,
      deviceScaleFactor: 1,
      mobile: false,
    });

    const loaded = new Promise((r) => page.on('Page.loadEventFired', r));
    await page.send('Page.navigate', { url });
    await loaded;
    await page.eval(`Promise.all([
      document.fonts.load('500 54px "Schibsted Grotesk"'),
      document.fonts.load('400 22px "Source Serif 4"'),
    ]).then(() => document.fonts.ready)`);

    let count = 0;

    // 1. Homepage OG image (site/og.png)
    const homeData = {
      slug: 'home',
      series: 'The Dialogues',
      stage: 'orbit',
      title: 'Two voices, one question',
      summary: 'Philosophical dialogues between a human and an AI, performed as sound and light.',
      metaParts: [`${episodes.length} dialogues`, 'Listen & read'],
      domain,
      tensions: episodes[0]?.tensions || [0.25, 0.4, 0.65, 0.72, 0.48, 0.22],
      concepts: [
        { count: 6, shared: true }, { count: 4, speakers: ['human'] }, { count: 5, speakers: ['ai'] },
        { count: 4, shared: true }, { count: 3, speakers: ['human'] }, { count: 4, speakers: ['ai'] },
        { count: 5, shared: true }, { count: 3, speakers: ['ai'] }, { count: 2, speakers: ['human'] },
      ],
      edges: [[0, 1, 'seq'], [1, 2, 'bridge'], [2, 3, 'seq'], [3, 4, 'contrast'], [4, 5, 'seq'], [5, 6, 'bridge'], [6, 7, 'seq'], [7, 8, 'seq'], [0, 6, 'bridge']],
    };
    await page.eval(`window.renderCard(${JSON.stringify(homeData)})`);
    const homeShot = await page.send('Page.captureScreenshot', { format: 'png' });
    writeFileSync(join(SITE, 'og.png'), Buffer.from(homeShot.data, 'base64'));
    count++;

    // 2. Per-dialogue OG images (site/<slug>/og.png)
    for (const ep of targets) {
      const epJsonPath = join(SITE, 'episodes', ep.slug, 'episode.json');
      const full = existsSync(epJsonPath) ? JSON.parse(readFileSync(epJsonPath, 'utf8')) : null;
      const mins = Math.max(1, Math.round((ep.audioDuration || 0) / 60));
      const human = ep.speakers?.human || 'Human';
      const ai = ep.speakers?.ai || 'AI';
      const cardData = {
        slug: ep.slug,
        series: ep.series || 'The Dialogues',
        stage: ep.stage || 'orbit',
        title: ep.title,
        summary: ep.summary,
        metaParts: [`Dialogue ${roman(ep.number)}`, `${human} & ${ai}`, `${mins} min`],
        domain,
        tensions: ep.tensions || (full?.turns || []).map((t) => t.tension),
        durations: (full?.turns || []).map((t) => t.duration),
        concepts: (full?.concepts || []).map((c) => ({
          count: c.count,
          shared: !!c.shared,
          speakers: c.speakers || [],
          mentions: c.mentions || [],
        })),
        edges: full?.edges || [],
      };
      await page.eval(`window.renderCard(${JSON.stringify(cardData)})`);
      const shot = await page.send('Page.captureScreenshot', { format: 'png' });
      const destDir = join(SITE, ep.slug);
      mkdirSync(destDir, { recursive: true });
      writeFileSync(join(destDir, 'og.png'), Buffer.from(shot.data, 'base64'));
      count++;
    }

    console.log(`Generated ${count} OG share card(s) (1200×630 PNG).`);
  } finally {
    await close();
    await new Promise((r) => server.close(r));
  }
}

main().catch((err) => {
  console.error(`og: ${err.stack || err}`);
  process.exit(1);
});
