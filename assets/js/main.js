/* =========================================================================
   Network Operations Platform — portfolio behaviour
   Theme toggle, scroll reveal, and an accessible image lightbox.
   No dependencies.
   ====================================================================== */
(function () {
  'use strict';

  var S = 'assets/img/screens/';

  /* ── Gallery content ─────────────────────────────────────────────── */
  var GALLERIES = {
    firewall: {
      title: 'Firewall policy visualisation',
      images: [{
        src: S + 'firewall-policy.png',
        alt: 'Firewall policy view: a macro topology canvas of virtual contexts and their interfaces, with a side panel running a packet-path lookup that returns an allowed verdict and lists the matching hops.',
        caption: 'A live packet-path lookup. Give it a source, a destination, a protocol and a port, and the right panel walks the packet through each virtual context — translation, route, matching policy — down to the delivery verdict. Interface names, addresses, policy names and the appliance identity are redacted.'
      }]
    },

    flow: {
      title: 'Traffic flow analytics',
      images: [{
        src: S + 'network-flow.png',
        alt: 'Traffic flow view: a query bar and filters over a sankey diagram of client-to-server conversations by service, with client and server rankings by bytes, packets and flow records down each side.',
        caption: 'NetFlow exported by the devices, collected into an indexed store and queried here: who talked to whom, over which service, and how much. Host addresses, internal names and the tenant mark are redacted; the service labels and traffic shape are real.'
      }]
    },

    topology: {
      title: 'Topology that keeps itself current',
      images: [
        {
          src: S + 'topology-main.png',
          alt: 'Network topology canvas showing two grouped site zones, each built around a firewall, with switches, access points, hypervisor hosts and dashed tunnel links fanning out to external endpoints.',
          caption: 'Two site zones drawn from LLDP and CDP neighbour tables: firewalls, switches, access points and hypervisor hosts, with dashed lines for the tunnels leaving each site. Every device label is redacted, and the strip naming the external endpoints has been cropped out entirely.'
        },
        {
          src: S + 'topology-snapshot.png',
          alt: 'Topology canvas with one node selected and a device detail panel docked beneath showing uptime, device and connection information, system description and performance.',
          caption: 'Selecting a node opens its SNMP profile as a split below the canvas, so the map does not disappear behind a modal.'
        }
      ]
    },

    inventory: {
      title: 'Inventory that comes from the devices',
      images: [
        {
          src: S + 'asset-inventory.png',
          alt: 'Inventory dashboard with charts for devices by vendor, model and operating system, plus a seven-day task performance chart.',
          caption: 'Inventory composition built from SNMP responses, so it cannot drift the way a spreadsheet does.'
        },
        {
          src: S + 'asset-details.png',
          alt: 'Device detail page showing uptime, basic information, connection information, SNMP status, and a searchable table of network interfaces.',
          caption: 'Per-device view: identity, reachability, polling state and a live interface table. Name, addresses, MACs and the SNMP community are redacted.'
        }
      ]
    },

    bandwidth: {
      title: 'Live interface bandwidth',
      images: [{
        src: S + 'bandwidth-dashboard.png',
        alt: 'Bandwidth utilisation chart with download and upload series, current, average and maximum figures, and a packet rate chart below it.',
        caption: 'Interface counters polled on a short interval, converted to rates and streamed to the chart, with a packet breakdown underneath.'
      }]
    },

    discovery: {
      title: 'Subnet scanning and onboarding',
      images: [{
        src: S + 'discovery-results.png',
        alt: 'Table of discovered devices listing scanned addresses, open ports, login result and the SNMP response for each host.',
        caption: 'Sweep results: open ports plus an SNMP fingerprint per host, ready to review and adopt in bulk. Addresses and SNMP responses are redacted.'
      }]
    },

    automation: {
      title: 'Command templates on a schedule',
      images: [{
        src: S + 'automation-scheduler.png',
        alt: 'Schedule management screen with counts of total, active and recently executed schedules and a table of recurring jobs with intervals, last run times and status toggles.',
        caption: 'Schedules are defined in the UI rather than in code: pick a template, a target group and an interval.'
      }]
    },

    backup: {
      title: 'Config backup with real diffs',
      images: [{
        src: S + 'backup-diff.png',
        alt: 'Side-by-side comparison of two configuration backup runs with a legend for added, removed, modified and unchanged lines.',
        caption: 'Any two captures can be compared line by line. The configuration text itself is redacted here.'
      }]
    },

    search: {
      title: 'Search every config at once',
      images: [{
        src: S + 'search-regex.png',
        alt: 'Configuration search page with query controls, regex and case sensitivity options, and matching configuration excerpts with highlighted terms.',
        caption: 'One regex across every stored configuration, with matches shown in context and exportable as CSV. The matched lines are redacted.'
      }]
    },

    alerts: {
      title: 'Alerts with a scope',
      images: [{
        src: S + 'alerts-rules.png',
        alt: 'Alert rule editor showing rule name, alert type, active toggle, email and webhook notification settings and an alert scope section.',
        caption: 'A rule binds a condition to a delivery channel and a scope, so alerts reach the people who act on them.'
      }]
    },

    terminal: {
      title: 'Terminal in the browser',
      images: [{
        src: S + 'live-terminal.png',
        alt: 'A sandboxed Linux desktop session running in the browser next to the platform navigation, with a floating live-server status control.',
        caption: 'A disposable Linux environment in the browser for ad-hoc checks, alongside direct sessions to managed devices. Branding and the signed-in identity are redacted.'
      }]
    },

    audit: {
      title: 'Every session recorded',
      images: [{
        src: S + 'tracking-audit.png',
        alt: 'Terminal session log listing sessions by user and device with protocol, timestamp, duration and command count, one row expanded to show the commands executed.',
        caption: 'Because access is brokered by the platform, each session is attributable and the command transcript is kept. Users, devices and transcripts are redacted.'
      }]
    },

    devicedetail: {
      title: 'Detail without losing the map',
      images: [{
        src: S + 'topology-snapshot.png',
        alt: 'Topology canvas with a selected node and its device detail panel docked below, showing uptime, device information, connection information, system description and performance gauges.',
        caption: 'The detail panel is an in-flow split of the topology stage rather than an overlay, so the graph above stays visible and usable.'
      }]
    }
  };

  /* ── Theme ───────────────────────────────────────────────────────── */
  var toggle = document.getElementById('themeToggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
      document.documentElement.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch (e) {}
    });
  }

  /* ── Sticky nav border ───────────────────────────────────────────── */
  var nav = document.getElementById('nav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('is-stuck', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ── Reveal on scroll ────────────────────────────────────────────── */
  var revealables = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-in');
        io.unobserve(entry.target);
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ── Lightbox ────────────────────────────────────────────────────── */
  var lb       = document.getElementById('lightbox');
  var lbTitle  = document.getElementById('lbTitle');
  var lbImage  = document.getElementById('lbImage');
  var lbCap    = document.getElementById('lbCaption');
  var lbCount  = document.getElementById('lbCounter');
  var lbThumbs = document.getElementById('lbThumbs');
  var lbPrev   = document.getElementById('lbPrev');
  var lbNext   = document.getElementById('lbNext');
  var lbClose  = document.getElementById('lbClose');

  var current = null;   // gallery object
  var index   = 0;
  var opener  = null;   // element to restore focus to

  function render() {
    if (!current) return;
    var img = current.images[index];

    lbImage.src = img.src;
    lbImage.alt = img.alt;
    lbCap.textContent = img.caption;
    lbCount.textContent = (index + 1) + ' / ' + current.images.length;

    var many = current.images.length > 1;
    lbPrev.hidden = lbNext.hidden = !many;
    lbPrev.disabled = index === 0;
    lbNext.disabled = index === current.images.length - 1;

    Array.prototype.forEach.call(lbThumbs.children, function (btn, i) {
      btn.setAttribute('aria-current', String(i === index));
    });
  }

  function buildThumbs() {
    lbThumbs.innerHTML = '';
    if (current.images.length < 2) return;

    current.images.forEach(function (img, i) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.setAttribute('aria-label', 'Show image ' + (i + 1));
      var thumb = document.createElement('img');
      thumb.src = img.src;
      thumb.alt = '';
      btn.appendChild(thumb);
      btn.addEventListener('click', function () { index = i; render(); });
      lbThumbs.appendChild(btn);
    });
  }

  function open(key, trigger) {
    current = GALLERIES[key];
    if (!current) return;

    index = 0;
    opener = trigger || null;

    lbTitle.textContent = current.title;
    buildThumbs();
    render();

    lb.hidden = false;
    lb.classList.add('is-open');
    document.body.style.overflow = 'hidden';
    lbClose.focus();
  }

  function close() {
    lb.classList.remove('is-open');
    lb.hidden = true;
    document.body.style.overflow = '';
    lbImage.src = '';
    current = null;
    if (opener) { opener.focus(); opener = null; }
  }

  function step(delta) {
    if (!current) return;
    var next = index + delta;
    if (next < 0 || next >= current.images.length) return;
    index = next;
    render();
  }

  document.querySelectorAll('[data-open]').forEach(function (el) {
    el.addEventListener('click', function () { open(el.dataset.open, el); });
  });

  lbClose.addEventListener('click', close);
  lbPrev.addEventListener('click', function () { step(-1); });
  lbNext.addEventListener('click', function () { step(1); });

  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });

  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape')     { close(); }
    else if (e.key === 'ArrowLeft')  { step(-1); }
    else if (e.key === 'ArrowRight') { step(1); }
    else if (e.key === 'Tab') {
      // Keep focus inside the dialog while it is open.
      var focusable = lb.querySelectorAll('button:not([hidden]):not([disabled])');
      if (!focusable.length) return;
      var first = focusable[0];
      var last  = focusable[focusable.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* ── Footer year ─────────────────────────────────────────────────── */
  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
