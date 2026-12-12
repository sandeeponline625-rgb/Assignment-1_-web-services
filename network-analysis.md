# Assignment 1 - Browser Network Analysis

## Page examined

**Page:** CampusEats demo landing page bundled with this repository  
**URL:** `http://127.0.0.1:8765/`  
**Files:** `docs/network-demo/`  
**Browser method:** Chrome DevTools - Network panel, with **Disable cache** enabled.

The local CampusEats demonstration page is included so the network check can be repeated without depending on an external website. It loads one HTML document, a CSS file, a JavaScript file, a campus mark SVG, and a menu JSON request. The demo server adds a small delay to the menu JSON endpoint so the slowest resource is identifiable in the waterfall.

## Measurements to record from your Chrome session

The five request resources and their response-body sizes are known from the bundled files, and the menu endpoint has a 220 ms server-side delay. This environment cannot open the page inside your Chrome DevTools UI, so the exact DevTools transfer total and measured Time-column value still need to be confirmed in your browser. The baseline values below are not claimed to be a screenshot or HAR captured from your own Chrome session.

| Required observation | Current baseline / value to verify in DevTools |
|---|---|
| Request count | **5 expected requests**: HTML document, CSS, JavaScript, SVG mark, and menu JSON. Confirm the exact count shown in your Network panel. |
| Total transferred / page size | **5,578 response-body bytes (5.45 KiB)** from the five bundled resources, before HTTP headers. Enter the actual transferred size shown in Chrome; it will include protocol/header overhead and may be slightly larger. |
| Single slowest resource | **`GET /api/menu.json`** is designed to be slowest because the demo server delays this response by 220 ms. Record its exact Time-column value from Chrome. |
| Any 3xx redirects | **None expected** in the local demo. Confirm the Status column. |
| Any 4xx responses | **None expected** in the local demo. Confirm the Status column. |

## Steps to reproduce

1. Open Terminal in the repository root and start the demo web server:

   ```bash
   python3 docs/network-demo/server.py
   ```

2. Open Chrome and visit `http://127.0.0.1:8765/`.
3. Open DevTools (`Option+Command+I` on macOS, or `Ctrl+Shift+I` on Windows/Linux).
4. Select the **Network** tab.
5. Tick **Disable cache**. Keep DevTools open while reloading.
6. Reload the page. Wait until the menu cards appear and the Network panel stops recording.
7. Read the total request count and transferred size from the bottom status bar. Sort the **Time** column descending to find the slowest resource. Inspect the **Status** column for any 3xx/4xx responses.
8. Export a HAR from the Network panel if you want a machine-readable record: right-click the request list and choose **Save all as HAR with content**.
9. To summarize that HAR, run:

   ```bash
   python3 scripts/analyze_har.py ~/Downloads/campuseats-network.har
   ```

10. Copy the real values into the measurement table above. If the demo code or server has been changed, record the results from that current run, not from a previous capture.

## How to interpret the waterfall

- The document request loads the HTML page.
- The CSS request provides the page layout and visual styling.
- The JavaScript request starts the menu-loading logic.
- The SVG request loads the CampusEats mark.
- The `/api/menu.json` request returns the sample vendor menu. It is deliberately delayed by the local demo server, so it should take longer than the small static assets.
- HTTP 3xx means the browser was redirected. HTTP 4xx means the request was not successfully fulfilled (for example, 404 means a resource was not found). HTTP 200 means the resource was returned successfully.

## Observation note

This report intentionally leaves the measured values blank until the Network panel is actually inspected. A screenshot or HAR exported from your own Chrome session can be used as evidence, and the values may differ slightly between runs or computers.
