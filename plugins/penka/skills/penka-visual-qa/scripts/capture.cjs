#!/usr/bin/env node
/* Opt-in visual QA. Install playwright and pngjs in the execution environment. */
const fs = require('node:fs/promises');
const path = require('node:path');

async function run() {
  const [configPath, outputPath, baselinePath] = process.argv.slice(2);
  if (!configPath || !outputPath) {
    throw new Error('Usage: node capture.cjs config.json output-directory [baseline-directory]');
  }
  const { chromium } = require('playwright');
  const { PNG } = require('pngjs');
  const config = JSON.parse(await fs.readFile(configPath, 'utf8'));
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
  const browser = await chromium.launch({ headless: true });
  const results = [];
  try {
    for (const item of config.pages) for (const viewport of config.viewports) {
      const context = await browser.newContext({ viewport, reducedMotion: 'reduce' });
      const page = await context.newPage();
      const entry = { page: item.name, viewport, status: 'failed' };
      try {
        const response = await page.goto(item.url, { waitUntil: 'load', timeout: 30000 });
        if (!response || !response.ok()) throw new Error('HTTP response was not successful');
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
              let changed = 0;
              for (let i=0; i<after.data.length; i+=4) if (Math.max(
                Math.abs(after.data[i]-before.data[i]), Math.abs(after.data[i+1]-before.data[i+1]),
                Math.abs(after.data[i+2]-before.data[i+2]), Math.abs(after.data[i+3]-before.data[i+3])) > 8) changed++;
              entry.comparison = { status: 'compared', changedPixels: changed, totalPixels: after.width*after.height };
            }
          } catch (error) {
            if (error.code === 'ENOENT') entry.comparison = { status: 'missing-baseline' };
            else throw error;
          }
        }
      } catch (error) { entry.status = 'failed'; entry.error = error.message; }
      finally { await context.close(); }
      results.push(entry);
    }
  } finally { await browser.close(); }
  await fs.writeFile(path.join(outputPath, 'report.json'), JSON.stringify({ results }, null, 2));
  if (results.some(x => x.status !== 'captured' || x.comparison && x.comparison.status !== 'compared')) process.exitCode = 1;
}
run().catch(error => { console.error(error.message); process.exitCode = 2; });
