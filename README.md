# Network Operations Platform

A portfolio site for a network operations platform I designed and built on my
own, and that my team uses at work.

I have spent my career on ISP and managed-service networks. The same problems
kept coming back: inventory in a spreadsheet that was wrong by the time it was
saved, a topology diagram nobody had opened in a year, half an hour of reading
firewall rules to answer whether one host could reach another, and no way to say
what a config looked like yesterday. I kept fixing these one at a time with
scripts, and kept re-fixing them. So I built the tool properly, using the cases
I had actually lived through as the requirements.

It runs against a production network of over a hundred multi-vendor devices. My
department — a team of 30+ — uses it, and it takes off roughly 10% of the team's
routine workload.

## What it does

Automatic topology discovery from LLDP and CDP, SNMP inventory and live
interface bandwidth, firewall policy visualisation with hop-by-hop packet-path
tracing, traffic flow analytics, subnet scanning and onboarding, scheduled
command templates, config backup with real diffs, fleet-wide config search,
rule-driven alerting, a browser terminal, and a recorded audit trail of every
session.

The site walks through each of these with screenshots, alongside an architecture
diagram and notes on three problems that took real work to solve.

## This repository

The site itself: plain HTML, CSS and JavaScript. No framework, no build step, no
external requests. Open `index.html`, or serve the folder with
`python3 -m http.server` and visit the address it prints.

```
index.html                   the page
assets/css/style.css         styles, dark and light themes
assets/js/main.js            theme toggle, scroll reveal, image lightbox
assets/img/screens/          product screenshots
assets/img/architecture.svg  system diagram
tools/redact.py              the script that redacts the screenshots
```

## A note on the screenshots

They come from the running system, so they carried real operational data. Device
names, addresses, SNMP community strings, user identities, configuration text
and third-party branding have been destroyed in the image pixels — not hidden
behind a CSS filter, which would leave the original one right-click away in a
public repository. What remains is the structure of each view.

## Contact

**TAMTRAN** · [tamtranminh1998@gmail.com](mailto:tamtranminh1998@gmail.com) ·
[LinkedIn](https://vn.linkedin.com/in/t%C3%A2m-tr%E1%BA%A7n-45190b294)
