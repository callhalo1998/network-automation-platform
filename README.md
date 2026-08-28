# Network Operations Platform — portfolio site

A single-page portfolio for the network operations platform: topology discovery,
SNMP monitoring, firewall policy visualisation with packet-path tracing, traffic
flow analytics, config backup and diffing, scheduled automation, session
auditing and fleet-wide config search.

Plain HTML, CSS and JavaScript. No build step, no framework, no CDN — it works
offline and deploys anywhere that serves static files.

```
.
├── index.html                          the whole page
├── assets/
│   ├── css/style.css                   hand-written, dark + light themes
│   ├── js/main.js                       theme toggle, scroll reveal, lightbox
│   └── img/
│       ├── architecture.svg             system diagram (the only drawn image)
│       └── screens/                     14 redacted product screenshots
├── tools/redact.py                     the screenshot redaction script
├── .github/workflows/pages.yml         optional auto-deploy to GitHub Pages
└── .nojekyll                           stop Pages from running Jekyll
```

Contact details are already filled in (TAMTRAN, e-mail, LinkedIn).

**One thing to set after your first deploy.** Link previews need an absolute
URL, so `index.html` has two `YOUR_SITE_URL` placeholders in the `og:` tags near
the top. Once you know your address:

```bash
sed -i 's|YOUR_SITE_URL|https://<you>.github.io/<repo>|g' index.html
grep -n YOUR_SITE_URL index.html      # should print nothing
```

Without this the site works perfectly — only the thumbnail that appears when you
paste the link into LinkedIn or Slack is missing.

---

## The screenshots

All 14 images in `assets/img/screens/` are screenshots of the running system,
redacted in the pixels. Only `assets/img/architecture.svg` is drawn by hand.

**Do not copy a raw screenshot into that folder by hand.** Use the script, which
holds the redaction spec for every image:

```bash
pip install pillow
python3 tools/redact.py
```

To add one: put the file somewhere, add its folder to `SOURCES`, then add an
entry to `REDACTIONS` listing the regions to remove as fractions of the image
width and height — `(x0, y0, x1, y1)` from the top-left. Four tools are
available, and choosing the right one matters:

| Type | What it does | Use it for |
|---|---|---|
| `crop` | cuts the region away | offending content at an edge — nothing is left to recover |
| `block` | solid fill sampled from the background | logos and wordmarks, recognisable from shape and colour even when blurred |
| `hard` | downsample 8× then blur | discrete blocks of text: hostnames, addresses, user names |
| `soft` | blur only | whole canvases, where the icons and edges are the point and labels are scattered through them |

Then **look at the output before publishing**. Do not assume a rectangle landed
where you meant — three of the boxes in this file were wrong on the first pass
and left readable text behind.

## What must never appear in these images

Removed from every screenshot currently in the repo, and to remove from any you
add:

- device hostnames and internal FQDNs
- management IP addresses and MAC addresses
- SNMP community strings
- user names and e-mail addresses
- employer branding, tenant names, internal product names
- third-party partner and customer brand marks
- raw device configuration text (VLANs, AAA lines, firmware strings)

Kept, because it is not identifying and it is what makes the work legible:
aggregate counts, chart shapes, the UI itself, generic vendor and model names.

The redaction downsamples each region 8× and then blurs it, which is not
reversible. This matters because the repository is public: a CSS blur would
leave the readable original one right-click away.

The topology screenshot needed more than blurring: its right-hand strip carried
the wordmarks of named partner organisations and the names of the tunnels
reaching them. That discloses a customer's external connectivity relationships,
so the strip was cropped off rather than covered.

---

## Preview locally

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Opening `index.html` with `file://` also works.

---

## Deploy to GitHub Pages

```bash
git init
git add .
git commit -m "Portfolio: network operations platform"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

Then either:

**Option A — serve the branch.** Repository → *Settings* → *Pages* → Source:
**Deploy from a branch**, branch `main`, folder `/ (root)`. Live at
`https://<you>.github.io/<repo>/` within a minute or two.

**Option B — use the workflow.** *Settings* → *Pages* → Source:
**GitHub Actions**. `.github/workflows/pages.yml` publishes on every push to
`main`.

Netlify, Vercel, Cloudflare Pages and S3 also work with no configuration: there
is no build command and the publish directory is the repository root.

---

## Editing the content

- **Feature cards** are in `index.html` under `<div class="features">`. Each is
  an `<article class="feature">` carrying a `data-gallery` key.
- **Lightbox images and captions** are in the `GALLERIES` object at the top of
  `assets/js/main.js`. The key must match the card's `data-open` value.
- **Colours** are CSS custom properties at the top of `assets/css/style.css`;
  the light theme overrides them under `html[data-theme="light"]`.

To add a feature: copy a card, give it a new key, add the matching `GALLERIES`
entry, and put the redacted image in `assets/img/screens/`.

### Claims to keep honest

Two numbers appear in the hero and the *At a glance* card: **100+ devices**,
**30+ engineers**, **~10% of the team's workload removed**. An interviewer will
ask how the 10% was measured, so be ready with the answer. If any figure changes,
update it in `index.html` — it appears in the `stats` block and in the story
section.

---

## Accessibility and browser support

Semantic landmarks, a skip link, visible focus rings, alt text on every image,
a keyboard-navigable lightbox (arrow keys, `Esc`, focus trap and restore), and
`prefers-reduced-motion` support. The theme is applied before first paint, so
there is no flash. Works in current Chrome, Firefox, Safari and Edge.
