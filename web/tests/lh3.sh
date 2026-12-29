set -eu
for v in 2 3; do
 port=4312
 if [ "$v" = 3 ]; then port=3000; fi
 CHROME_PATH=/usr/bin/chromium node_modules/.bin/lighthouse http://127.0.0.1:$port/ --quiet --output=json --output-path=tests/lh-v$v.json --chrome-flags="--headless --no-sandbox --disable-dev-shm-usage" --only-categories=performance,accessibility,best-practices,seo
done
