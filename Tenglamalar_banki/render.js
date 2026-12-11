// Render tenglamalar.html to PDF with the pre-installed Chromium.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(__dirname, 'tenglamalar.html'));
  await page.pdf({
    path: path.join(__dirname, 'Tenglamani_yeching_50_test.pdf'),
    format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-size:7pt;color:#777;text-align:center;font-family:sans-serif">Tenglamani yeching · 50 ta test · <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  await browser.close();
})();
