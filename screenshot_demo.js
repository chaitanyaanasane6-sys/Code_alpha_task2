// screenshot_demo.js
// Renders demo.html in headless Chromium via Playwright and captures screenshots
// to verify the Dark Glass UI: initial state, after a query (with confidence
// badge + quick replies), and a 375px mobile viewport.
const fs = require('fs');
const path = require('path');

const DEMO = path.join(__dirname, '..', 'demo.html');
const OUT = path.join(__dirname, '..', 'screenshots');
fs.mkdirSync(OUT, { recursive: true });

(async () => {
  let chromium;
  try { ({ chromium } = require('playwright')); }
  catch (e) { console.error('playwright not loadable:', e.message); process.exit(1); }

  let browser;
  try {
    browser = await chromium.launch({ headless: true });
  } catch (e) {
    console.error('Could not launch chromium:', e.message);
    process.exit(1);
  }

  // ---- Desktop: initial state ----
  const page = await browser.newPage({ viewport: { width: 1280, height: 860 } });
  await page.goto('file://' + DEMO, { waitUntil: 'networkidle' });
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(OUT, 'demo-desktop-initial.jpg'), type: 'jpeg', quality: 70 });
  console.log('saved demo-desktop-initial.jpg');

  // ---- Type a query and send ----
  await page.fill('#input', 'how to pay my semester fees');
  await page.click('#send');
  await page.waitForTimeout(1300); // typing delay + response
  await page.screenshot({ path: path.join(OUT, 'demo-desktop-answer.jpg'), type: 'jpeg', quality: 70 });
  console.log('saved demo-desktop-answer.jpg');

  // ---- A fallback query ----
  await page.fill('#input', 'what is the weather today');
  await page.click('#send');
  await page.waitForTimeout(1300);
  await page.screenshot({ path: path.join(OUT, 'demo-desktop-fallback.jpg'), type: 'jpeg', quality: 70 });
  console.log('saved demo-desktop-fallback.jpg');

  await page.close();

  // ---- Mobile viewport 375px ----
  const m = await browser.newPage({ viewport: { width: 375, height: 760 }, isMobile: true });
  await m.goto('file://' + DEMO, { waitUntil: 'networkidle' });
  await m.waitForTimeout(400);
  await m.fill('#input', 'when are the semester exams');
  await m.click('#send');
  await m.waitForTimeout(1300);
  await m.screenshot({ path: path.join(OUT, 'demo-mobile-answer.jpg'), type: 'jpeg', quality: 70 });
  console.log('saved demo-mobile-answer.jpg');
  await m.close();

  await browser.close();
  console.log('done');
})().catch(e => { console.error('FAIL', e); process.exit(1); });
