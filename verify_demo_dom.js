
const DEMO = path.join(__dirname, '..', 'demo.html');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 860 } });
  await page.goto('file://' + DEMO, { waitUntil: 'networkidle' });
  await page.waitForTimeout(300);

  const checks = [];
  const ok = (name, cond) => { checks.push({ name, cond }); };

  // Header + greeting
  const h1 = await page.textContent('.titles h1');
  ok('header title present', /Sant Gadge Baba University/i.test(h1));
  const greeting = await page.textContent('.messages .bubble');
  ok('greeting present', /helpdesk assistant/i.test(greeting));

  // Quick replies count
  const qrCount = await page.locator('.quick button').count();
  ok('quick replies rendered (>=5)', qrCount >= 5);

  // Body bg is dark navy (no blank page)
  const bg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
  ok('dark background', /10,\s*14,\s*39|5,\s*8,\s*23|10,\s*14,\s*39/.test(bg) || bg.includes('10, 14, 39') || bg.includes('5, 8, 23'));

  // Send a query and check answer + confidence badge
  await page.fill('#input', 'how to pay my semester fees');
  await page.click('#send');
  await page.waitForTimeout(1300);
  const bubbles = await page.locator('.messages .bubble').allTextContents();
  const lastBot = bubbles[bubbles.length - 1];
  ok('answer mentions fee portal / online', /fee portal|online|net banking/i.test(lastBot));
  const confBadge = await page.textContent('.messages .badge.conf').catch(() => null);
  ok('confidence badge present', !!confBadge && /Match confidence/i.test(confBadge));
  const matchLine = await page.textContent('.messages .meta .match').catch(() => null);
  ok('matched-question line present', !!matchLine && /pay my semester fees/i.test(matchLine));

  // Fallback query
  await page.fill('#input', 'what is the weather today');
  await page.click('#send');
  await page.waitForTimeout(1300);
  const fbBadge = await page.locator('.messages .badge.fall').last().textContent().catch(() => null);
  ok('fallback badge present', !!fbBadge && /Low confidence/i.test(fbBadge));

  // Quick replies re-appear after answer
  const qrAfter = await page.locator('.quick button').count();
  ok('quick replies after answer (>=1)', qrAfter >= 1);

  // Mobile overflow check at 375px
  await page.setViewportSize({ width: 375, height: 760 });
  await page.waitForTimeout(200);
  const overflow = await page.evaluate(() => ({
    bodyScrollW: document.body.scrollWidth,
    bodyClientW: document.body.clientWidth,
    chatRect: document.querySelector('.chat').getBoundingClientRect(),
  }));
  ok('no horizontal overflow at 375px', overflow.bodyScrollW <= overflow.bodyClientW + 2);
  ok('chat fits 375px width', overflow.chatRect.width <= 375);

  await browser.close();

  let allOk = true;
  for (const c of checks) {
    console.log(`[${c.cond ? 'OK' : 'FAIL'}] ${c.name}`);
    if (!c.cond) allOk = false;
  }
  console.log(allOk ? '\nALL DOM CHECKS PASSED' : '\nSOME DOM CHECKS FAILED');
  process.exit(allOk ? 0 : 1);
})().catch(e => { console.error('FAIL', e); process.exit(1); });
