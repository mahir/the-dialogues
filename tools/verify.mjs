#!/usr/bin/env node
/**
 * Automated verification gate for The Dialogues.
 *
 * Checks static site & episode integrity (JSON, audio files, CNAME, pairWith links)
 * and runs headless Chrome smoke checks across desktop/mobile and dark/light themes.
 *
 * Usage:
 *   node tools/verify.mjs
 *   node tools/verify.mjs --slug would-you-want-to-live-forever
 *   node tools/verify.mjs --screenshots .cache/verify-shots
 *   node tools/verify.mjs --no-browser
 */
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { launch } from './lib/chrome.mjs';
import { serve } from './lib/serve.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = join(ROOT, 'site');
const VALID_STAGES = new Set(['orbit', 'waves', 'prism', 'fulcrum', 'score', 'topo', 'arch']);

function parseArgs(argv) {
  const opts = { slug: null, screenshots: null, browser: true };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--slug' && argv[i + 1]) opts.slug = argv[++i];
    else if (a === '--screenshots' && argv[i + 1]) opts.screenshots = resolve(argv[++i]);
    else if (a === '--no-browser') opts.browser = false;
  }
  return opts;
}

function checkHtmlHeadClean(html, label, errors) {
  const titleMatch = html.match(/<title>([\s\S]*?)<\/title>/i);
  if (!titleMatch || !titleMatch[1].trim()) {
    errors.push(`${label} is missing a non-empty <title>`);
  } else if (titleMatch[1].includes('<!--') || titleMatch[1].includes('-->')) {
    errors.push(`${label} has literal HTML comment markers inside <title>: ${titleMatch[1]}`);
  }
  const descMatch = html.match(/<meta\s+name="description"\s+content="([^"]*)"/i);
  if (!descMatch || !descMatch[1].trim()) {
    errors.push(`${label} is missing a non-empty <meta name="description">`);
  } else if (descMatch[1].includes('<!--') || descMatch[1].includes('-->')) {
    errors.push(`${label} has literal HTML comment markers inside <meta name="description">`);
  }
}

