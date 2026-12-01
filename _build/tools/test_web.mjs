import assert from 'node:assert/strict';
import { mkdir, mkdtemp, readFile, rm } from 'node:fs/promises';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { chromium } from 'playwright-core';

const file = pathToFileURL(resolve(process.argv[2] || 'System-Design-Offline.html')).href;
const out = resolve(process.argv[3] || '_build/out/qa/web');
const data = JSON.parse(await readFile(new URL('../data/lessons.json', import.meta.url)));
const external = new Set();
const errors = [];
const failed = [];
const screenshots = process.env.QA_SCREENSHOTS === '1';

await mkdir(out, { recursive: true });
const profile = await mkdtemp(join(out, 'chrome-profile-'));
let context;

async function launch(viewport) {
  context = await chromium.launchPersistentContext(profile, {
    channel: 'chrome', headless: true, viewport, offline: true,
    args: ['--disable-background-networking'],
  });
  await context.route('**/*', route => {
    const url = route.request().url();
    if (url.startsWith('file:') || url.startsWith('data:')) return route.continue();
    external.add(url);
    return route.abort();
  });
  const page = context.pages()[0];
  page.on('request', request => {
    if (/^https?:/i.test(request.url())) external.add(request.url());
  });
  page.on('requestfailed', request => failed.push([request.url(), request.failure()?.errorText]));
  page.on('pageerror', error => errors.push(error.message));
  page.on('console', message => {
    if (message.type() === 'error') errors.push(message.text());
  });
  return page;
}

async function route(page, hash, id) {
  await page.evaluate(hash => { location.hash = hash; }, hash);
  await page.locator('#' + id + '.on').waitFor();
}

async function narrow(page, id) {
  const beyond = await page.evaluate(() => {
    if (document.documentElement.scrollWidth <= innerWidth + 1) return [];
    return [...document.querySelectorAll('.page.on *, .top *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1)
      .filter(e => !e.closest('svg, pre, table, .svgwrap, .cmp-cell, .xfig')).slice(0, 8)
      .map(e => [e.tagName, e.className, Math.round(e.getBoundingClientRect().right), e.textContent.trim().slice(0, 55)]);
  });
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), 'Horizontal document overflow at ' + id + ' ' + JSON.stringify(beyond));
}

