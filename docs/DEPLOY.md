# Deploying proofofaudits.com (for humans and AI agents)

This repo is the public evidence source of truth for [proofofaudits.com](https://proofofaudits.com).
The live website runs on **Google Firebase App Hosting** (not Vercel).

## What lives where

| Piece | Location | Notes |
|---|---|---|
| Public evidence & release manifest | `ProofOfAudits/poa-evidence-repo` (`main`) | `release.json` holds `releaseId` and SHA-256 of every file under `data/`. |
| Website code (Next.js 16) | `ProofOfAudits/veersec` (`main`, root `products/proofofaudits/frontend`) | At build time, `scripts/evidence-pull-public.sh` clones this repo's `main` and hash-verifies every file. **No MongoDB needed for public evidence.** |
| Hosting | GCP project `proof-of-audits-production` (`us-central1`), Firebase App Hosting backend `poa-frontend-test` | Serves `proofofaudits.com` and `www.proofofaudits.com` (301 → root). Auto-rollout from `veersec` `main` is **off** on purpose. |
| Keyless deploy identity | WIF pool `github-poa-evidence-deploy`, provider `github-actions`, SA `poa-fah-rollout@proof-of-audits-production.iam.gserviceaccount.com` | Locked to `ProofOfAudits/poa-evidence-repo` on `refs/heads/main`. Custom minimal role `poaFahRolloutTrigger` + `roles/iam.serviceAccountUser` on `firebase-app-hosting-compute@proof-of-audits-production.iam.gserviceaccount.com` only. **No Owner/Editor, no key file.** |

*(If a second App Hosting backend is ever added to `proof-of-audits-production`, review `poa-fah-rollout`'s IAM scope because `firebaseapphosting.googleapis.com` does not evaluate `resource.name` allow conditions.)*

## What happens on merge

- **Merging a PR into `poa-evidence-repo` `main`:** runs `checks` (`npm run check` + `npm run verify`) and uploads to MongoDB if `MONGODB_URI` is configured. It does **not** rebuild the website immediately.
- **Merging a PR into `veersec` `main`:** does **not** rebuild the website automatically (avoids wasting builds on docs, backend, and rules commits).
- **Nightly deploy (`0 2 * * *` / 07:30 IST):** `.github/workflows/evidence.yml` compares `release.json`'s `releaseId` on `main` against `https://proofofaudits.com/api/evidence/build`. It starts **one** rollout only if they differ (and skips if the live endpoint is unreachable or a build is already `BUILDING`/`QUEUED`).
- **Manual deploy (`workflow_dispatch`, `rebuild=true`):** runs `checks`, then **always** starts one rollout from `veersec` `main` (use this for immediate evidence updates **or** frontend-only code changes in `veersec`).

## Standard workflow after finishing protocol PRs

1. **Merge protocol PRs one at a time** (not simultaneously). Each PR updates shared generated files (`release.json`, `data/catalog/index.json`, `data/catalog/manifest.json`). After each merge:
   - Update the next PR branch from `main`.
   - Rebuild generated hash lists with the repo's manifest/sync scripts — never hand-edit hashes.
   - Confirm `checks` passes before merging.
2. **Batch 3 to 5 protocols per rebuild** when possible (each rebuild takes ~15 minutes on Cloud Build).
3. **Wait for the nightly run (07:30 IST / 02:00 UTC), or trigger immediately:**
   - GitHub UI: **Actions → Evidence checks and deploy → Run workflow → tick `rebuild` → Run workflow** (on branch `main`).
   - CLI:
     ```bash
     gh workflow run evidence.yml -R ProofOfAudits/poa-evidence-repo --ref main -f rebuild=true
     ```
4. **Verify after ~15–20 minutes:**
   - Open `https://proofofaudits.com/api/evidence/build` (or `curl -fsS https://proofofaudits.com/api/evidence/build`).
   - Confirm `releaseId` matches `release.json` on `main` (`jq -r '.releaseId' release.json`), `mongoState` is `not_configured`, and `unavailable` is `[]`.
   - Check the updated protocol page on `https://proofofaudits.com/explorer/functions?p=<id>`.

## Deploying frontend-only changes (`ProofOfAudits/veersec`)

Because the nightly job only compares `release.json`, merging a UI/code change to `veersec` `main` will not trigger the nightly rebuild. After merging to `veersec` `main`, trigger the manual workflow above with `rebuild=true` (it pulls the latest `veersec` `main` and latest `poa-evidence-repo` `main`).

## Rules for AI agents

- **Never** print secret values, **never** create GCP service-account key JSON files, and **never** use Vercel (`VERCEL_DEPLOY_HOOK` is deleted and Vercel is retired).
- **Never** bypass checks or hand-edit SHA-256 hashes in `release.json` / `manifest.json`.
- **Never** stack duplicate rebuilds — the `deploy` job automatically skips if a build is already `BUILDING` or `QUEUED`.
- You do **not** need Google Cloud credentials or Chrome logins to deploy: any agent with GitHub access to `ProofOfAudits/poa-evidence-repo` can run `workflow_dispatch` with `rebuild=true` on `main`.
