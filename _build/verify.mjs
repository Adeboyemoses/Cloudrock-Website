import { chromium } from 'playwright';
import { createServer } from 'http';
import { readFile, stat } from 'fs/promises';
import path from 'path';

const root = process.cwd();
const T={'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.png':'image/png','.webp':'image/webp','.mp4':'video/mp4','.json':'application/json','.xml':'application/xml','.txt':'text/plain'};
const server = createServer(async (req,res)=>{
  let p = decodeURI(req.url.split('?')[0]);
  let f = path.join(root, p);
  try { const s = await stat(f); if (s.isDirectory()) f = path.join(f,'index.html'); }
  catch { res.writeHead(404); return res.end('404'); }
  try { res.writeHead(200,{'Content-Type':T[path.extname(f)]||'application/octet-stream'}); res.end(await readFile(f)); }
  catch { res.writeHead(404); res.end('404'); }
});
await new Promise(r=>server.listen(4175,r));

const PAGES = ['/','/about/','/services/business-applications/','/services/cloud/','/services/digital-consulting/','/solutions/erpnext/','/solutions/zoho-workplace/','/solutions/microsoft-azure/','/industries/manufacturing/','/industries/retail/','/industries/hospitality/','/industries/logistics/','/work/','/how-we-work/','/insights/','/insights/benefits-of-software-as-a-service/','/insights/erp-for-manufacturing-operations/','/insights/moving-your-business-to-the-cloud/','/insights/an-it-strategy-that-would-please/','/insights/erp-for-baking-and-confectionery/','/contact/'];

const stub = (w,h,l)=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E8EDF3"/><stop offset="1" stop-color="#CFD8E3"/></linearGradient></defs><rect width="${w}" height="${h}" fill="url(#g)"/><circle cx="${w*.62}" cy="${h*.4}" r="${Math.min(w,h)*.15}" fill="#FF6900" opacity=".28"/><text x="50%" y="93%" fill="#6B7684" font-size="${Math.round(w/26)}" font-family="sans-serif" text-anchor="middle">${l}</text></svg>`);

const browser = await chromium.launch({ executablePath:'/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
const errors=[], overflow=[], badLinks=new Set(), missingH1=[];
const known = new Set(PAGES);

for (const [name, vp] of [['desktop',{width:1440,height:960}],['mobile',{width:390,height:844}]]) {
  const page = await browser.newPage({ viewport: vp, deviceScaleFactor: 1.25 });
  page.on('pageerror', e=>errors.push(`[${name}] ${e.message}`));
  page.on('console', m=>{ if(m.type()==='error' && !/404|ERR_/.test(m.text())) errors.push(`[${name}] ${m.text()}`); });
  await page.route('**d8j0ntlcm91z4.cloudfront.net**', route=>{
    const u=route.request().url();
    if (u.endsWith('.mp4')) return route.abort();
    return route.fulfill({ contentType:'image/svg+xml', body: stub(1200,900,'photography') });
  });
  for (const p of PAGES) {
    await page.goto('http://127.0.0.1:4175'+p, { waitUntil:'domcontentloaded' });
    await page.waitForTimeout(260);
    const info = await page.evaluate(()=>({
      ov: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      h1: document.querySelectorAll('h1').length,
      title: document.title,
      links: [...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href'))
    }));
    if (info.ov > 0) overflow.push(`${name} ${p}: ${info.ov}px`);
    if (info.h1 !== 1) missingH1.push(`${p}: ${info.h1} h1`);
    if (name==='desktop') info.links.forEach(l=>{ if(!known.has(l) && !l.startsWith('/assets')&&!l.startsWith('/api')&&l!=='/styles.css'&&l!=='/app.js') badLinks.add(`${p} -> ${l}`); });
  }
  if (name==='desktop') {
    await page.goto('http://127.0.0.1:4175/', {waitUntil:'networkidle'});
    await page.waitForTimeout(700);
    await page.screenshot({path:'/tmp/cr-home.png'});
    await page.evaluate(async()=>{await new Promise(r=>{let y=0;const t=setInterval(()=>{y+=700;scrollTo(0,y);if(y>document.body.scrollHeight){clearInterval(t);r();}},55);});});
    await page.waitForTimeout(1100);
    await page.screenshot({path:'/tmp/cr-home-full.png', fullPage:true});
    for (const [n,u] of [['work','/work/'],['how','/how-we-work/'],['contact','/contact/'],['ind','/industries/manufacturing/']]) {
      await page.goto('http://127.0.0.1:4175'+u,{waitUntil:'networkidle'});
      await page.evaluate(async()=>{await new Promise(r=>{let y=0;const t=setInterval(()=>{y+=700;scrollTo(0,y);if(y>document.body.scrollHeight){clearInterval(t);r();}},50);});});
      await page.waitForTimeout(800); await page.evaluate(()=>scrollTo(0,0)); await page.waitForTimeout(300);
      await page.screenshot({path:`/tmp/cr-${n}.png`, fullPage: n!=='ind'});
    }
  } else {
    await page.goto('http://127.0.0.1:4175/',{waitUntil:'networkidle'});
    await page.waitForTimeout(600);
    await page.screenshot({path:'/tmp/cr-mobile.png'});
  }
  await page.close();
}
await browser.close(); server.close();
console.log('overflow:', overflow.length?overflow.join(' | '):'none');
console.log('h1 issues:', missingH1.length?missingH1.join(' | '):'none');
console.log('broken internal links:', badLinks.size?[...badLinks].join(' | '):'none');
console.log('js errors:', errors.length?errors.join('\n'):'none');
