#!/bin/sh
# Usage: siteexport.sh <evidence-repo-dir> <out.json> [focus ids]
# Runs the website's own buildStatusMap / functionEvidence (veersec frontend at $WEB) on the evidence data.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
EVD=$(cd "$1" && pwd)
OUT=$(realpath -m "$2")
FOCUS=${3:-euler}
FE=${WEB:-/projects/sandbox/veersec}/products/proofofaudits/frontend
cd "$FE"
rm -rf public/evidence && cp -r "$EVD/data" public/evidence
cp "$EVD/release.json" src/lib/server/evidence/release.generated.json
node scripts/write-protocol-count.mjs > /dev/null 2>&1 || true
cp "$HERE/export.vitest.ts.txt" src/zz-export.test.ts
ZZ_OUT="$OUT" ZZ_FOCUS="$FOCUS" npx vitest run src/zz-export.test.ts --maxWorkers=1 --testTimeout=1700000 > "$OUT.log" 2>&1 || { rm -f src/zz-export.test.ts; tail -30 "$OUT.log"; exit 1; }
rm -f src/zz-export.test.ts
git -C "$FE" checkout -q -- src/lib/server/evidence/release.generated.json 2>/dev/null || true
echo done "$OUT"
