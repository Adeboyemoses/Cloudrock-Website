import { chromium } from 'playwright';
import fs from 'fs';
const logo = 'data:image/png;base64,' + fs.readFileSync('assets/cloudrock-logo.png').toString('base64');
const b = await chromium.launch({ executablePath:'/opt/pw-browsers/chromium-1194/chrome-linux/chrome' });
const p = await b.newPage({ viewport:{width:1200,height:630} });
await p.setContent(`<html><body style="margin:0;width:1200px;height:630px;background:
linear-gradient(160deg,#FFFFFF 0%,#F7F8FA 60%,#EFF1F5 100%);
font-family:Helvetica,Arial,sans-serif;color:#0B1220;position:relative;overflow:hidden">
<div style="position:absolute;top:-160px;right:-120px;width:640px;height:640px;border-radius:50%;
background:radial-gradient(circle,rgba(255,105,0,.14),rgba(0,74,173,.07) 45%,transparent 70%)"></div>
<svg style="position:absolute;inset:0;opacity:.5" width="1200" height="630">
  <defs><pattern id="g" width="64" height="64" patternUnits="userSpaceOnUse">
    <path d="M64 0H0v64" fill="none" stroke="#EDF0F4" stroke-width="1"/></pattern></defs>
  <rect width="1200" height="630" fill="url(#g)"/>
</svg>
<div style="position:relative;padding:60px 70px;height:630px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box">
  <img src="${logo}" style="height:44px;width:auto;align-self:flex-start">
  <div>
    <div style="font-family:monospace;font-size:14px;letter-spacing:.22em;color:#FF6900;margin-bottom:22px">ERPNEXT &amp; ZOHO PARTNER &middot; LAGOS</div>
    <div style="font-size:50px;font-weight:700;line-height:1.1;letter-spacing:-.03em;max-width:20ch">Get off spreadsheets. Onto a system that matches how you actually work.</div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;font-size:16px;color:#6B7684;border-top:1px solid #E3E7EC;padding-top:22px">
    <div>Implementation &middot; Cloud &middot; Consulting</div>
    <div style="font-family:monospace;letter-spacing:.08em">cloudrock.ng</div>
  </div>
</div></body></html>`);
await p.waitForTimeout(500);
await p.screenshot({ path:'assets/og-cover.png' });
await b.close();
