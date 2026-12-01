import assert from 'node:assert/strict';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { chromium } from 'playwright-core';

const data = JSON.parse(await readFile(new URL('../data/dom_scrape.json', import.meta.url)));
const baseline = new Map(data.map(lesson => [lesson.id, lesson]));
const base = 'https://designed-to-scale.vercel.app/';
const sample = [
  ['request-lifecycle', 4], ['load-balancing', 6], ['caching', 7],
  ['consistent-hashing', 7], ['cap', 5], ['queues', 7], ['rate-limiting', 7],
  ['sagas', 7], ['authorization', 5], ['testing', 10],
  ['hld-lld', 4], ['design-url-shortener', 12], ['design-news-feed', 11], ['design-chat', 11],
];
const out = process.argv[2] || '_build/out/qa/site';
await mkdir(out, { recursive: true });
const browser = await chromium.launch({ channel: 'chrome', headless: true });
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto(base, { timeout: 30000 });
  await page.locator('a[href="#/request-lifecycle/1"]').first().waitFor();
  const links = await page.locator('a[href^="#/"]').evaluateAll(
    els => [...new Set(els.map(a => a.getAttribute('href').match(/^#\/(.+)\/1$/)?.[1]).filter(Boolean))].sort(),
  );
  assert.deepEqual(links, [...baseline.keys()].sort(), 'Live course lesson routes');
  const results = [];
  for (const [lesson, n] of sample) {
    const expected = baseline.get(lesson)?.steps[n - 1];
    await page.goto(base + '#/' + lesson + '/' + n);
    const title = page.locator('#guide .guide__title');
    await title.filter({ hasText: expected.title }).waitFor();
    await page.waitForFunction(() => document.querySelectorAll('#guide .guide__title').length === 1);
    assert.equal((await title.innerText()).trim(), expected.title);
    const labels = await page.locator('.stage-svg text').allTextContents();
    assert.deepEqual([...new Set(labels.map(x => x.trim()).filter(Boolean))].sort(), [...expected.svgText].sort(), `${lesson}/${n}`);
    const hud = await page.locator('.stage__hud .chip').evaluateAll(chips =>
      chips.map(chip => chip.querySelector('.chip__label').innerText.trim() + ': ' + chip.querySelector('.chip__value').innerText.trim()));
    assert.deepEqual(hud, expected.hud, `${lesson}/${n}: metrics`);
    if (lesson.startsWith('design-') || ['testing', 'consistent-hashing'].includes(lesson)) {
      await page.waitForTimeout(950);
      await page.locator('.stage').screenshot({ path: `${out}/${lesson}-${n}.png`, animations: 'disabled' });
    }
    results.push({ lesson, step: n, labels: new Set(labels).size, metrics: hud.length });
  }
  await writeFile(out + '/results.json', JSON.stringify({ lessons: links.length, sample: results }, null, 2) + '\n');
  console.log(`Live lessons: ${links.length}. Sampled scenes: ${results.length} (title, unique SVG labels, metric chips).`);
} finally {
  await browser.close();
}
