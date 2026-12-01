import { chromium } from 'playwright-core';
import fs from 'fs';
const OUT = process.argv[2];
fs.mkdirSync(OUT + '/shots', { recursive: true });
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
await page.goto('https://designed-to-scale.vercel.app/', { waitUntil: 'networkidle' });
await page.waitForTimeout(800);
const lessons = await page.evaluate(() => [...document.querySelectorAll('a[href^="#/"]')].map(a => ({ href: a.getAttribute('href'), title: a.textContent.trim() })).filter(x => x.href !== '#/'));
const data = [];
for (const l of lessons) {
  const id = l.href.split('/')[1];
  await page.goto('https://designed-to-scale.vercel.app/' + l.href.replace(/\/1$/, '/1'));
  await page.waitForTimeout(700);
  const meta = await page.evaluate(() => ({
    crumb: document.querySelector('.crumb')?.innerText.trim(),
    title: document.querySelector('h1.title')?.innerText.trim(),
    tags: [...document.querySelectorAll('.lesson-head .tag')].map(t => t.innerText.trim()),
    subtitle: document.querySelector('.subtitle')?.innerText.trim(),
    goals: [...document.querySelectorAll('#goals li')].map(li => li.innerText.trim()),
    timeline: [...document.querySelectorAll('.timeline__steps li')].map(li => li.innerText.trim()),
  }));
  const n = parseInt((meta.tags.find(t => /steps/.test(t)) || '10').match(/\d+/)[0]);
  const steps = [];
  for (let s = 1; s <= n; s++) {
    await page.goto(`https://designed-to-scale.vercel.app/#/${id}/${s}`);
    await page.waitForTimeout(900);
    const st = await page.evaluate(() => {
      const g = document.querySelector('#guide');
      const svg = document.querySelector('.stage-svg');
      const texts = svg ? [...svg.querySelectorAll('text')].map(t => t.textContent.trim()).filter(Boolean) : [];
      return {
        eyebrow: g?.querySelector('.eyebrow')?.innerText.trim(),
        chapter: g?.querySelector('.chapter')?.innerText.trim(),
        title: g?.querySelector('.guide__title')?.innerText.trim(),
        bodyHtml: g?.querySelector('.guide__body')?.innerHTML.trim(),
        extra: [...(g?.querySelectorAll('.guide__content > *:not(.guide__title):not(.guide__body):not(.callout)') || [])].map(e => e.innerText.trim()).filter(Boolean),
        callouts: [...(g?.querySelectorAll('.callout') || [])].map(c => ({ cls: c.className, title: c.querySelector('.callout__title')?.innerText.trim(), text: c.querySelector('p')?.innerText.trim() || c.innerText.trim() })),
        hud: [...document.querySelectorAll('.stage__hud .chip')].map(c => (c.querySelector('.chip__label')?.innerText.trim() + ': ' + c.querySelector('.chip__value')?.innerText.trim())),
        legend: document.querySelector('.stage__legend')?.innerText.trim().replace(/\s+/g, ' '),
        stageOther: [...document.querySelectorAll('.stage *:not(svg *)')].filter(e => e.children.length === 0 && !e.closest('.stage__hud') && !e.closest('.stage__legend') && !e.closest('.stage__tools') && e.innerText && e.innerText.trim()).map(e => e.innerText.trim()),
        svgText: [...new Set(texts)],
      };
    });
    await page.locator('.stage').screenshot({ path: `${OUT}/shots/${id}-${String(s).padStart(2, '0')}.png` }).catch(() => {});
    steps.push(st);
  }
  data.push({ id, href: l.href, ...meta, steps });
  console.log(id, steps.length);
  fs.writeFileSync(OUT + '/content.json', JSON.stringify(data, null, 1));
}
await browser.close();
