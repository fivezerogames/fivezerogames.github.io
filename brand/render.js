// Renders an SVG or HTML file to PNG with Playwright's Chromium.
// node render.js in.svg out.png [width height]   (size defaults to the SVG's own)
// ALPHA=1 keeps the background transparent. SCALE=3 renders at 3x the given size.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const [, , inp, out, w, h] = process.argv;
  let width = +w, height = +h;
  if (!width) {
    const m = fs.readFileSync(inp, 'utf8').match(/width="([\d.]+)" height="([\d.]+)"/);
    width = Math.round(+m[1]); height = Math.round(+m[2]);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: +process.env.SCALE || 1 });
  const isSvg = inp.endsWith('.svg');
  if (isSvg) {
    const svg = fs.readFileSync(inp, 'utf8').replace(/<svg ([^>]*?)width="[\d.]+" height="[\d.]+"/,
      `<svg $1width="${width}" height="${height}" preserveAspectRatio="xMidYMid meet"`);
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
  } else {
    const [file, query] = inp.split('?');
    await page.goto('file://' + path.resolve(file) + (query ? '?' + query : ''));
  }
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: out, omitBackground: process.env.ALPHA === '1' });
  await browser.close();
})();
