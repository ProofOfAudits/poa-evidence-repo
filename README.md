# Proof of Audits evidence

The public evidence behind [proofofaudits.com](https://proofofaudits.com): for every callable function of each
catalog protocol on Ethereum mainnet, the contract it runs in, its verified source, and what the public audit
reports say about the file it lives in. Everything is pinned to one block and every file is hashed.

| Path | What it is |
|---|---|
| `data/catalog/` | One build per protocol (`<id>-<buildId>.json`), `index.json`, `manifest.json` (sha256 of every file) and the pinned RPC reads (`pinned-state*.json`). |
| `data/catalog/sources/` | Verified source bundles of the deployed contracts. |
| `data/callees/`, `data/demos/`, `data/solana/` | Recorded call evidence, the signed demo checks and the Solana programs. |
| `data/supplements/` | Scope bindings: the report's SHA-256, page and quoted scope line for each file. |
| `release.json` | The release: sha256 and size of every file under `data/`. Its `releaseId` is what the site shows. |
| `scripts/` | The checks (`verify-function-catalog.mjs`), the release and upload script (`evidence-sync.mjs`) and the per-protocol source configs. |

## Check it yourself

```
npm ci
npm run check    # every file under data/ matches release.json
npm run verify   # ABIs, source spans, pinned reads, scope references, candidate gates
```

## The four statuses

| Status | Meaning |
|---|---|
| Audited, same code | A public report covers the file, and the deployed source equals the source at the commit the report reviewed. |
| Audited earlier version, code changed | A report covers the file, and the deployed source differs from every reviewed commit we hold. |
| Audit found, code not confirmed | A report covers the file, but the reviewed code cannot be compared (for example, a private commit). |
| No report found yet | None of the reports we checked lists the file. A report we have not collected may cover it. |

None of these is a Proof of Audits release or a safety guarantee.

Audit report PDFs are not stored here. Each report is referenced by its public URL, its SHA-256, the page and the
quoted line, so anyone can download it and compare.

Adding a protocol: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Deploying to proofofaudits.com (humans and AI agents)

The live site runs on **Google Firebase App Hosting** (not Vercel) and pulls public evidence directly from this repo's `main` branch with SHA-256 verification (no MongoDB needed).

- **Merging PRs does not immediately rebuild the site.** Merge protocol PRs **one at a time** (rebuilding generated hash lists between merges), and batch 3–5 protocols per rebuild.
- **Automatic nightly deploy (`02:00 UTC` / `07:30 IST`):** `.github/workflows/evidence.yml` checks whether `release.json` on `main` differs from `https://proofofaudits.com/api/evidence/build` and starts one keyless rollout only if it changed.
- **Deploy immediately (or after a `veersec` frontend merge):** go to **Actions → Evidence checks and deploy → Run workflow** on `main` with **`rebuild` ticked**, or run:
  ```bash
  gh workflow run evidence.yml -R ProofOfAudits/poa-evidence-repo --ref main -f rebuild=true
  ```
- **Verify (~15–20 min later):** confirm `releaseId` at `https://proofofaudits.com/api/evidence/build` matches `release.json` on `main`.

Full runbook (architecture, keyless GCP auth, and AI agent rules): [docs/DEPLOY.md](docs/DEPLOY.md).

