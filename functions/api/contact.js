/**
 * Cloudflare Pages Function - /api/contact
 *
 * POST { name, company, email, phone, interest, message, source }
 * GET  ?check=1   binding health check (booleans only)
 *
 * Bindings (Pages > Settings > Variables and Secrets). All optional.
 *
 *   ENQUIRY_KV       KV namespace. Stores enquiry:<iso-ts>:<email>
 *   ENQUIRY_WEBHOOK  Secret. Any URL that accepts a JSON POST.
 *
 *   ZEPTO_TOKEN      Secret. ZeptoMail Send Mail token.
 *   MAIL_FROM        Verified sender, e.g. noreply@cloudrock.ng
 *   MAIL_TO          Where enquiries land, e.g. connect@cloudrock.ng
 *   MAIL_FROM_NAME   Defaults to "Cloudrock Technologies".
 *   ZEPTO_HOST       api.zeptomail.com (default), .eu or .in
 *   MAIL_CONFIRM=off Skip the acknowledgement to the sender.
 *
 *   TURNSTILE_SECRET Secret. Cloudflare Turnstile secret key. When set, every
 *                    submission must carry a valid token. When unset, the
 *                    silent checks below still apply.
 *   ALLOWED_ORIGIN   Optional. Defaults to the request's own origin.
 *   RATE_MAX         Optional. Submissions per IP per hour. Default 5.
 *
 * Anti-abuse, in the order it runs:
 *   1. Origin check      - blocks naive off-site POSTs
 *   2. Honeypot          - a field people never see and scripts fill in
 *   3. Submission timing - a form completed in under 3 seconds is not a person
 *   4. Turnstile         - when configured
 *   5. Rate limit        - per IP per hour, via KV
 *   6. Content heuristics- link-stuffed messages are rejected
 * Checks 2 and 3 return 200 and silently discard, so bots get no signal.
 */

const JSON_HEADERS = { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' };
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

const INTEREST = {
  erpnext: 'ERPNext implementation',
  zoho: 'Zoho Workplace',
  azure: 'Microsoft Azure / cloud',
  consulting: 'Digital consulting / process review',
  support: 'Support for an existing system',
  other: 'Something else'
};

export async function onRequestPost(context) {
  const { request, env, waitUntil } = context;

  let body;
  try { body = await request.json(); }
  catch { return json({ ok: false, error: 'invalid_json' }, 400); }

  const clean = (v, n) => String(v || '').trim().slice(0, n);
  const record = {
    name: clean(body.name, 120),
    company: clean(body.company, 160),
    email: clean(body.email, 254).toLowerCase(),
    phone: clean(body.phone, 40),
    interest: Object.prototype.hasOwnProperty.call(INTEREST, body.interest) ? body.interest : 'other',
    message: clean(body.message, 4000),
    source: clean(body.source, 64) || 'cloudrock.ng',
    country: request.headers.get('cf-ipcountry') || null,
    ts: new Date().toISOString()
  };

  // ── 1. Origin ──────────────────────────────────────────────
  const origin = request.headers.get('origin');
  const expected = env.ALLOWED_ORIGIN || new URL(request.url).origin;
  if (origin && origin !== expected) {
    return json({ ok: false, error: 'bad_origin' }, 403);
  }

  // ── 2. Honeypot ────────────────────────────────────────────
  // Anything in `cr_reference` means a script filled the form. Answer 200 so the
  // bot records a success and does not come back to probe for the real check.
  if (String(body.cr_reference || '').trim() !== '') {
    return json({ ok: true, received: true });
  }

  // ── 3. Timing ──────────────────────────────────────────────
  const loadedAt = Number(body.loaded_at || 0);
  const elapsed = loadedAt > 0 ? Date.now() - loadedAt : null;
  if (elapsed !== null && (elapsed < 3000 || elapsed > 86400000)) {
    return json({ ok: true, received: true });
  }

  // ── 4. Field validation ────────────────────────────────────
  if (!record.name) return json({ ok: false, error: 'name_required' }, 400);
  if (!EMAIL.test(record.email)) return json({ ok: false, error: 'invalid_email' }, 400);
  if (record.message.length < 10) return json({ ok: false, error: 'message_too_short' }, 400);

  // ── 5. Turnstile ───────────────────────────────────────────
  if (env.TURNSTILE_SECRET) {
    const token = String(body['cf-turnstile-response'] || '');
    if (!token) return json({ ok: false, error: 'challenge_required' }, 400);

    const form = new FormData();
    form.append('secret', env.TURNSTILE_SECRET);
    form.append('response', token);
    const ip = request.headers.get('cf-connecting-ip');
    if (ip) form.append('remoteip', ip);

    let outcome = { success: false };
    try {
      const res = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify',
        { method: 'POST', body: form });
      outcome = await res.json();
    } catch (err) {
      console.error('turnstile unreachable', err);
      // Fail open rather than lose a real enquiry to a network blip.
      outcome = { success: true, note: 'verification_unreachable' };
    }
    if (!outcome.success) {
      console.warn('turnstile rejected', outcome['error-codes']);
      return json({ ok: false, error: 'challenge_failed' }, 403);
    }
  }

  // ── 6. Rate limit, per IP per hour ─────────────────────────
  const ip = request.headers.get('cf-connecting-ip') || 'unknown';
  const max = Number(env.RATE_MAX || 5);
  if (env.ENQUIRY_KV && ip !== 'unknown') {
    const key = `rl:${ip}`;
    try {
      const seen = Number((await env.ENQUIRY_KV.get(key)) || 0);
      if (seen >= max) return json({ ok: false, error: 'rate_limited' }, 429);
      await env.ENQUIRY_KV.put(key, String(seen + 1), { expirationTtl: 3600 });
    } catch (err) {
      console.error('rate limit check failed', err);
    }
  }

  // ── 7. Content heuristics ──────────────────────────────────
  const links = (record.message.match(/https?:\/\/|www\./gi) || []).length;
  if (links > 3) return json({ ok: false, error: 'too_many_links' }, 400);
  record.links = links;
  record.suspect = links > 0;

  if (env.ENQUIRY_KV) {
    try {
      await env.ENQUIRY_KV.put(`enquiry:${record.ts}:${record.email}`, JSON.stringify(record));
    } catch (err) {
      console.error('kv put failed', err);
    }
  }

  const after = Promise.allSettled([
    postWebhook(env, record),
    sendInternalAlert(env, record),
    sendAcknowledgement(env, record)
  ]);
  if (typeof waitUntil === 'function') waitUntil(after);
  else await after;

  return json({ ok: true, received: true });
}

