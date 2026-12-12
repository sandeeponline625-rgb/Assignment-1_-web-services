# CampusEats — CS543 Assignment 1

## HTTP by Hand & Project Setup

This package contains the Assignment 1 submission files:

- `README.md` — project and setup overview
- `brief.md` — CampusEats product brief, users, nouns, and verbs
- `http-log.md` — five annotated read-only JSON API requests, including a deliberate 404
- `network-analysis.md` — browser Network-panel analysis instructions and measurements section
- `scripts/capture_http_log.sh` — run locally to capture exact live `curl -i` responses
- `scripts/analyze_har.py` — summarize a Chrome DevTools HAR export
- `docs/network-demo/` — local CampusEats demo page for a repeatable DevTools Network exercise

## Verify the live HTTP captures

On macOS, from this folder run:

```bash
bash scripts/capture_http_log.sh
```

The script writes `http-log-live.txt` containing the actual live response headers and bodies. Review it against `http-log.md` and update the submitted record if the server response has changed.

## Complete the browser measurement

Start the local demo server:

```bash
python3 docs/network-demo/server.py
```

Open `http://127.0.0.1:8765/` in Chrome. Open DevTools → Network, tick **Disable cache**, and reload. Record the actual request count, total transferred/page size, slowest resource, and any 3xx/4xx responses in `network-analysis.md`. Export a HAR and optionally summarize it with:

```bash
python3 scripts/analyze_har.py ~/Downloads/campuseats-network.har
```

**Important:** exact live response headers and browser measurements must be captured on your own Mac/Chrome session. Do not submit placeholders as if they were measured observations.
