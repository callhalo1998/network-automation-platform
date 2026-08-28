#!/usr/bin/env python3
"""
Copy product screenshots into the portfolio and REDACT them.

The redaction is applied to the pixels, not with CSS: the portfolio ships as a
public git repo, so a CSS blur would leave the readable original one right-click
away. Regions are given as fractions of width/height so they survive any
rescaling of the source.

Four region types. Choosing the right one matters:

  CROP  cuts the region away. Best when the offending content sits at an edge —
        nothing is left behind to recover.
  BLOCK solid fill, sampled from the surrounding background. For logos and
        wordmarks, which stay recognisable from shape and colour when blurred.
  HARD  downsample 8x, then blur. For discrete blocks of text — hostnames,
        addresses, community strings, user names. Not reversible.
  SOFT  blur only, at a radius that destroys small text but leaves large
        shapes. For whole canvases where the icons and edges are the point
        and the labels are scattered through them.

What must never survive into a published image: device hostnames and internal
FQDNs, management addresses, MAC addresses, SNMP community strings, user names
and e-mail addresses, employer or tenant branding, third-party partner brand
marks, and raw device configuration text.

Usage:  add the source folder to SOURCES, add an entry to REDACTIONS, run it,
        then LOOK AT THE OUTPUT before publishing — never assume a rectangle
        landed where you meant. Three of the boxes in this file were wrong on
        the first pass and left readable text behind.

Requires Pillow:  pip install pillow
"""

import os
from PIL import Image, ImageFilter

DST = "/home/u01/network-platform-portfolio/assets/img/screens"
MAX_W = 1600

# Where each source image comes from.
SOURCES = {
    "alerts-rules.png":         "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "asset-details.png":        "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "asset-inventory.png":      "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "backup-diff.png":          "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "bandwidth-dashboard.png":  "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "discovery-results.png":    "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "live-terminal.png":        "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "search-regex.png":         "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "Screenshot_12.png":        "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "topology-snapshot.png":    "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "tracking-audit.png":       "/opt/webmgmt-misp/portal/static_portal/assets/images/presentation",
    "firewallpoliy.png":        "/opt/misp/media/node_icons",
    "networkflow.png":          "/opt/misp/media/node_icons",
    "topology-image.png":       "/opt/misp/media/node_icons",
}

# source name -> published name
RENAME = {
    "Screenshot_12.png":  "automation-scheduler.png",
    "firewallpoliy.png":  "firewall-policy.png",
    "networkflow.png":    "network-flow.png",
    "topology-image.png": "topology-main.png",
}

