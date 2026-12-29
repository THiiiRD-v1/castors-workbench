# 02 — Engineering Discipline (Ship Clean, Fail Closed)

Every rule below was earned the hard way across real builds and adversarial audits. Apply them by default — not as an afterthought after something breaks.

## 1. Targeted Patchers Over Monolith Rewrites
- Never dump a 1,500-line file rewrite into chat when 20 lines need to change.
- Write small, **idempotent Python patcher scripts** using exact anchor matches (failing loudly if an anchor does not match `== 1` time).
- Re-run every patcher twice in dry-run tests to confirm Pass 2 produces zero unintended diffs.

## 2. Zero `assert` Statements in Security or Test Paths
- Python's `python3 -O` strips every `assert` silently.
- Never use `assert` for validation, cryptographic checks, or regression tests — always raise explicit exceptions (`ValueError`, `RuntimeError`) and verify suites under `python3 -O` plus a static AST zero-`assert` scan.

## 3. Fail Closed Everywhere
- **Pins & Secrets:** Empty or whitespace-padded flags (`--trusted-vkey ""`, unset env vars) must abort immediately, never silently downgrade to unpinned/unverified.
- **No Silent Swallows:** Never wrap verification or crypto checks in `except Exception: pass`. Log or raise explicitly.
- **Browser / HTML Safety:** Never pass untrusted text into `.innerHTML`, `insertAdjacentHTML`, or `document.write`. Build DOM nodes with `document.createElement()` + `.textContent`, validate image/link schemes (`data:image/` only where needed), and add a strict `Content-Security-Policy` `<meta>` header on every standalone HTML app.
- **Input & Archive Hygiene:** Enforce bounded decompression caps, reject path traversal (`..`, absolute paths, symlinks, case/Unicode NFC collisions), and ensure Python and JavaScript agree on Unicode code-point sorting and NFC normalization.

## 4. Safety Nets & Beginner Traps (Save Yourself From 2 AM Disasters)
- **Versioned Passes + Automatic `.bak` Backups:** Never silently clobber a known-good build. Bump versions cleanly per pass (`v1.0.0` → `v1.0.1`), automatically copy any file modified in-place to `_backups/<name>.<timestamp>.bak` first, and keep **dual copies** (saved to Google Drive *and* downloaded locally whenever possible — *"one account is one match"*).
- **The Three Essential Dotfiles:**
  - **`.gitignore` (Safety Net #1):** Pre-load with `*_PRIVATE*`, `.env`, `*.bak`, `_backups/`, `__pycache__/`, `.DS_Store`, and `recovered*/` so Git refuses to stage secrets or clutter. **Critical trap:** GitHub's drag-and-drop web uploader *ignores* `.gitignore`, which is why our pre-zip Privacy Scan is Safety Net #2.
  - **`.gitkeep` (Empty Folder Helper):** Use an empty placeholder file when creating a new folder via GitHub's web UI (Git does not track empty directories); delete it once real files live inside.
  - **`.nojekyll` (GitHub Pages Switch):** Include at the root of static HTML/PWA repos so GitHub Pages serves assets verbatim without Jekyll interference.
- **Never Commit a Private Key — Ever:** Once a private key or token hits a public Git commit, deleting the file in a later commit does **not** erase it from Git history. Treat any leaked key as permanently burned and rotate immediately.
- **Keep Clean Masters & Heavy Binaries Separate:** Never overwrite an untouched master cover/source asset in-place, and host bulky binary archives (`> 10–25 MB`) on **GitHub Releases** rather than bloating the main Git tree.

## 5. Pre-Ship Verification Gates & Receipts
Before handing the user a release ZIP or upload list:
1. Run syntax compile + AST zero-`assert` audit + full test suite under `python3 -O`.
2. Run a **Privacy & Secret Leak Scan** blocking `*PRIVATE*` files, private key prefixes, `.env` secrets, personal emails, or hardcoded local paths.
3. Verify binary assets (lossless PNGs, PDFs) against checksums or round-trip decoders (`ZIP_STORED` for lossless/already-compressed binaries).
4. Refresh `MANIFEST.json` (or `SHA256SUMS.txt`) so every shipped file carries a verifiable SHA-256 receipt.
