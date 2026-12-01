import { chromium } from 'playwright-core';
const [,, html, pdf, landscape] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true });
const p = await b.newPage();
await p.goto('file://' + html, { waitUntil: 'load', timeout: 300000 });
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(800);
// layout sanity: report elements wider than their page box
const issues = await p.evaluate(() => {
  const out = [];
  const W = document.documentElement.clientWidth;
  for (const el of document.querySelectorAll('svg.dg, table, pre, figure, .panel')) {
    const r = el.getBoundingClientRect();
    const pr = el.parentElement.getBoundingClientRect();
    if (r.width > pr.width + 2) out.push((el.closest('[id]')?.id || '?') + ' ' + el.tagName + ' ' + Math.round(r.width) + '>' + Math.round(pr.width));
  }
  return out.slice(0, 50);
});
if (issues.length) console.log('OVERFLOW', JSON.stringify(issues));
await p.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true, timeout: 600000 });
await b.close();
console.log('ok');