function checkStatic(errors, warnings) {
  const cnamePath = join(SITE, 'CNAME');
  if (!existsSync(cnamePath)) errors.push('Missing site/CNAME');
  else if (readFileSync(cnamePath, 'utf8').trim() !== 'the-dialogues.com') {
    errors.push(`Unexpected site/CNAME content: ${readFileSync(cnamePath, 'utf8').trim()}`);
  }

  const indexHtmlPath = join(SITE, 'index.html');
  let indexHtml = '';
  if (!existsSync(indexHtmlPath)) {
    errors.push('Missing site/index.html');
  } else {
    indexHtml = readFileSync(indexHtmlPath, 'utf8');
    if (!indexHtml.includes('<!-- artifact:start -->')) {
      errors.push('site/index.html is missing <!-- artifact:start --> marker needed by export_artifact.py');
    }
    if (!indexHtml.includes('rel="canonical"')) {
      errors.push('site/index.html is missing canonical link');
    }
    if (!indexHtml.includes('property="og:image"')) {
      errors.push('site/index.html is missing og:image metadata');
    }
    if (!indexHtml.includes('application/ld+json') || !indexHtml.includes('CreativeWorkSeries')) {
      errors.push('site/index.html is missing JSON-LD WebSite/CreativeWorkSeries metadata');
    }
    if (indexHtml.includes('Loading…')) {
      errors.push('site/index.html still contains "Loading…" placeholder (run python3 tools/permalinks.py)');
    }
    if (!indexHtml.includes('href="/feed.xml"') || !indexHtml.includes('href="/llms.txt"')) {
      errors.push('site/index.html is missing alternate links for /feed.xml or /llms.txt');
    }
    checkHtmlHeadClean(indexHtml, 'site/index.html', errors);
  }

  const robotsPath = join(SITE, 'robots.txt');
  if (!existsSync(robotsPath)) {
    errors.push('Missing site/robots.txt (run python3 tools/seo.py)');
  } else {
    const robots = readFileSync(robotsPath, 'utf8');
    if (!robots.includes('Sitemap: https://the-dialogues.com/sitemap.xml')) {
      errors.push('site/robots.txt is missing Sitemap directive');
    }
  }

  const sitemapPath = join(SITE, 'sitemap.xml');
  let sitemapXml = '';
  if (!existsSync(sitemapPath)) {
    errors.push('Missing site/sitemap.xml (run python3 tools/seo.py)');
  } else {
    sitemapXml = readFileSync(sitemapPath, 'utf8');
    if (!sitemapXml.includes('<urlset') || !sitemapXml.includes('<loc>https://the-dialogues.com/</loc>')) {
      errors.push('site/sitemap.xml is missing <urlset> or homepage <loc>');
    }
  }

  const llmsPath = join(SITE, 'llms.txt');
  let llmsTxt = '';
  if (!existsSync(llmsPath)) {
    errors.push('Missing site/llms.txt (run python3 tools/seo.py)');
  } else {
    llmsTxt = readFileSync(llmsPath, 'utf8');
    if (!llmsTxt.includes('llms-full.txt') || !llmsTxt.includes('feed.xml')) {
      errors.push('site/llms.txt is missing references to llms-full.txt or feed.xml');
    }
  }

  const llmsFullPath = join(SITE, 'llms-full.txt');
  if (!existsSync(llmsFullPath)) {
    errors.push('Missing site/llms-full.txt (run python3 tools/seo.py)');
  } else if (statSync(llmsFullPath).size < 4096) {
    errors.push('site/llms-full.txt is suspiciously small (<4KB)');
  }

  const feedPath = join(SITE, 'feed.xml');
  let feedXml = '';
  if (!existsSync(feedPath)) {
    errors.push('Missing site/feed.xml (run python3 tools/seo.py)');
  } else {
    feedXml = readFileSync(feedPath, 'utf8');
    if (!feedXml.includes('<rss') || !feedXml.includes('<channel>')) {
      errors.push('site/feed.xml is missing <rss>/<channel> structure');
    }
  }

  const notFoundPath = join(SITE, '404.html');
  let notFoundHtml = '';
  if (!existsSync(notFoundPath)) {
    errors.push('Missing site/404.html (run python3 tools/seo.py)');
  } else {
    notFoundHtml = readFileSync(notFoundPath, 'utf8');
    if (!notFoundHtml.includes('href="/"')) {
      errors.push('site/404.html is missing link back to homepage');
    }
  }

  const homeOgPath = join(SITE, 'og.png');
  if (!existsSync(homeOgPath)) {
    errors.push('Missing homepage OG image site/og.png (run node tools/og.mjs)');
  } else if (statSync(homeOgPath).size < 4096) {
    errors.push('Homepage OG image site/og.png is suspiciously small (<4KB)');
  }

  const indexJsonPath = join(SITE, 'episodes', 'index.json');
  if (!existsSync(indexJsonPath)) {
    errors.push('Missing site/episodes/index.json');
    return [];
  }

  let indexData;
  try {
    indexData = JSON.parse(readFileSync(indexJsonPath, 'utf8'));
  } catch (e) {
    errors.push(`Invalid JSON in site/episodes/index.json: ${e.message}`);
    return [];
  }

  const episodes = indexData.episodes || [];
  if (!Array.isArray(episodes) || episodes.length === 0) {
    errors.push('site/episodes/index.json has no episodes');
    return [];
  }

  const slugs = new Set();
  const numbers = new Set();
  for (const ep of episodes) {
    if (!ep.slug) { errors.push('Episode entry missing slug'); continue; }
    if (slugs.has(ep.slug)) errors.push(`Duplicate slug in index.json: ${ep.slug}`);
    slugs.add(ep.slug);

    if (typeof ep.number === 'number') {
      if (numbers.has(ep.number)) errors.push(`Duplicate episode number in index.json: ${ep.number}`);
      numbers.add(ep.number);
    }

    if (ep.stage && !VALID_STAGES.has(ep.stage)) {
      errors.push(`Invalid stage "${ep.stage}" on episode ${ep.slug}`);
    }

    const epDir = join(SITE, 'episodes', ep.slug);
    const epJsonPath = join(epDir, 'episode.json');
    if (!existsSync(epJsonPath)) {
      errors.push(`Missing episode.json for ${ep.slug}`);
      continue;
    }

    const permalinkPath = join(SITE, ep.slug, 'index.html');
    if (!existsSync(permalinkPath)) {
      errors.push(`Missing permalink page site/${ep.slug}/index.html (run python3 tools/permalinks.py)`);
    } else {
      const phtml = readFileSync(permalinkPath, 'utf8');
      if (phtml.includes('location.replace')) {
        errors.push(`Permalink page site/${ep.slug}/index.html still contains a JS location.replace redirect`);
      }
      if (!phtml.includes("window.__ROOT='../'")) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing window.__ROOT='../' bootstrap`);
      }
      if (!phtml.includes(`https://the-dialogues.com/${ep.slug}/`)) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing canonical URL`);
      }
      if (!phtml.includes('property="og:title"')) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing og:title metadata`);
      }
      if (!phtml.includes(`https://the-dialogues.com/${ep.slug}/og.png`)) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing og:image metadata`);
      }
      if (!phtml.includes(`href="/${ep.slug}/index.md"`)) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing Markdown alternate link`);
      }
      if (!phtml.includes('class="tsec"') || !phtml.includes('class="t-related"')) {
        errors.push(`Permalink page site/${ep.slug}/index.html missing pre-rendered transcript or related dialogues`);
      }
      checkHtmlHeadClean(phtml, `site/${ep.slug}/index.html`, errors);
    }

    const mdPath = join(SITE, ep.slug, 'index.md');
    if (!existsSync(mdPath)) {
      errors.push(`Missing Markdown mirror site/${ep.slug}/index.md (run python3 tools/seo.py)`);
    } else if (statSync(mdPath).size < 512) {
      errors.push(`Markdown mirror site/${ep.slug}/index.md is suspiciously small (<512B)`);
    }

    if (indexHtml && !indexHtml.includes(`href="/${ep.slug}/"`)) {
      errors.push(`site/index.html is missing static archive link for ${ep.slug}`);
    }

    if (sitemapXml && !sitemapXml.includes(`<loc>https://the-dialogues.com/${ep.slug}/</loc>`)) {
      errors.push(`site/sitemap.xml is missing URL for ${ep.slug}`);
    }

    if (llmsTxt && !llmsTxt.includes(`/${ep.slug}/index.md`)) {
      errors.push(`site/llms.txt is missing Markdown link for ${ep.slug}`);
    }

    if (feedXml && !feedXml.includes(`<link>https://the-dialogues.com/${ep.slug}/</link>`)) {
      errors.push(`site/feed.xml is missing item for ${ep.slug}`);
    }

    if (notFoundHtml && !notFoundHtml.includes(`href="/${ep.slug}/"`)) {
      errors.push(`site/404.html is missing link for ${ep.slug}`);
    }

    const ogImgPath = join(SITE, ep.slug, 'og.png');
    if (!existsSync(ogImgPath)) {
      errors.push(`Missing OG image site/${ep.slug}/og.png (run node tools/og.mjs)`);
    } else if (statSync(ogImgPath).size < 4096) {
      errors.push(`OG image site/${ep.slug}/og.png is suspiciously small (<4KB)`);
    }

    let epData;
    try {
      epData = JSON.parse(readFileSync(epJsonPath, 'utf8'));
    } catch (e) {
      errors.push(`Invalid JSON in ${ep.slug}/episode.json: ${e.message}`);
      continue;
    }

    if (!epData.title || !Array.isArray(epData.turns) || epData.turns.length === 0) {
      errors.push(`Episode ${ep.slug} missing title or turns`);
      continue;
    }

    for (const turn of epData.turns) {
      if (!turn.audio) {
        errors.push(`Episode ${ep.slug} turn ${turn.n} missing audio path`);
        continue;
      }
      const mp3 = join(epDir, turn.audio);
      if (!existsSync(mp3)) {
        errors.push(`Missing audio file for ${ep.slug}: ${turn.audio}`);
      } else if (statSync(mp3).size < 1024) {
        errors.push(`Audio file suspiciously small (<1KB) for ${ep.slug}: ${turn.audio}`);
      }
    }
  }

  for (const ep of episodes) {
    if (ep.pairWith && !slugs.has(ep.pairWith)) {
      warnings.push(`Episode ${ep.slug} has pairWith="${ep.pairWith}" which is not in index.json`);
    }
  }

  return episodes;
}