async function postWebhook(env, record) {
  if (!env.ENQUIRY_WEBHOOK) return;
  await fetch(env.ENQUIRY_WEBHOOK, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      text: `New cloudrock.ng enquiry: ${record.name}${record.company ? ' (' + record.company + ')' : ''} - ${INTEREST[record.interest]}`,
      record
    })
  });
}

async function sendInternalAlert(env, record) {
  if (!mailReady(env) || !env.MAIL_TO) return;

  const rows = [
    ['Name', record.name],
    ['Company', record.company || '-'],
    ['Email', record.email],
    ['Phone', record.phone || '-'],
    ['Interest', INTEREST[record.interest]],
    ['Country', record.country || 'unknown'],
    ['Time (UTC)', record.ts]
  ];

  await zepto(env, {
    to: env.MAIL_TO,
    subject: `${record.suspect ? '[check] ' : ''}Enquiry: ${record.name}${record.company ? ' - ' + record.company : ''} (${INTEREST[record.interest]})`,
    html: shell('New website enquiry',
      `<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;font-size:14px">
         ${rows.map(([k, v]) => `
         <tr>
           <td style="padding:9px 0;color:#6B7684;width:110px;border-bottom:1px solid #E3E7EC;vertical-align:top">${esc(k)}</td>
           <td style="padding:9px 0;color:#0B1220;font-weight:600;border-bottom:1px solid #E3E7EC">${esc(v)}</td>
         </tr>`).join('')}
       </table>
       <h2 style="margin:26px 0 10px;font-size:15px;color:#0B1220">Message</h2>
       <p style="margin:0;font-size:14px;color:#3D4859;white-space:pre-wrap">${esc(record.message)}</p>
       <p style="margin:24px 0 0;font-size:13px;color:#6B7684">Reply straight to this message to reach them.</p>`),
    text: `New cloudrock.ng enquiry\n\n${rows.map(([k, v]) => `${k}: ${v}`).join('\n')}\n\nMessage:\n${record.message}`,
    replyTo: record.email
  });
}

async function sendAcknowledgement(env, record) {
  if (!mailReady(env)) return;
  if (String(env.MAIL_CONFIRM || '').toLowerCase() === 'off') return;

  await zepto(env, {
    to: record.email,
    subject: 'We have your message - Cloudrock Technologies',
    html: shell('Thanks for getting in touch',
      `<p style="margin:0 0 18px;font-size:15px;color:#3D4859">Hello ${esc(record.name.split(' ')[0])},</p>
       <p style="margin:0 0 18px;font-size:15px;color:#3D4859">
         Thank you for contacting Cloudrock. Your message has reached the team and someone will
         come back to you within one working day.
       </p>
       <p style="margin:0 0 18px;font-size:15px;color:#3D4859">
         If it is useful in the meantime, our discovery questionnaire is the fastest route to a
         realistic scope and price. It covers how many entities and locations you run, which bank
         accounts need reconciliation, and where your process differs from what the software
         assumes. Reply to this email and we will send it over.
       </p>
       <p style="margin:0;font-size:15px;color:#3D4859">The Cloudrock team</p>`),
    text:
      `Hello ${record.name.split(' ')[0]},\n\n` +
      'Thank you for contacting Cloudrock. Your message has reached the team and someone will ' +
      'come back to you within one working day.\n\n' +
      'If it is useful in the meantime, our discovery questionnaire is the fastest route to a ' +
      'realistic scope and price. Reply to this email and we will send it over.\n\n' +
      'The Cloudrock team\ncloudrock.ng'
  });
}

