#!/usr/bin/env bash
# Run on macOS from the campuseats repository root.
# This stores the full response headers and response bodies from each curl -i call.
set -euo pipefail
OUT="${1:-http-log-live.txt}"
: > "$OUT"

capture() {
  local label="$1"
  local url="$2"
  {
    printf '\n===== %s =====\n' "$label"
    printf "\$ curl -i -H 'Accept: application/json' %q\n" "$url"
    curl --silent --show-error --include --request GET \
      --header 'Accept: application/json' \
      --max-time 25 "$url"
    printf '\n'
  } | tee -a "$OUT"
}

capture '1. Post 1 (200 expected)' 'https://jsonplaceholder.typicode.com/posts/1'
capture '2. User 1 (200 expected)' 'https://jsonplaceholder.typicode.com/users/1'
capture '3. Comments for post 1 (200 expected)' 'https://jsonplaceholder.typicode.com/comments?postId=1'
capture '4. Album 1 (200 expected)' 'https://jsonplaceholder.typicode.com/albums/1'
capture '5. Missing post (404 expected)' 'https://jsonplaceholder.typicode.com/posts/99999999'

printf '\nSaved complete curl transcript to %s\n' "$OUT"
