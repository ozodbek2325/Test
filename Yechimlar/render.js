// Render both handwritten solution booklets; report any block wider than its column.
const { chromium } = require('playwright');
const path = require('path');
const jobs = [
  ['hisoblang.html', '../Hisoblang_banki/Hisoblang_Yechimlar.pdf', 'Hisoblang · Yechimlar'],
  ['tenglama.html', '../Tenglamalar_banki/Tenglamani_Yeching_Yechimlar.pdf', 'Tenglamani yeching · Yechimlar'],
];
(async () => {
  const browser = await chromium.launch();
  // Same content width as the printed A4 page (210 mm − 2 × 12 mm) so wrapping matches print.
  const page = await browser.newPage({ viewport: { width: 703, height: 1000 } });
  for (const [src, out, label] of jobs) {
    await page.goto('file://' + path.join(__dirname, 'html', src));
    await page.evaluate(() => document.fonts.ready);
    const wide = await page.evaluate(() => [...document.querySelectorAll('.s')]
      .filter((s) => [...s.querySelectorAll('.l')].some((l) => { l.style.whiteSpace = 'nowrap'; const w = l.scrollWidth > l.clientWidth + 1; l.style.whiteSpace = ''; return w; }))
      .map((s) => s.id));
    const font = await page.evaluate(() => document.fonts.check('16px Hand'));
    console.log(src, 'font loaded:', font, 'too wide:', JSON.stringify(wide));
    await page.pdf({
      path: path.join(__dirname, out), format: 'A4', printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: `<div style="width:100%;padding:0 12mm;display:flex;justify-content:space-between;font-family:Inter,sans-serif;font-size:7pt;color:#8a93a0">
        <span style="font-weight:700;letter-spacing:.14em;color:#8a9bb3">IQIDORLAB</span><span>${label}</span>
        <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
    });
  }
  await browser.close();
})();