function mailReady(env) { return Boolean(env.ZEPTO_TOKEN && env.MAIL_FROM); }

async function zepto(env, { to, subject, html, text, replyTo }) {
  const host = env.ZEPTO_HOST || 'api.zeptomail.com';
  const raw = String(env.ZEPTO_TOKEN).trim();
  const auth = raw.startsWith('Zoho-enczapikey') ? raw : `Zoho-enczapikey ${raw}`;

  const payload = {
    from: { address: env.MAIL_FROM, name: env.MAIL_FROM_NAME || 'Cloudrock Technologies' },
    to: [{ email_address: { address: to } }],
    subject,
    htmlbody: html,
    textbody: text
  };
  if (replyTo) payload.reply_to = [{ address: replyTo }];

  const res = await fetch(`https://${host}/v1.1/email`, {
    method: 'POST',
    headers: { Authorization: auth, 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(payload)
  });
  if (!res.ok) console.error('zeptomail', res.status, await res.text().catch(() => ''));
  return res.ok;
}

function shell(heading, inner) {
  return `<!doctype html><html><body style="margin:0;padding:0;background:#F7F8FA">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F7F8FA;padding:32px 16px">
<tr><td align="center">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:580px;background:#ffffff;border-radius:16px;overflow:hidden;border:1px solid #E3E7EC;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif">
    <tr><td style="padding:24px 28px;border-bottom:1px solid #E3E7EC">
      <span style="font-size:18px;font-weight:700;letter-spacing:-.02em;color:#004AAD">CLOUD<span style="color:#FF6900">ROCK</span></span>
    </td></tr>
    <tr><td style="padding:30px 28px">
      <h1 style="margin:0 0 20px;font-size:21px;line-height:1.25;color:#0B1220;letter-spacing:-.02em">${esc(heading)}</h1>
      ${inner}
    </td></tr>
    <tr><td style="padding:18px 28px;border-top:1px solid #E3E7EC;font-size:12px;color:#6B7684">
      Cloudrock Technologies &middot; Alausa, Ikeja, Lagos &middot; cloudrock.ng
    </td></tr>
  </table>
</td></tr></table></body></html>`;
}

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => (
    { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]
  ));
}

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  if (url.searchParams.get('check') !== '1') {
    return json({ ok: false, error: 'method_not_allowed' }, 405);
  }

  const kv = { bound: Boolean(env.ENQUIRY_KV), readable: false, entries: null };
  if (kv.bound) {
    try {
      const list = await env.ENQUIRY_KV.list({ prefix: 'enquiry:', limit: 1000 });
      kv.readable = true;
      kv.entries = list.keys.length;
    } catch { kv.readable = false; }
  }

  const mail = {
    token: Boolean(env.ZEPTO_TOKEN),
    from: env.MAIL_FROM ? String(env.MAIL_FROM) : null,
    to: env.MAIL_TO ? String(env.MAIL_TO) : null,
    host: env.ZEPTO_HOST || 'api.zeptomail.com',
    acknowledgement: String(env.MAIL_CONFIRM || '').toLowerCase() !== 'off'
  };
  mail.ready = mailReady(env);
  mail.alerting = mail.ready && Boolean(env.MAIL_TO);

  const protection = {
    turnstile: Boolean(env.TURNSTILE_SECRET),
    honeypot: true,
    timing: true,
    origin_lock: env.ALLOWED_ORIGIN || 'request origin',
    rate_limit: kv.bound ? `${Number(env.RATE_MAX || 5)}/hour/IP` : 'off (needs ENQUIRY_KV)'
  };

  return json({
    ok: true, function: 'live', kv, protection,
    webhook: { bound: Boolean(env.ENQUIRY_WEBHOOK) },
    mail,
    storing: kv.readable || Boolean(env.ENQUIRY_WEBHOOK)
  });
}

export function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: {
      Allow: 'POST, GET, OPTIONS',
      'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type'
    }
  });
}

export function onRequest() {
  return json({ ok: false, error: 'method_not_allowed' }, 405);
}

function json(payload, status = 200) {
  return new Response(JSON.stringify(payload), { status, headers: JSON_HEADERS });
}