async function wait(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function runViewportCheck({ baseUrl, slug, width, height, theme, screenshotPath, errors }) {
  const { page, close } = await launch({ width, height });
  const localOrigin = new URL(baseUrl).origin;
  const pageErrors = [];

  try {
    await page.send('Page.enable');
    await page.send('Runtime.enable');
    await page.send('Network.enable');
    await page.send('Emulation.setDeviceMetricsOverride', {
      width,
      height,
      deviceScaleFactor: 2,
      mobile: width < 500,
    });

    page.on('Runtime.exceptionThrown', (ev) => {
      const desc = ev.exceptionDetails?.exception?.description || ev.exceptionDetails?.text || 'Uncaught exception';
      pageErrors.push(`JS exception (${width}x${height} ${theme}): ${desc}`);
    });
    page.on('Runtime.consoleAPICalled', (ev) => {
      if (ev.type === 'error') {
        const msg = (ev.args || []).map((a) => a.value ?? a.description ?? '').join(' ');
        pageErrors.push(`Console error (${width}x${height} ${theme}): ${msg}`);
      }
    });
    page.on('Network.responseReceived', (ev) => {
      if (ev.response?.url?.startsWith(localOrigin) && ev.response.status >= 400) {
        pageErrors.push(`HTTP ${ev.response.status} on ${ev.response.url} (${width}x${height} ${theme})`);
      }
    });

    const targetUrl = slug ? `${baseUrl}${slug}/` : baseUrl;
    const loaded = new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error(`Page load timed out after 15s (${width}x${height} ${theme})`)), 15000);
      page.on('Page.loadEventFired', () => { clearTimeout(timer); resolve(); });
    });
    await page.send('Page.navigate', { url: targetUrl });
    await loaded;
    await page.eval(`new Promise((resolve, reject) => {
      let n = 0;
      const t = setInterval(() => {
        if (window.__bary?.S?.ep && window.__bary?.setTheme) { clearInterval(t); resolve(); }
        else if (++n > 200) { clearInterval(t); reject(new Error('Player did not initialize within 10s')); }
      }, 50);
    })`);
    await wait(600);

    if (theme === 'light' || theme === 'dark') {
      await page.eval(`window.__bary.setTheme(${JSON.stringify(theme)}, false);`);
      await wait(450);
    }

    const metrics = await page.eval(`(() => {
      const canvas = document.querySelector('canvas');
      const title = document.title;
      const metaDesc = document.querySelector('meta[name="description"]')?.getAttribute('content') || '';
      const bodyTextLen = (document.body?.innerText || '').trim().length;
      const overflowX = document.documentElement.scrollWidth - window.innerWidth;
      return {
        title,
        metaDesc,
        pathname: location.pathname,
        loadedSlug: window.__bary?.S?.slug || null,
        theme: document.documentElement.dataset.theme || null,
        stateTheme: window.__bary?.S?.theme || null,
        hasCanvas: !!canvas,
        canvasW: canvas ? canvas.width : 0,
        canvasH: canvas ? canvas.height : 0,
        bodyTextLen,
        overflowX,
      };
    })()`);

    if ((theme === 'light' || theme === 'dark') && (metrics.theme !== theme || metrics.stateTheme !== theme)) {
      pageErrors.push(`Expected theme "${theme}", got dataset.theme="${metrics.theme}" state="${metrics.stateTheme}" (${width}x${height} ${theme})`);
    }

    if (!metrics.title || metrics.title.includes('<!--') || metrics.title.includes('-->')) {
      pageErrors.push(`Invalid document.title "${metrics.title}" (${width}x${height} ${theme})`);
    }
    if (!metrics.metaDesc || metrics.metaDesc.includes('<!--') || metrics.metaDesc.includes('-->')) {
      pageErrors.push(`Invalid meta description "${metrics.metaDesc}" (${width}x${height} ${theme})`);
    }

    if (slug && metrics.loadedSlug !== slug) {
      pageErrors.push(`Expected permalink /${slug}/ to load slug "${slug}", got "${metrics.loadedSlug}" (${width}x${height} ${theme})`);
    }
    if (slug && metrics.pathname !== `/${slug}/`) {
      pageErrors.push(`Expected clean permalink pathname "/${slug}/", got "${metrics.pathname}" (${width}x${height} ${theme})`);
    }

    if (!metrics.hasCanvas || metrics.canvasW === 0 || metrics.canvasH === 0) {
      pageErrors.push(`Canvas failed to initialize (${width}x${height} ${theme})`);
    }
    if (metrics.bodyTextLen < 10) {
      pageErrors.push(`Page rendered almost no visible text (${width}x${height} ${theme})`);
    }
    if (metrics.overflowX > 2) {
      pageErrors.push(`Horizontal overflow of ${metrics.overflowX}px detected (${width}x${height} ${theme})`);
    }

    if (screenshotPath) {
      const { data } = await page.send('Page.captureScreenshot', { format: 'png' });
      writeFileSync(screenshotPath, Buffer.from(data, 'base64'));
    }

    errors.push(...pageErrors);
  } finally {
    await close();
  }
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const errors = [];
  const warnings = [];

  const episodes = checkStatic(errors, warnings);
  const targetSlug = opts.slug || (episodes[0] && episodes[0].slug) || null;

  if (opts.browser && errors.length === 0) {
    if (opts.screenshots) mkdirSync(opts.screenshots, { recursive: true });
    const server = await serve(SITE);
    try {
      const checks = [
        { name: 'desktop-dark', width: 1440, height: 900, theme: 'dark' },
        { name: 'desktop-light', width: 1440, height: 900, theme: 'light' },
        { name: 'mobile-dark', width: 390, height: 844, theme: 'dark' },
      ];
      for (const c of checks) {
        const shot = opts.screenshots ? join(opts.screenshots, `${c.name}.png`) : null;
        await runViewportCheck({
          baseUrl: server.url,
          slug: targetSlug,
          width: c.width,
          height: c.height,
          theme: c.theme,
          screenshotPath: shot,
          errors,
        });
      }
    } finally {
      await server.close();
    }
  }

  console.log(`Verified ${episodes.length} episode(s)` + (targetSlug ? ` (browser check: #${targetSlug})` : ''));
  for (const w of warnings) console.warn(`WARN: ${w}`);
  for (const e of errors) console.error(`FAIL: ${e}`);

  if (errors.length > 0) {
    console.error(`Verification FAILED with ${errors.length} error(s).`);
    process.exit(1);
  }
  console.log('Verification PASSED.');
}

main().catch((err) => {
  console.error(`Verification crashed: ${err.stack || err}`);
  process.exit(1);
});
