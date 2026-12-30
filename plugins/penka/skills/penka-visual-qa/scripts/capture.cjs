#!/usr/bin/env node
/* Opt-in visual QA. Install playwright and pngjs in the execution environment. */
const fs = require('node:fs/promises');
const path = require('node:path');

async function run() {
  const [configPath, outputPath, baselinePath] = process.argv.slice(2);
  if (!configPath || !outputPath) {
    throw new Error('Usage: node capture.cjs config.json output-directory [baseline-directory]');
  }
  if (baselinePath && path.resolve(outputPath) === path.resolve(baselinePath)) throw Error('Separate baseline required');
  const { chromium } = require('playwright');
  const { PNG } = require('pngjs');
  const config = JSON.parse(await fs.readFile(configPath, 'utf8'));
  if (config.maxChangedRatio !== undefined && (!Number.isFinite(config.maxChangedRatio) || config.maxChangedRatio < 0 || config.maxChangedRatio > 1)) throw Error('Invalid ratio');
  if (config.maxChangedRatio !== undefined && !baselinePath) throw Error('Threshold requires baseline');
  if (!Array.isArray(config.pages) || !config.pages.length || !Array.isArray(config.viewports) || !config.viewports.length) {
    throw new Error('config requires nonempty pages and viewports arrays');
  }
  for (const page of config.pages) {
    if (!/^[a-z0-9_-]+$/i.test(page.name) || !/^https?:\/\//i.test(page.url)) throw new Error('page needs a safe unique name and an HTTP(S) URL');
  }
  if (new Set(config.pages.map(item => item.name)).size !== config.pages.length) throw new Error('page names must be unique');
  for (const viewport of config.viewports) {
    if (!Number.isInteger(viewport.width) || !Number.isInteger(viewport.height) || viewport.width < 200 || viewport.width > 3840 || viewport.height < 200 || viewport.height > 2160) throw new Error('invalid viewport');
  }
  await fs.mkdir(outputPath, { recursive: true });
  const executablePath = process.env.PENKA_BROWSER_EXECUTABLE || undefined;
  const browser = await chromium.launch({ headless: true, executablePath });
  const results = [];
  try {
    for (const item of config.pages) for (const viewport of config.viewports) {
      const context = await browser.newContext({ viewport, locale:item.locale || 'en-US', colorScheme:item.theme || 'light', reducedMotion: 'reduce' });
      const page = await context.newPage();
      const entry = { page: item.name, viewport, status: 'failed' };
      try {
        const response = await page.goto(item.url, { waitUntil: 'load', timeout: 30000 });
        if (!response || !response.ok()) throw new Error('HTTP response was not successful');
        for (const selector of item.click || []) await page.locator(selector).click({timeout:5000});
        if (item.ready) await page.locator(item.ready).waitFor({state:'visible', timeout:5000});
        entry.locale = await page.evaluate(()=>navigator.language);
        entry.direction = await page.evaluate(()=>getComputedStyle(document.body).direction);
        entry.links = await page.evaluate(()=>Array.from(new Set(Array.from(document.links)
          .filter(a=>a.origin===location.origin && !a.search && !a.hash).map(a=>a.pathname))).slice(0,100));
        await page.evaluate(() => document.fonts.ready);
        const checks = [...(config.geometry || []), ...(item.geometry || [])];
        entry.geometry = await page.evaluate(require('./geometry.cjs'), checks);
        entry.geometryChecks = checks.filter(c=>viewport.width >= (c.minWidth??0) && viewport.width <= (c.maxWidth??100000)).length;
        const metrics = await page.evaluate(() => ({
          documentWidth: document.documentElement.scrollWidth,
          viewportWidth: document.documentElement.clientWidth,
          overflowingElements: [...document.querySelectorAll('body *')].filter(el => {
            const rect = el.getBoundingClientRect();
            const style = getComputedStyle(el);
            return rect.width > 0 && rect.height > 0 && style.position !== 'fixed' &&
              style.visibility !== 'hidden' && (rect.left < -1 || rect.right > document.documentElement.clientWidth + 1);
          }).slice(0, 20).map(el => ({ tag: el.tagName, id: el.id, className: String(el.className).slice(0,100) }))
        }));
        entry.overlapCandidates = await page.evaluate(() => {
          const elements = [...document.querySelectorAll('button,a,input,select,textarea')]
            .filter(el => {
              const rect = el.getBoundingClientRect();
              const style = getComputedStyle(el);
              return rect.width > 0 && rect.height > 0 && rect.bottom + scrollY > 0 &&
                rect.top + scrollY < document.documentElement.scrollHeight && rect.right > 0 && rect.left < innerWidth &&
                style.visibility !== 'hidden' && style.display !== 'none' && Number(style.opacity) > 0;
            }).slice(0, 300);
          const issues = [];
          for (let i = 0; i < elements.length; i++) for (let j = i + 1; j < elements.length; j++) {
            const a = elements[i], b = elements[j];
            if (a.contains(b) || b.contains(a)) continue;
            const x = a.getBoundingClientRect(), y = b.getBoundingClientRect();
            const w = Math.min(x.right,y.right) - Math.max(x.left,y.left);
            const h = Math.min(x.bottom,y.bottom) - Math.max(x.top,y.top);
            if (w > 4 && h > 4 && issues.length < 50) issues.push({
              a: { tag:a.tagName, id:a.id, label:(a.getAttribute('aria-label')||a.textContent||'').trim().slice(0,80) },
              b: { tag:b.tagName, id:b.id, label:(b.getAttribute('aria-label')||b.textContent||'').trim().slice(0,80) },
              width:Math.round(w), height:Math.round(h)
            });
          }
          return issues;
        });
        const file = item.name + '-' + viewport.width + 'x' + viewport.height + '.png';
        const bytes = await page.screenshot({ fullPage: true, animations: 'disabled' });
        await fs.writeFile(path.join(outputPath, file), bytes);
        entry.status = 'captured'; entry.metrics = metrics; entry.screenshot = file;
        if (baselinePath) {
          try {
            const before = PNG.sync.read(await fs.readFile(path.join(baselinePath, file)));
            const after = PNG.sync.read(bytes);
            if (before.width !== after.width || before.height !== after.height) {
              entry.comparison = { status: 'dimension-mismatch', before: [before.width,before.height], after: [after.width,after.height] };
            } else {
              const diff = new PNG({width:after.width,height:after.height});
              let changed = 0;
              for (let i=0; i<after.data.length; i+=4) if (Math.max(
                Math.abs(after.data[i]-before.data[i]), Math.abs(after.data[i+1]-before.data[i+1]),
                Math.abs(after.data[i+2]-before.data[i+2]), Math.abs(after.data[i+3]-before.data[i+3])) > 8) {
                changed++;
                diff.data.set([250,35,102,255],i);
              }
              entry.diff = 'diff-'+file;
              await fs.writeFile(path.join(outputPath,entry.diff),PNG.sync.write(diff));
              entry.changedRatio=changed/(after.width*after.height);
              entry.comparison = { status: 'compared', changedPixels: changed, totalPixels: after.width*after.height };
            }
          } catch (error) {
            if (error.code === 'ENOENT') entry.comparison = { status: 'missing-baseline' };
            else throw error;
          }
        }
      } catch (error) { entry.status = 'failed'; entry.error = error.message; }
      finally { await context.close(); }
      entry.alerts = [];
      if (entry.geometry?.length) entry.alerts.push('geometry');
      if (entry.metrics?.documentWidth > entry.metrics?.viewportWidth + 1) entry.alerts.push('overflow');
      if (entry.overlapCandidates?.length) entry.alerts.push('overlap');
      if (entry.changedRatio > config.maxChangedRatio) entry.alerts.push('pixels');
      results.push(entry);
    }
  } finally { await browser.close(); }
  await fs.writeFile(path.join(outputPath, 'report.json'), JSON.stringify({ results }, null, 2));
  if (results.some(x => x.alerts.includes('pixels') || (config.strictLayout && x.alerts.length) || x.status !== 'captured' || x.comparison && x.comparison.status !== 'compared')) process.exitCode = 1;
}
run().catch(error => { console.error(error.message); process.exitCode = 2; });
