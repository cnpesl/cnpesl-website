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
