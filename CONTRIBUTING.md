# Adding protocols (every session, every agent, every person)

This repository is the **only** place new protocol evidence goes. Do not add evidence to the website repo
(`ProofOfAudits/veersec`); its `public/evidence` copy is frozen at the 55-protocol release `fd0269ca` and will be
removed once the site reads from MongoDB.

## 0. If this repository does not exist or you have no copy

1. Check: `gh api repos/ProofOfAudits/poa-evidence-repo`. If it answers, clone it: `git clone https://github.com/ProofOfAudits/poa-evidence-repo.git`.
2. If it does not exist and you cannot create it (GitHub 403), **stop and ask the owner** to create
   `ProofOfAudits/poa-evidence-repo` (public, empty). Do not create it under another account and do not put evidence anywhere else.
3. If it exists but is empty, it is seeded from the website repo exactly as follows, nothing else:
   `products/proofofaudits/frontend/public/evidence` → `data/`, `src/lib/server/evidence/release.generated.json` →
   `release.json`, `scripts/verify-function-catalog.mjs`, `scripts/evidence-sync.mjs` and `scripts/catalog-sources/`
   → `scripts/`. Then `npm run check` and `npm run verify` must pass before the first push.

## 1. Who takes which protocol

Protocols are numbered in `data/catalog/index.json` order. Before starting, open a **draft PR** titled
`#<n> <Protocol name>` (for example `#61 Balancer V3`). A number with an open PR belongs to that session. Never work
on a number someone else has a PR for. One branch and one PR per protocol (or one per batch you finish together):
`protocol/<n>-<id>`, for example `protocol/61-balancerv3`.

## 2. Save your work early

Push your branch at least every hour and before your session or credits run out, even when unfinished. Work that
exists only inside a session's sandbox is lost when it resets. Unfinished work goes in the draft PR with a
`STATUS.md` saying what is done and what is open.

## 3. What "done" means for a protocol

All of these, or it stays a draft:

- Every deployed contract of the protocol at the pinned block (Ethereum block **26,392,435**) is in the build,
  including proxies, their implementations, clones, facets and linked libraries. Missed contracts are found and added.
  For a protocol on another chain (config `chainId`), the pinned block is that chain's block in
  `scripts/catalog-chains.mjs`.
- **Completeness:** the PR's `STATUS.md` names the protocol's **official deployment list** used (its docs page or the
  deployments file in its own GitHub, with URL and commit or date) and lists every address on it at the pinned block
  as either included or left out with a reason. Contracts the included code calls inside the same protocol (registries,
  finders, stores, oracles, voting) are included, not left out. The protocol's display name says what it covers when
  it is one product only (for example "UMA Optimistic Oracle V3 only").
- Every callable function has exactly one of the four statuses (README). **Zero unchecked.** No "screening",
  "preliminary" or ABI-only labels.
- Each status comes from the file that defines the function: the report is downloaded and hashed, the page and quoted
  line that put that file in scope are recorded, the reviewed commit is identified, and the deployed source is
  compared with the source at that commit (same code / earlier version / not comparable).
- `npm run check` and `npm run verify` pass, and the four status checks of the website repo pass for the protocol.
- Every row that existed before is unchanged (compare the export of `main` with yours).
- A second reviewer (another session or person) has approved the PR.

Use the skills in `ProofOfAudits/veersec` `.kiro/skills/` (`poa-add-protocol`, `poa-evidence-collector`): they give the
search order for reports and the exact comparison rules.

## 4. Handoff: who does what

- **Builders (ChatGPT, Codex or any session)** do all evidence work in a draft PR, as in sections 1–3. When the PR meets
  section 3, they tick the PR template checklist, mark it **Ready for review**, add the label `ready-for-kiro` and
  comment `READY FOR KIRO`. Builders never merge.
- **Kiro finalizes.** It re-runs every check independently, confirms 0 unchecked with the website's own status code,
  confirms every earlier protocol is byte-identical, checks completeness against the official list, resolves conflicts
  in the shared lists, merges, and confirms the protocol is live. If anything fails it comments exactly what and
  removes the label; the builder fixes it and hands off again.

## 5. Merging and going live

1. Run `npm run manifest` after your last data change, so `release.json` lists every file.
2. Merge the PR into `main` only when everything in step 3 is true. Merge one PR at a time; rebase on `main` first.
3. The `main` workflow runs the checks again, uploads the release to MongoDB and marks it active. Merging does **not**
   rebuild the website.
4. The website shows a release only after a rebuild: its build reads the active release from MongoDB. Kiro merges a
   batch of protocols, then runs this workflow once by hand (Actions, "Evidence checks and MongoDB upload", Run
   workflow, `rebuild` ticked). That calls the Vercel deploy hook for one build of about 20 minutes. Kiro confirms the
   protocols are live afterwards.

## 6. Never

- Put secrets, database URIs, tokens or keys in any file. MongoDB credentials exist only as the repository secret.
- Put internal notes here (steering files, task logs, owner questions). This repository is public.
- Commit audit report PDFs. Reference them by URL, SHA-256, page and quote.
- Force-push `main`, edit another protocol's data, or change a published row without a PR that says why.