const stats = {};
try {
  let page = await launch({ width: 1360, height: 900 });
  await page.goto(file);
  await page.locator('#home.on').waitFor();
  await page.evaluate(() => document.fonts.ready);

  const inspect = await page.evaluate(() => {
    const allIds = [...document.querySelectorAll('[id]')].map(e => e.id);
    const ids = new Set(allIds);
    const broken = [...document.querySelectorAll('a[href^="#"]')].map(link => link.getAttribute('href'))
      .filter(h => (h.startsWith('#/') ? h.slice(2).split('/') : [h.slice(1)]).some(id => !ids.has(id)));
    const brokenSvg = [...document.querySelectorAll('svg use')].map(e => e.getAttribute('href') || e.getAttribute('xlink:href'))
      .filter(ref => !ref || !ref.startsWith('#') || !ids.has(ref.slice(1)));
    const lessons = [...document.querySelectorAll('article.chapter')].map(e => ({
      id: e.dataset.lid,
      routes: [...e.querySelectorAll('.step')].map(step => step.id),
      diagrams: [...e.querySelectorAll('.step svg.dg')].filter(s => s.viewBox.baseVal.width > 0 && s.viewBox.baseVal.height > 0).length,
    }));
    return {
      lang: document.documentElement.lang, badGlyph: document.body.textContent.includes('\uFFFD'), broken, brokenSvg,
      duplicates: allIds.filter((id, i) => allIds.indexOf(id) !== i),
      lessons,
      parts: [...document.querySelectorAll('main .part')].map(e => e.id),
    };
  });

  assert.equal(inspect.lang, 'el');
  assert.equal(inspect.badGlyph, false);
  assert.deepEqual(inspect.broken, []);
  assert.deepEqual(inspect.brokenSvg, []);
  assert.deepEqual([...new Set(inspect.duplicates)], [], 'Duplicate HTML or SVG IDs');
  assert.deepEqual(inspect.parts, data.modules.map(m => 'part-' + m.id));
  const order = data.modules.flatMap(m => m.lessons.map(l => l.id));
  assert.deepEqual(inspect.lessons.map(l => l.id), order);
  for (const { id, routes, diagrams } of inspect.lessons) {
    const n = data.lessons[id].steps.length;
    assert.equal(diagrams, n, id);
    assert.deepEqual(routes, Array.from({ length: n }, (_, i) => id + '-s' + (i + 1)));
    await route(page, '/chapter-' + id + '/' + routes.at(-1), 'chapter-' + id);
    await page.locator('#' + routes.at(-1) + '.cur').waitFor();
  }

  stats.lessons = order.length;
  stats.parts = inspect.parts.length;
  stats.diagrams = inspect.lessons.reduce((sum, lesson) => sum + lesson.diagrams, 0);
  await route(page, '/home', 'home');
  for (const appendix of ['estimation-reference', 'interview-framework']) {
    await page.locator(`nav a[data-page="${appendix}"]`).click();
    await page.locator('#' + appendix + '.on h1').waitFor();
  }
  await route(page, '/preface', 'preface');
  await page.locator('#preface a[href="#estimation-reference"]').click();
  await page.locator('#estimation-reference.on').waitFor();

  const search = page.locator('#q');
  await search.fill('κρατηση θεσης');
  const result = page.locator('.res[data-page="interview-framework"]').first();
  await result.waitFor();
  await result.click();
  await page.locator('#interview-framework.on').waitFor();
  await search.fill('προστατεψε');
  await page.locator('.res[data-page="interview-framework"]').first().waitFor();
  await search.press('Escape');
  await search.fill('zzzz12345');
  await page.getByText('Κανένα αποτέλεσμα', { exact: true }).waitFor();
  await search.press('Escape');

  assert.equal(await page.locator('html').getAttribute('data-theme'), 'light');
  await page.locator('#theme').click();
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'dark');
  await page.locator('#theme').click();
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'light');
  await page.locator('#theme').click();

  await route(page, '/chapter-load-balancing/load-balancing-s1', 'chapter-load-balancing');
  const chapter = page.locator('#chapter-load-balancing');
  await chapter.locator('.step.cur[data-i="0"]').waitFor();
  await chapter.locator('.wnext').click();
  await chapter.locator('.step.cur[data-i="1"]').waitFor();
  await chapter.locator('.wprev').click();
  await chapter.locator('.step.cur[data-i="0"]').waitFor();
  await page.keyboard.press('ArrowRight');
  await chapter.locator('.step.cur[data-i="1"]').waitFor();
  await chapter.locator('.wdot[data-go="4"]').click();
  const active = chapter.locator('.step.cur[data-i="4"]');
  await active.waitFor();
  assert.ok(await active.locator('animateMotion').count(), 'Animated SVG flow');
  const paused = () => active.locator('svg.dg').evaluate(svg => svg.animationsPaused());
  assert.equal(await paused(), false);
  await chapter.locator('.wplay').click();
  assert.equal(await paused(), true);
  await chapter.locator('.wmode').click();
  assert.equal(await chapter.locator('.step:visible').count(), data.lessons['load-balancing'].steps.length);
  assert.equal(await paused(), true);
  await chapter.locator('.wmode').click();
  await chapter.locator('.wplay').click();
  assert.equal(await paused(), false);
  await chapter.locator('.wdot').last().click();
  await chapter.locator('.wnext').click();
  await page.waitForURL(/load-balancing-deep$/);
  await chapter.locator('.sec-int details summary').first().click();
  assert.equal(await chapter.locator('.sec-int details[open]').count(), 1);
  await chapter.locator('input[data-done]').check();
  assert.equal(await page.locator('#progtxt').innerText(), '1 / 40');
  if (screenshots) await page.screenshot({ path: join(out, 'desktop.png') });
  await chapter.locator('.wdot[data-go="2"]').click();
  await chapter.locator('.step.cur[data-i="2"]').waitFor();

  // Same file and profile, fresh browser process.
  await context.close();
  page = await launch({ width: 390, height: 844 });
  await page.goto(file);
  await page.locator('#home.on').waitFor();
  assert.equal(await page.locator('#progtxt').innerText(), '1 / 40');
  assert.equal(await page.locator('html').getAttribute('data-theme'), 'dark');
  await page.locator('#continue').click();
  await page.waitForURL(/load-balancing-s3$/);
  await page.locator('#load-balancing-s3.cur').waitFor();
  assert.equal(await page.locator('#chapter-load-balancing input[data-done]').isChecked(), true);
  const visited = await page.evaluate(() => JSON.parse(localStorage.getItem('sdh-progress-v1')).visited['load-balancing']);
  assert.ok([0, 1, 4].every(n => visited.includes(n)));
  await page.locator('#menu').click();
  await page.locator('nav a[data-page="interview-framework"]').click();
  await page.locator('#interview-framework.on').waitFor();
  assert.equal(await page.locator('body.nav').count(), 0);
  await page.setViewportSize({ width: 320, height: 844 });
  await page.locator('#q').click();
  assert.ok((await page.locator('#q').boundingBox()).width >= 180);
  await page.locator('#q').fill('ταξεις μεγεθους');
  await page.locator('.res[data-page="estimation-reference"]').first().click();
  await page.locator('#estimation-reference.on').waitFor();
  const searchRect = await page.locator('#q').boundingBox();
  const progressRect = await page.locator('#progtxt').boundingBox();
  assert.ok(searchRect.x + searchRect.width <= progressRect.x, 'Collapsed search overlaps the progress counter');

  const mobile = ['/home', '/preface', '/estimation-reference', '/interview-framework', '/glossary',
    ...data.modules.map(m => '/part-' + m.id), ...order.map(id => '/chapter-' + id)];
  for (const width of [390, 320]) {
    await page.setViewportSize({ width, height: 844 });
    for (const hash of mobile) {
      await route(page, hash, hash.slice(1));
      await narrow(page, width + 'px ' + hash);
    }
  }
  if (screenshots) await page.screenshot({ path: join(out, 'mobile.png') });
  await route(page, '/%ZZ', 'home');
  stats.mobileRoutesPerWidth = mobile.length;
  stats.mobileWidths = [390, 320];
  stats.progressAfterRestart = true;
  stats.offline = true;
  assert.deepEqual([...external], [], 'External requests');
  assert.deepEqual(failed, [], 'Failed asset requests');
  assert.deepEqual(errors, [], 'Browser errors');
} finally {
  if (context) await context.close();
  await rm(profile, { recursive: true, force: true });
  console.log(JSON.stringify({ ...stats, external: [...external], failed, errors }, null, 2));
}
