/* ══════════════════════════════════════════════════════════════
   Cloudrock Technologies — cloudrock.ng
   No dependencies. Every enhancement degrades to a working page.
   ══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var coarse = window.matchMedia('(hover: none)').matches;

  /* ── 1. Header state ──────────────────────────────────────── */
  var hdr = document.getElementById('hdr');
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle('is-stuck', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ── 2. Desktop dropdowns ─────────────────────────────────── */
  var menus = document.querySelectorAll('.has-menu');
  var closeAll = function (except) {
    menus.forEach(function (m) {
      if (m === except) return;
      m.setAttribute('aria-expanded', 'false');
      m.querySelector('button').setAttribute('aria-expanded', 'false');
      m.querySelector('.submenu').classList.remove('is-open');
    });
  };

  menus.forEach(function (m) {
    var btn = m.querySelector('button');
    var panel = m.querySelector('.submenu');
    var hoverTimer;

    var open = function () {
      clearTimeout(hoverTimer);
      closeAll(m);
      m.setAttribute('aria-expanded', 'true');
      btn.setAttribute('aria-expanded', 'true');
      panel.classList.add('is-open');
    };
    var close = function () {
      m.setAttribute('aria-expanded', 'false');
      btn.setAttribute('aria-expanded', 'false');
      panel.classList.remove('is-open');
    };

    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      panel.classList.contains('is-open') ? close() : open();
    });

    if (!coarse) {
      m.addEventListener('pointerenter', open);
      m.addEventListener('pointerleave', function () { hoverTimer = setTimeout(close, 120); });
    }

    m.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); btn.focus(); }
    });
  });

  document.addEventListener('click', function () { closeAll(null); });

  /* ── 3. Mobile nav ────────────────────────────────────────── */
  var burger = document.getElementById('burger');
  var mobnav = document.getElementById('mobnav');
  if (burger && mobnav && hdr) {
    burger.addEventListener('click', function () {
      var open = hdr.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      mobnav.hidden = !open;
    });
    mobnav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        hdr.classList.remove('is-open');
        burger.setAttribute('aria-expanded', 'false');
        mobnav.hidden = true;
      }
    });
  }

  /* ── 4. Reveals ───────────────────────────────────────────── */
  var risers = document.querySelectorAll('.rise');
  if (!('IntersectionObserver' in window) || reduced) {
    risers.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    risers.forEach(function (el) { io.observe(el); });
    requestAnimationFrame(function () {
      document.querySelectorAll('.hero .rise, .phero .rise').forEach(function (el) {
        el.classList.add('in');
      });
    });
  }

  /* ── 5. Prefer self-hosted images when present ────────────── */
  document.querySelectorAll('img[data-local]').forEach(function (im) {
    var local = im.getAttribute('data-local');
    var probe = new Image();
    probe.onload = function () { im.src = local; };
    probe.src = local;
    im.addEventListener('error', function () { im.style.visibility = 'hidden'; });
  });

  /* ── 6. Hero film: fades in over the still, loops quietly ──
     The still image is the real first paint. The film only
     replaces it once it can actually play. */
  var video = document.getElementById('heroVideo');
  if (video && !reduced && !coarse && window.innerWidth > 900) {
    var start = function () {
      video.classList.add('is-ready');
      var p = video.play();
      if (p && p.catch) p.catch(function () { video.classList.remove('is-ready'); });
    };
    video.addEventListener('canplaythrough', start, { once: true });
    video.addEventListener('error', function () { video.remove(); }, true);
    // Only fetch the film once the hero is actually on screen.
    if ('IntersectionObserver' in window) {
      var vio = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (e.isIntersecting) { video.preload = 'auto'; video.load(); vio.disconnect(); }
        });
      }, { threshold: 0.25 });
      vio.observe(video);
    } else {
      video.preload = 'auto';
      video.load();
    }
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) video.pause();
      else if (video.classList.contains('is-ready')) video.play().catch(function () {});
    });
  }

  /* ── 7. Counters ──────────────────────────────────────────── */
  var nums = document.querySelectorAll('[data-count]');
  if (nums.length && 'IntersectionObserver' in window && !reduced) {
    var nio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var el = e.target;
        nio.unobserve(el);
        var to = parseFloat(el.getAttribute('data-count'));
        var t0 = performance.now();
        (function step(now) {
          var p = Math.min(1, (now - t0) / 1000);
          el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
          if (p < 1) requestAnimationFrame(step);
          else el.textContent = to;
        })(t0);
      });
    }, { threshold: 0.6 });
    nums.forEach(function (n) { nio.observe(n); });
  }

  /* ── 8. Contact form ──────────────────────────────────────── */
  var form = document.getElementById('contactForm');
  if (form) {
    var status = document.getElementById('status');
    var loadedAt = document.getElementById('loadedAt');
    if (loadedAt) loadedAt.value = String(Date.now());
    var btn = document.getElementById('submitBtn');
    var emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var turnstileField = form.querySelector('[name="cf-turnstile-response"]');
      var data = {
        name: form.name.value.trim(),
        company: form.company.value.trim(),
        email: form.email.value.trim(),
        phone: form.phone.value.trim(),
        interest: form.interest.value,
        message: form.message.value.trim(),
        cr_reference: (form.cr_reference && form.cr_reference.value) || '',
        loaded_at: loadedAt ? loadedAt.value : '',
        'cf-turnstile-response': turnstileField ? turnstileField.value : '',
        source: 'cloudrock.ng'
      };

      status.classList.remove('err');
      form.email.classList.remove('err');
      form.message.classList.remove('err');

      if (!data.name) { status.classList.add('err'); status.textContent = 'Please tell us your name.'; form.name.focus(); return; }
      if (!emailOk.test(data.email)) {
        form.email.classList.add('err'); status.classList.add('err');
        status.textContent = 'That email address does not look right.';
        form.email.focus(); return;
      }
      if (data.message.length < 10) {
        form.message.classList.add('err'); status.classList.add('err');
        status.textContent = 'A sentence or two about the problem helps us reply usefully.';
        form.message.focus(); return;
      }

      btn.disabled = true;
      status.textContent = 'Sending...';

      fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) {
        if (r.ok) return r.json().catch(function () { return {}; });
        return r.json().catch(function () { return {}; }).then(function (b) {
          var e = new Error('rejected');
          if (b.error === 'challenge_failed' || b.error === 'challenge_required') {
            e.friendly = 'Please complete the verification check and try again.';
          } else if (b.error === 'rate_limited') {
            e.friendly = 'That is a few messages in a short time. Please try again later, or email connect@cloudrock.ng.';
          } else if (b.error === 'too_many_links') {
            e.friendly = 'Please remove the links from your message and try again.';
          }
          throw e;
        });
      }).then(function () {
        form.innerHTML =
          '<div class="form__done">' +
          '<div class="mark"><svg viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5"/></svg></div>' +
          '<h3>Message received</h3>' +
          '<p>Thank you. We read every message and will come back to you within one working day.</p>' +
          '</div>';
      }).catch(function (err) {
        btn.disabled = false;
        status.classList.add('err');
        status.textContent = err && err.friendly
          ? err.friendly
          : 'Could not send just now. Please email connect@cloudrock.ng directly.';
        // A used Turnstile token cannot be replayed, so reset it for the retry.
        if (window.turnstile && typeof window.turnstile.reset === 'function') {
          try { window.turnstile.reset(); } catch (e) {}
        }
      });
    });
  }

  /* ── 9. Year ──────────────────────────────────────────────── */
  var yr = document.getElementById('year');
  if (yr) yr.textContent = String(new Date().getFullYear());
})();
