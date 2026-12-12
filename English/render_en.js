// Render the four English PDFs and check their layout.
const { chromium } = require('playwright');
const path = require('path');
const R = (...p) => path.join(__dirname, '..', ...p);
const foot = (label) => ({
  displayHeaderFooter: true, headerTemplate: '<span></span>',
  footerTemplate: `<div style="width:100%;padding:0 12mm;display:flex;justify-content:space-between;font-family:Inter,sans-serif;font-size:7pt;color:#8a93a0">
    <span style="font-weight:700;letter-spacing:.14em;color:#8a9bb3">IQIDORLAB</span><span>${label}</span>
    <span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
});
(async () => {
  const browser = await chromium.launch();
  for (const [src, out] of [['Tenglamalar_banki/html/questions_en.html', 'Solve_the_Equation_50_Questions.pdf'],
                            ['Hisoblang_banki/html/questions_en.html', 'Calculate_50_Questions.pdf']]) {
    const page = await browser.newPage();
    await page.goto('file://' + R(src));
    const rep = await page.evaluate(() => {
      const bad = [];
      document.querySelectorAll('.col').forEach((c, i) => { if (c.scrollHeight > c.clientHeight + 1) bad.push('col ' + i + ' overflows'); });
      document.querySelectorAll('.q').forEach((q) => { if (q.scrollWidth > q.clientWidth + 1) bad.push(q.id + ' too wide'); });
      return { bad, perPage: [...document.querySelectorAll('.page')].map((p) => p.querySelectorAll('.q').length) };
    });
    console.log(out, JSON.stringify(rep));
    await page.pdf({ path: path.join(__dirname, out), preferCSSPageSize: true, printBackground: true });
    await page.close();
  }
  for (const [src, out, label] of [['Yechimlar/html/tenglama_en.html', 'Solve_the_Equation_Solutions.pdf', 'Solve the Equation · Solutions'],
                                   ['Yechimlar/html/hisoblang_en.html', 'Calculate_Solutions.pdf', 'Calculate · Solutions']]) {
    const page = await browser.newPage({ viewport: { width: 703, height: 1000 } });
    await page.goto('file://' + R(src));
    await page.evaluate(() => document.fonts.ready);
    const wide = await page.evaluate(() => [...document.querySelectorAll('.s')].filter((s) => [...s.querySelectorAll('.l')]
      .some((l) => { l.style.whiteSpace = 'nowrap'; const w = l.scrollWidth > l.clientWidth + 1; l.style.whiteSpace = ''; return w; })).map((s) => s.id));
    console.log(out, 'too wide:', JSON.stringify(wide));
    await page.pdf({ path: path.join(__dirname, out), format: 'A4', printBackground: true, preferCSSPageSize: true, ...foot(label) });
    await page.close();
  }
  await browser.close();
})();
