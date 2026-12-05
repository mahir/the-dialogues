#!/usr/bin/env node
// Render a dialogue to an MP4, exactly as the player shows and sounds.
//
//   node tools/video.mjs                                  newest dialogue, 1920×1080
//   node tools/video.mjs purpose-of-life --format portrait          1080×1920 for phones
//   node tools/video.mjs --from 14 --to 18                an excerpt: turns 14 to 18
//   node tools/video.mjs --from 22a --to 22b --format square
//
// Headless Chrome loads the player in a render mode where time is virtual: each frame is
// drawn, screenshotted and piped to ffmpeg, and the soundtrack (voices and score) is built
// on an offline audio context along the way and rendered in one pass at the end.
// Needs Chrome (or set CHROME_PATH), ffmpeg, Node 22+, and a network connection for the fonts.

import { spawn } from 'node:child_process';
import { mkdtempSync, mkdirSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { launch } from './lib/chrome.mjs';
import { serve } from './lib/serve.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = join(ROOT, 'site');
const FORMATS = {
  landscape: { width: 1280, height: 720, scale: 1.5 },   // 1920×1080
  portrait: { width: 432, height: 768, scale: 2.5 },     // 1080×1920, the phone layout
  square: { width: 720, height: 720, scale: 1.5 },       // 1080×1080
};

function usage(msg) {
  if (msg) console.error(`video: ${msg}\n`);
  console.error(`usage: node tools/video.mjs [slug] [--format landscape|portrait|square] [--from REF] [--to REF]
                           [--fps 30] [--crf 17] [--intro SECONDS] [--outro SECONDS] [--out FILE]

REF is a turn (14), a paragraph (14b), or a time (3:05 or 185). An excerpt that starts at the
first turn of a movement opens on that movement's title card. Without --to it runs to the end
and holds on the afterimage.`);
  process.exit(msg ? 2 : 0);
}

function parseArgs(argv) {
  const o = { format: 'landscape', fps: 30, crf: 17 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const val = () => { if (i + 1 >= argv.length) usage(`${a} needs a value`); return argv[++i]; };
    if (a === '-h' || a === '--help') usage();
    else if (a === '--format') o.format = val();
    else if (a === '--from') o.from = val();
    else if (a === '--to') o.to = val();
    else if (a === '--fps') o.fps = Number(val());
    else if (a === '--crf') o.crf = Number(val());
    else if (a === '--intro') o.intro = Number(val());
    else if (a === '--outro') o.outro = Number(val());
    else if (a === '--out') o.out = val();
    else if (a.startsWith('-')) usage(`unknown option ${a}`);
    else if (!o.slug) o.slug = a;
    else usage(`unexpected argument ${a}`);
  }
  if (!FORMATS[o.format]) usage(`--format must be one of ${Object.keys(FORMATS).join(', ')}`);
  if (!(o.fps >= 12 && o.fps <= 60)) usage('--fps must be between 12 and 60');
  return o;
}

function run(cmd, args, opts = {}) {
  return new Promise((res, rej) => {
    const p = spawn(cmd, args, { stdio: ['ignore', 'pipe', 'pipe'], ...opts });
    let out = '', err = '';
    p.stdout.on('data', (d) => { out += d; }); p.stderr.on('data', (d) => { err += d; });
    p.on('error', rej);
    p.on('exit', (code) => (code === 0 ? res(out) : rej(new Error(`${cmd} failed (${code}): ${err.slice(-1500)}`))));
  });
}

const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
const stamp = (s) => { const ms = Math.round(s * 1000); return `${String(Math.floor(ms / 3600000)).padStart(2, '0')}:${String(Math.floor(ms / 60000) % 60).padStart(2, '0')}:${String(Math.floor(ms / 1000) % 60).padStart(2, '0')},${String(ms % 1000).padStart(3, '0')}`; };

async function main() {
  const o = parseArgs(process.argv.slice(2));
  const index = JSON.parse(readFileSync(join(SITE, 'episodes', 'index.json'), 'utf8'));
  const slug = o.slug || index.episodes[0]?.slug;
  if (!index.episodes.some((e) => e.slug === slug)) usage(`no built dialogue called "${slug}" (have: ${index.episodes.map((e) => e.slug).join(', ')})`);
  const part = o.from || o.to ? `-${o.from || 'start'}-${o.to || 'end'}`.replace(/[^\w-]/g, '') : '';
  const out = resolve(o.out || join(ROOT, 'videos', `${slug}${part}-${o.format}.mp4`));
  mkdirSync(dirname(out), { recursive: true });

  const tmp = mkdtempSync(join(tmpdir(), 'the-dialogues-video-'));
  const videoOnly = join(tmp, 'video.mp4'), wav = join(tmp, 'audio.wav');
  const server = await serve(SITE, { onUpload: async (name, buf) => { if (name !== 'audio.wav') throw new Error('unexpected upload'); writeFileSync(wav, buf); } });
  const f = FORMATS[o.format];
  const chrome = await launch({ width: f.width, height: f.height });
  const stop = async () => { await chrome.close(); await server.close(); rmSync(tmp, { recursive: true, force: true }); };
  process.on('SIGINT', () => { stop().finally(() => process.exit(130)); });

  try {
    const { page } = chrome;
    await page.send('Page.enable');
    await page.send('Emulation.setDeviceMetricsOverride', { width: f.width, height: f.height, deviceScaleFactor: f.scale, mobile: false });
    const opts = { fps: o.fps, from: o.from ?? null, to: o.to ?? null };
    if (o.intro != null) opts.intro = o.intro;
    if (o.outro != null) opts.outro = o.outro;
    await page.send('Page.addScriptToEvaluateOnNewDocument', { source: `window.__RENDER = ${JSON.stringify(opts)};` });
    const loaded = new Promise((r) => page.on('Page.loadEventFired', r));
    await page.send('Page.navigate', { url: `${server.url}#${slug}` });
    await loaded;
    await page.eval(`new Promise((ok, no) => { let n = 0; const t = setInterval(() => { if (window.__bary?.render) { clearInterval(t); ok(); } else if (++n > 200) { clearInterval(t); no(new Error('the player did not start')); } }, 50); })`);
    const info = await page.eval('window.__bary.render.setup()');
    const W = Math.round(f.width * f.scale), H = Math.round(f.height * f.scale);
    console.error(`${slug}: ${clock(info.from)}–${clock(info.to)} of the dialogue, ${clock(info.duration)} of video, ${info.frames} frames at ${W}×${H}`);

    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(o.fps), '-c:v', 'mjpeg', '-i', '-',
      '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', String(o.crf), '-tune', 'film',
      '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
      '-r', String(o.fps), '-movflags', '+faststart', videoOnly], { stdio: ['pipe', 'ignore', 'pipe'] });
    let ffErr = '';
    ff.stderr.on('data', (d) => { ffErr += d; });
    const ffDone = new Promise((res, rej) => ff.on('exit', (code) => (code === 0 ? res() : rej(new Error(`ffmpeg failed: ${ffErr.slice(-1500)}`)))));

    const t0 = Date.now();
    let lastLog = 0;
    for (let i = 0; i < info.frames; i++) {
      await page.eval(`window.__bary.render.frame(${i})`);
      const { data } = await page.send('Page.captureScreenshot', { format: 'jpeg', quality: 95, optimizeForSpeed: true });
      if (!ff.stdin.write(Buffer.from(data, 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
      const now = Date.now();
      if (now - lastLog > 5000 || i === info.frames - 1) {
        lastLog = now;
        const done = (i + 1) / info.frames, left = ((now - t0) / done - (now - t0)) / 1000;
        console.error(`  frame ${i + 1}/${info.frames} (${Math.round(done * 100)}%)${i + 1 < info.frames ? `, about ${clock(left)} left` : ''}`);
      }
    }
    ff.stdin.end();
    await ffDone;

    console.error('  rendering the soundtrack…');
    const a = await page.eval(`window.__bary.render.finish('/__upload/audio.wav')`);
    if (!existsSync(wav)) throw new Error('the soundtrack never arrived');
    if (a.peak < 0.01) throw new Error('the soundtrack is silent');
    await run('ffmpeg', ['-y', '-loglevel', 'error', '-i', videoOnly, '-i', wav, '-map', '0:v', '-map', '1:a',
      '-c:v', 'copy', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
      '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out]);

    const srt = (await page.eval('window.__bary.render.cues()')).map((c, k) => `${k + 1}\n${stamp(c.start)} --> ${stamp(c.end)}\n${c.text}\n`).join('\n');
    writeFileSync(out.replace(/\.mp4$/i, '') + '.srt', srt);

    // The two streams were made separately; say so if their lengths disagree.
    const probe = JSON.parse(await run('ffprobe', ['-v', 'error', '-show_entries', 'stream=codec_type,duration', '-of', 'json', out]));
    const dur = Object.fromEntries(probe.streams.map((s) => [s.codec_type, Number(s.duration)]));
    const gap = Math.abs(dur.video - dur.audio);
    console.error(`→ ${relative(process.cwd(), out)} (+ .srt captions)  ${clock(dur.video)}, video ${dur.video.toFixed(2)} s, audio ${dur.audio.toFixed(2)} s, peak ${(20 * Math.log10(a.peak)).toFixed(1)} dBFS, ${((Date.now() - t0) / 60000).toFixed(1)} min`);
    if (gap > 1.5 / o.fps + 0.03) console.error(`  ! video and audio lengths differ by ${gap.toFixed(3)} s`);
  } finally {
    await stop();
  }
}

main().catch((e) => { console.error(`video: ${e.message}`); process.exit(1); });