# name -> {"hard": [boxes], "soft": [boxes], "hard_r": radius, "soft_r": radius}
REDACTIONS = {

    # ── Firewall policy view ────────────────────────────────────────────
    # Vendor name, appliance hostname + domain, virtual-context names, the
    # traced source/destination addresses, every interface name, the NAT
    # translation (a routable public address) and the policy names.
    "firewall-policy.png": {
        "crop": (0.000, 0.000, 1.000, 0.972),   # drop the desktop strip
        # The title is large enough that an 8x downsample still left it
        # readable, so it gets a solid patch instead.
        "block": [
            (0.000, 0.000, 0.212, 0.040),   # title: vendor + appliance FQDN
        ],
        "hard": [
            (0.250, 0.000, 0.362, 0.038),   # context selector
            (0.690, 0.000, 0.808, 0.036),   # header counts naming contexts
            (0.000, 0.042, 0.175, 0.076),   # "macro topology" caption
            (0.698, 0.192, 0.805, 0.290),   # per-context session table
            (0.808, 0.096, 1.000, 0.152),   # source / destination address fields
            (0.808, 0.228, 1.000, 0.280),   # ingress interface field
            (0.808, 0.404, 1.000, 0.438),   # "matches client — source = …"
            (0.808, 0.468, 1.000, 0.502),   # flow summary line
        ],
        "soft": [
            (0.000, 0.038, 0.808, 1.000),   # canvas: node labels are everywhere
            # To the bottom edge: the crop shifted these fractions, and stopping
            # short left the final "deliver out <interface>" line readable.
            (0.808, 0.502, 1.000, 1.000),   # hop-by-hop trace text
        ],
        "soft_r": 7.0,
    },

    # ── Traffic flow view ───────────────────────────────────────────────
    # Client and server lists are entirely addresses, internal FQDNs, cloud
    # instance names and two user account names. Plus a tenant wordmark.
    "network-flow.png": {
        "hard": [
            (0.000, 0.000, 0.036, 0.042),   # product logo
            (0.880, 0.000, 0.990, 0.052),   # signed-in user
            (0.036, 0.335, 0.148, 1.000),   # client lists (addresses + users)
            (0.784, 0.335, 0.984, 1.000),   # server lists (addresses + FQDNs)
        ],
        "block": [
            (0.893, 0.128, 0.965, 0.172),   # tenant wordmark: a blur left it legible
        ],
        "soft": [
            (0.276, 0.330, 0.368, 1.000),   # sankey source labels
            (0.596, 0.330, 0.788, 1.000),   # sankey destination labels
        ],
        "soft_r": 6.0,
    },

    # ── Topology ────────────────────────────────────────────────────────
    # Every label is an identifier. The right-hand strip also carries named
    # third-party partner brands and the tunnels to them, which is the most
    # sensitive thing in the whole set — it discloses a customer's external
    # connectivity relationships. That strip is destroyed, not softened.
    "topology-main.png": {
        # The right-hand strip carries named financial-institution and carrier
        # wordmarks plus the tunnel names reaching them. Those are recognisable
        # from colour and shape alone, so a blur is not enough. Cropping the
        # strip away removes it entirely and leaves no blank panel behind. The
        # signed-in user sits in the same strip and goes with it.
        "crop": (0.000, 0.000, 0.868, 0.960),
        # Boxes below are relative to the CROPPED image.
        "hard": [
            (0.000, 0.000, 0.038, 0.048),   # product logo
            (0.017, 0.955, 0.370, 1.000),   # internal product name in the footer
        ],
        "soft": [
            (0.000, 0.027, 1.000, 0.955),   # canvas: every device label
        ],
        "soft_r": 5.0,
    },

    # ── Previously redacted screenshots (unchanged) ─────────────────────
    "topology-snapshot.png": {"hard": [
        (0.445, 0.180, 0.535, 0.225),
        (0.000, 0.305, 0.100, 0.365),
        (0.080, 0.625, 0.240, 0.725),
        (0.330, 0.625, 0.420, 0.680),
    ]},

    "asset-details.png": {"hard": [
        (0.230, 0.165, 0.350, 0.255),
        (0.560, 0.170, 0.670, 0.215),
        (0.275, 0.600, 0.370, 1.000),
        (0.492, 0.600, 0.688, 1.000),
    ]},

    "tracking-audit.png": {"hard": [
        (0.025, 0.140, 0.150, 1.000),
        (0.150, 0.140, 0.390, 1.000),
        (0.380, 0.140, 0.500, 1.000),
        (0.020, 0.290, 0.995, 0.510),
    ]},

    "discovery-results.png": {"hard": [
        (0.145, 0.120, 0.335, 1.000),
        (0.665, 0.120, 1.000, 1.000),
    ]},

    "live-terminal.png": {"hard": [
        (0.000, 0.000, 0.105, 0.060),
        (0.000, 0.060, 0.105, 0.125),
        (0.005, 0.685, 0.100, 0.720),
    ], "hard_r": 7.0},

    "alerts-rules.png":        {"hard": [(0.025, 0.595, 0.210, 0.650)]},
    "bandwidth-dashboard.png": {"hard": [(0.025, 0.010, 0.150, 0.060)]},

    "backup-diff.png": {"hard": [
        (0.070, 0.165, 0.200, 0.205),
        (0.550, 0.165, 0.675, 0.205),
        (0.015, 0.580, 0.995, 0.960),
    ], "hard_r": 2.6},

    "search-regex.png": {"hard": [
        (0.010, 0.110, 0.130, 0.155),
        (0.015, 0.345, 0.310, 0.400),
        (0.015, 0.480, 0.995, 0.640),
        (0.015, 0.710, 0.995, 0.910),
    ], "hard_r": 2.6},

    # No identifiers: aggregate charts and a schedule list.
    "asset-inventory.png":     {},
    "automation-scheduler.png": {},
}


