// CNP site: mobile menu and footer year
(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }
  var y = document.querySelectorAll('[data-year]');
  for (var i = 0; i < y.length; i++) y[i].textContent = new Date().getFullYear();
})();

// Project videos: load the YouTube player only when someone presses play
(function () {
  var v = document.querySelectorAll('.vid[data-yt]');
  for (var i = 0; i < v.length; i++) v[i].addEventListener('click', function () {
    var d = document.createElement('div'), f = document.createElement('iframe');
    d.className = 'vid';
    f.src = 'https://www.youtube-nocookie.com/embed/' + this.getAttribute('data-yt') + '?autoplay=1&rel=0';
    f.title = this.getAttribute('data-title');
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    d.appendChild(f);
    this.parentNode.replaceChild(d, this);
    f.focus();
  });
})();

// Enquiry form: send without leaving the page, keep what was typed if it fails
(function () {
  var form = document.querySelector('form.form');
  if (!form) return;
  var status = form.querySelector('.form-status');
  var button = form.querySelector('button[type="submit"]');
  var started = Date.now();
  var fail = 'Sorry, your enquiry could not be sent. Please email office@cnpesl.com or call +234 806 909 4133.';
  var msgs = {
    invalid: 'Please check your name, email address and message, then try again.',
    limit: 'We have received several messages from you in the last hour. Please email office@cnpesl.com or call +234 806 909 4133.',
    failed: fail
  };
  var q = new URLSearchParams(location.search);
  var svc = q.get('service');
  var sel = form.querySelector('select[name="service"]');
  if (svc && sel && sel.querySelector('option[value="' + svc.replace(/[^a-z-]/g, '') + '"]')) sel.value = svc;
  if (q.get('enquiry') && msgs[q.get('enquiry')]) { status.textContent = msgs[q.get('enquiry')]; status.className = 'form-status err'; }

  function say(text, cls) { status.textContent = text; status.className = 'form-status ' + cls; }

  form.addEventListener('submit', function (e) {
    form.elements.elapsed.value = String(Date.now() - started);
    if (!window.fetch || !window.FormData) return;
    e.preventDefault();
    button.disabled = true;
    say('Sending...', '');
    fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json().catch(function () { return { ok: false, code: 'failed' }; }); })
      .then(function (d) {
        if (d.ok) {
          form.reset();
          say('Thank you. Your enquiry has reached our office and an engineer will reply.', 'ok');
        } else {
          say(msgs[d.code] || fail, 'err');
        }
      })
      .catch(function () { say(fail, 'err'); })
      .then(function () { button.disabled = false; });
  });
})();
