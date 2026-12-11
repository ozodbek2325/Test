// Render the three HTML files to PDF with the pre-installed Chromium and check the student booklet layout.
const { chromium } = require('playwright');
const path = require('path');
const H = (f) => 'file://' + path.join(__dirname, 'html', f);
const footer = (label) => ({
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: `<div style="width:100%;padding:0 15mm;display:flex;justify-content:space-between;font-family:Inter,sans-serif;font-size:7pt;color:#8a93a0">
    <span style="font-weight:700;letter-spacing:.14em;color:#8a9bb3">IQIDORLAB</span><span>${label}</span>
    <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
});
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  await page.goto(H('questions.html'));
  const report = await page.evaluate(() => {
    const bad = [];
    document.querySelectorAll('.col').forEach((c, i) => { if (c.scrollHeight > c.clientHeight + 1) bad.push('col ' + i + ' overflows'); });
    document.querySelectorAll('.q').forEach((q) => {
      if (q.scrollWidth > q.clientWidth + 1) bad.push(q.id + ' too wide');
      const opts = [...q.querySelectorAll('.opt')];
      const rows = new Set(opts.map((o) => Math.round(o.getBoundingClientRect().top)));
      if (rows.size > 1) bad.push(q.id + ' options wrap to ' + rows.size + ' rows');
    });
    const perPage = [...document.querySelectorAll('.page')].map((p) => p.querySelectorAll('.q').length);
    return { bad, perPage, total: document.querySelectorAll('.q').length };
  });
  console.log('questions layout:', JSON.stringify(report));
  await page.pdf({ path: path.join(__dirname, 'Tenglamani_Yeching_50_Questions.pdf'), preferCSSPageSize: true, printBackground: true });

  await page.goto(H('answer_key.html'));
  await page.pdf({ path: path.join(__dirname, 'Tenglamani_Yeching_Answer_Key.pdf'), format: 'A4', printBackground: true,
    margin: { top: '15mm', bottom: '16mm', left: '15mm', right: '15mm' }, ...footer('Javoblar kaliti') });

  await page.goto(H('analysis.html'));
  await page.pdf({ path: path.join(__dirname, 'Question_Design_Analysis.pdf'), format: 'A4', printBackground: true,
    margin: { top: '15mm', bottom: '16mm', left: '15mm', right: '15mm' }, ...footer('Savollar dizayni tahlili') });
  await browser.close();
})();
