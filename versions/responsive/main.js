(function () {
  var root = document.documentElement;
  root.classList.add('js-ready');

  var toggle = document.getElementById('mnav-toggle');
  var panel = document.getElementById('mnav-panel');
  var desktopNavLinks = document.querySelectorAll('.main-nav a[href^="#"]');
  var sectionMap = {};

  desktopNavLinks.forEach(function (link) {
    var id = link.getAttribute('href').slice(1);
    if (id) sectionMap[id] = link;
  });

  function setMenuOpen(open) {
    if (!panel || !toggle) return;
    panel.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
  }

  if (toggle && panel) {
    toggle.addEventListener('click', function () {
      setMenuOpen(!panel.classList.contains('open'));
    });

    panel.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        setMenuOpen(false);
      });
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel.classList.contains('open')) {
        setMenuOpen(false);
        toggle.focus();
      }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth > 960 && panel.classList.contains('open')) {
        setMenuOpen(false);
      }
    });
  }

  // Smooth logo scroll-to-top without leftover #hash
  document.querySelectorAll('.nav-home').forEach(function (logoLink) {
    logoLink.addEventListener('click', function (e) {
      e.preventDefault();
      setMenuOpen(false);
      window.scrollTo({ top: 0, behavior: 'smooth' });
      if (location.hash) {
        history.replaceState(null, '', location.pathname + location.search);
      }
    });
  });

  // Active navigation indicator + scroll reveal
  var reducedMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var revealEls = document.querySelectorAll('.reveal');

  if ('IntersectionObserver' in window) {
    if (reducedMotion) {
      revealEls.forEach(function (el) { el.classList.add('is-visible'); });
    } else {
      var revealObserver = new IntersectionObserver(function (entries, observer) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

      revealEls.forEach(function (el) {
        revealObserver.observe(el);
      });
    }

    var activeObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var id = entry.target.id;
        desktopNavLinks.forEach(function (link) {
          link.classList.toggle('is-active', link === sectionMap[id]);
        });
      });
    }, { rootMargin: '-35% 0px -55% 0px', threshold: 0 });

    Object.keys(sectionMap).forEach(function (id) {
      var sec = document.getElementById(id);
      if (sec) activeObserver.observe(sec);
    });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-visible'); });
  }
})();
