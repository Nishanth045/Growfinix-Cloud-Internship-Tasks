#!/usr/bin/env bash
set -euo pipefail
host=d3r5wcqxruuqnw.cloudfront.net
work=$(mktemp -d)
trap 'rm -f "$work/html" "$work/js" "$work/headers"; rmdir "$work"' EXIT
cd "$(dirname "$0")"
code=$(curl -sS --max-time 20 -o /dev/null -w '%{http_code}' "http://$host/")
[[ "$code" == 301 || "$code" == 307 ]]
echo "HTTP redirect $code"
curl -fsS --max-time 30 "https://$host/" -o "$work/html"
curl -fsS --max-time 30 "https://$host/app.js" -o "$work/js"
cmp index.html "$work/html"
cmp app.js "$work/js"
echo 'HTTPS content matches both published files'
curl -fsS --max-time 30 -D "$work/headers" "https://$host/" -o /dev/null
grep -iE '^(age|x-cache|x-amz-cf-pop|cache-control):' "$work/headers"
