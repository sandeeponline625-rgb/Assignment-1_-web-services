#!/usr/bin/env python3
"""Summarize a Chrome DevTools HAR export: requests, transfer size, slowest, redirects/errors."""
from __future__ import annotations
import json
import sys
from pathlib import Path

if len(sys.argv) != 2:
    raise SystemExit('Usage: python3 scripts/analyze_har.py <network-export.har>')
path = Path(sys.argv[1])
try:
    har = json.loads(path.read_text(encoding='utf-8'))
    entries = har['log']['entries']
except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
    raise SystemExit(f'Could not read a valid HAR file: {exc}')

rows = []
for entry in entries:
    response = entry.get('response', {})
    request = entry.get('request', {})
    content = response.get('content', {})
    size = response.get('bodySize', -1)
    if size is None or size < 0:
        size = content.get('size', 0) or 0
    transfer = entry.get('_transferSize')
    if transfer is None or transfer < 0:
        transfer = entry.get('response', {}).get('headersSize', 0) + max(size, 0)
    rows.append({
        'method': request.get('method', 'GET'),
        'status': int(response.get('status', 0) or 0),
        'url': request.get('url', ''),
        'type': next((h.get('value') for h in response.get('headers', []) if h.get('name', '').lower() == 'content-type'), ''),
        'time_ms': float(entry.get('time', 0) or 0),
        'transfer_bytes': max(int(transfer or 0), 0),
    })

slowest = max(rows, key=lambda row: row['time_ms']) if rows else None
bad = [row for row in rows if 300 <= row['status'] <= 599]
total = sum(row['transfer_bytes'] for row in rows)
print(f'Request count: {len(rows)}')
print(f'Total transfer size (HAR estimate): {total:,} bytes ({total/1024:.2f} KiB)')
if slowest:
    print(f"Slowest: {slowest['url']} - {slowest['time_ms']:.2f} ms - HTTP {slowest['status']}")
print('3xx/4xx/5xx:')
if bad:
    for row in bad:
        print(f"  HTTP {row['status']} | {row['method']} {row['url']}")
else:
    print('  None')
print('\nAll requests:')
for row in rows:
    print(f"  HTTP {row['status']:>3} | {row['time_ms']:>8.2f} ms | {row['transfer_bytes']:>8,} B | {row['type']} | {row['url']}")
