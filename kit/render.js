// node render.js <tourDir> "<footer text>"  -> <tourDir>/cover.pdf, body.pdf
const { chromium } = require('playwright');
const path = require('path');
const [dir, footer] = process.argv.slice(2);
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const FOOT = `<div style="width:100%;font:7.5px Roboto,Arial;color:#6b5f58;padding:0 14mm;display:flex;justify-content:space-between">
<span>${esc(footer)}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage();
  const go = async f => { await pg.goto('file://' + path.resolve(dir, f)); await pg.waitForLoadState('networkidle'); await pg.evaluate(() => document.fonts.ready); };
  await go('cover.html');
  await pg.pdf({ path: path.join(dir, 'cover.pdf'), format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await go('body.html');
  await pg.pdf({ path: path.join(dir, 'body.pdf'), format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<span></span>', footerTemplate: FOOT, margin: { top: '14mm', bottom: '16mm', left: '14mm', right: '14mm' } });
  await b.close();
})();