def _box(img, frac):
    w, h = img.size
    x0, y0, x1, y1 = frac
    return (max(0, int(x0 * w)), max(0, int(y0 * h)),
            min(w, int(x1 * w)), min(h, int(y1 * h)))


def hard(img, boxes, radius):
    """Downsample then blur — destroys the information."""
    for frac in boxes:
        b = _box(img, frac)
        if b[2] <= b[0] or b[3] <= b[1]:
            continue
        region = img.crop(b)
        small = region.resize((max(1, region.width // 8), max(1, region.height // 8)),
                              Image.BILINEAR)
        region = small.resize(region.size, Image.BILINEAR)
        img.paste(region.filter(ImageFilter.GaussianBlur(radius)), b)
    return img


def soft(img, boxes, radius):
    """Blur only — small text goes, large shapes stay."""
    for frac in boxes:
        b = _box(img, frac)
        if b[2] <= b[0] or b[3] <= b[1]:
            continue
        region = img.crop(b).filter(ImageFilter.GaussianBlur(radius))
        img.paste(region, b)
    return img


def block(img, boxes):
    """Solid fill. For anything a blur would leave recognisable — wordmarks,
    logos and large headings, where shape and colour alone identify it."""
    for frac in boxes:
        b = _box(img, frac)
        if b[2] <= b[0] or b[3] <= b[1]:
            continue
        # Sample the surrounding background so the patch does not read as a
        # black bar dropped on the screenshot.
        pad = 6
        ring = img.crop((max(0, b[0] - pad), max(0, b[1] - pad),
                         min(img.width, b[2] + pad), min(img.height, b[3] + pad)))
        px = list(ring.resize((16, 16), Image.BILINEAR).getdata())
        px.sort(key=lambda c: c[0] + c[1] + c[2])
        fill = px[len(px) * 3 // 4]          # upper-quartile: favours the page background
        img.paste(Image.new("RGB", (b[2] - b[0], b[3] - b[1]), fill), b)
    return img


def main():
    os.makedirs(DST, exist_ok=True)
    published = {RENAME.get(k, k): k for k in SOURCES}

    for out_name in sorted(REDACTIONS):
        src_name = published.get(out_name)
        if not src_name:
            print(f"  NO SOURCE for {out_name}")
            continue

        src = os.path.join(SOURCES[src_name], src_name)
        if not os.path.exists(src):
            print(f"  MISSING {src}")
            continue

        spec = REDACTIONS[out_name]
        img = Image.open(src).convert("RGB")
        before = img.size

        # Crop first, when the offending content is at an edge: removing it
        # outright beats covering it, and leaves no blank panel behind.
        if "crop" in spec:
            img = img.crop(_box(img, spec["crop"]))

        img = hard(img, spec.get("hard", []), spec.get("hard_r", 6.0))
        img = soft(img, spec.get("soft", []), spec.get("soft_r", 5.0))
        img = block(img, spec.get("block", []))

        if img.width > MAX_W:
            img = img.resize((MAX_W, round(img.height * MAX_W / img.width)), Image.LANCZOS)

        out = os.path.join(DST, out_name)
        img.save(out, "PNG", optimize=True)
        n = sum(len(spec.get(k, [])) for k in ("hard", "soft", "block"))
        print(f"  {out_name:<28} {before[0]}x{before[1]} -> {img.width}x{img.height}  "
              f"{os.path.getsize(out)//1024}KB  ({n} regions)")


if __name__ == "__main__":
    main()
