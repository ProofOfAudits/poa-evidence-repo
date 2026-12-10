#!/bin/sh
# Usage: siteexport.sh <evidence-repo-dir> <out.json>   (site status export with the website's own code)
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
EVD=$(cd "$1" && pwd)
OUT=$(realpath -m "$2")
FE=$HERE/web/products/proofofaudits/frontend
cd "$FE"
rm -rf public/evidence && cp -r "$EVD/data" public/evidence
cp "$EVD/release.json" src/lib/server/evidence/release.generated.json
node scripts/write-protocol-count.mjs > /dev/null 2>&1 || true
cp "$HERE/export.vitest.ts" src/zz-export.test.ts
ZZ_OUT="$OUT" ZZ_FOCUS="resolv,llamapay,swell,pooltogetherv5,sablierlockup,uma-oov3,angletransmuter,entrypoint-v08,uniswapx-v2,pyth-core-evm,stargate-v2,superformv1,usdt0,layerzero-v2,circle-cctp-v2,seaport-v16,polygon-pos-bridge,zerox-exchange-proxy,silo" \
  npx vitest run src/zz-export.test.ts --maxWorkers=1 --testTimeout=1700000 > "$OUT.log" 2>&1 || { rm -f src/zz-export.test.ts; tail -30 "$OUT.log"; exit 1; }
rm -f src/zz-export.test.ts
git -C "$FE" checkout -q -- src/lib/server/evidence/release.generated.json 2>/dev/null || true
echo done "$OUT"
