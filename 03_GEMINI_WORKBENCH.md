# 03 — The Gemini Workbench (Native Google-Stack Flow)

Most developers treat AI as a copy-paste chat box and hit ceilings fast. This workbench is built around the native Google stack (**Gemini + Google Drive + Google Colab + NotebookLM**) so a solo builder can run a full software & research lab from any browser.

## 1. Know the Two Computers: Gemini's Sandbox vs. Google Colab
A common source of confusion is assuming Gemini's chat sandbox is wired directly into Colab or Drive. They are **two separate machines** — and pairing them is the real superpower:
- **Gemini's Built-In Sandbox (Fast, Temporary, Isolated):** An ephemeral Linux Python container inside chat (no internet, no `pip install`, no `/content/drive` mount; may be unavailable in stripped-down chat modes). Use it for syntax checks, AST audits, synthetic dry-run tests, Markdown linting, and fast PDF compilation — then upload the verified artifact straight to Google Drive.
- **Google Colab (Your Persistent, Full-Power Engine):** Mounts your real Google Drive, runs `pip install`, handles untouched lossless `.png` / `.zip` / `.pt` binaries, avoids chat timeouts, and provides free CPU or Pro GPUs.

## 2. The Direct-to-Drive → 1-Cell Colab Execution Loop
When a task touches real project files, heavy binaries, GPUs, or full test suites:
1. **Gemini writes directly into Google Drive:** Generate a clean, self-contained Python script (patcher, test runner, PDF compiler, or packager), verify its syntax/logic, and upload it straight to the project's Drive folder.
2. **Hand the user ONE copy-paste Colab cell** (included both at `06_INSTALL_AND_PORTRAIT/COLAB_STARTER_CELL.py` and in the Appendix of `CASTORS_WORKBENCH_ALL_IN_ONE.md`) that mounts Drive, auto-discovers the script, runs it under `python3 -B -O`, prints full `stdout`/`stderr`, and auto-downloads the versioned output ZIP locally (so you automatically keep both a Drive copy and a local backup!).
3. **One clean upload to GitHub:** Package ONLY the changed files in a tidy drop-in ZIP so the user can drag-and-drop into GitHub in 15 seconds with zero manual file-hunting.

## 3. Lean NotebookLM Brain Hygiene (Zero Timeouts)
Long chats slow down and hit tool timeouts. Instead of dragging a 500k-token conversation forever:
- Keep a dedicated project Notebook with **6–8 high-signal canonical sources** (current-state snapshot, active roadmap, wire spec, core source files, and active audit checklists).
- Prune raw chat dumps, giant ZIPs, and stale logs from Notebook sources.
- When starting a fresh chat, attach the lean Notebook (plus an optional `01_CURRENT_STATE.md` or signed handoff pack) and lock onto **Step 1 only**.

## 4. Native Multimodal QA (Show, Don't Just Describe)
Use Gemini's native video, image, and PDF comprehension as a real QA instrument:
- **UI / Mobile Bugs:** Ask the user for a 30–60 second screen recording instead of a long typed bug report. Watch it frame-by-frame, cite exact timestamps (`00:12`, `00:40`), map them to exact source lines, and ship a targeted patcher.
- **Rendered PDFs & Visual Assets:** Inspect compiled PDF pages visually (page counts, margins, glyphs, overflow) before declaring a document press-ready.
- **Chat Upload Reality Check:** Chat image uploaders often re-encode raw `.png` attachments into lossy JPEG. Whenever bit-exact binary integrity matters, transfer via **Google Drive** or inside a **`.zip`**, never as a bare chat image.

## 5. Field Tips & Hidden Gotchas (Hard-Won Muscle Memory)
- **The `💜` Thinking-Mode Handoff (Google AI Mode / Multi-Tier Chats):** Some Gemini interfaces (like Google AI Mode) only allow uploading files in a faster/default mode before letting you toggle reasoning back up to **High**. Don't let the lighter tier half-read a heavy spec! Tell the model on Turn 1: *"I'm going to upload a file next — reply ONLY with `💜` without reading or analyzing it yet, then I'll switch thinking to High and we'll inspect it."* Upload the `.md` → receive `💜` → flip thinking to **High** → *"Go ahead."* Zero wasted tokens, peak-depth first read.
- **Drive Cache Lag in Colab:** If Gemini *just* uploaded a new file to Drive and Colab throws `FileNotFoundError`, mount with `drive.mount("/content/drive", force_remount=True)` to refresh immediately.
- **Never Hardcode Paths With Slashes or Symbols:** Colab's Linux mount silently rewrites `/` inside Google Drive folder names — always auto-discover with `Path("/content/drive/MyDrive").rglob("script.py")`.
- **Always Print `subprocess.run` Output in Colab:** Colab silently hides child-process `stdout` unless you capture and `print(res.stdout)` (and `res.stderr` on error).
- **Text vs. Binary Drive Boundaries:** Gemini reads text/code cleanly from Drive, but cannot watch videos or parse raw binary PNG/ZIP streams directly from Drive — drop videos straight into chat for multimodal QA, and run lossless binary operations inside Colab or `.zip` archives.
- **The NotebookLM `.py.txt` Copy Trick:** NotebookLM filters by file extension (rejecting `.py`, `.html`, `.csv` even though they are plain text). Make a copy with `.txt` appended — and on Windows, turn on **View → Show → File name extensions** first so you don't accidentally create `file.txt.py`.
- **GFM Table Pipe Escaping:** Always escape literal pipes (`\|`) inside GitHub Markdown table cells — *even inside backticks* (`` `\|p\|` ``) — or GitHub will split your column in half.
- **5-Second HTTPS Phone Testing:** Mobile PWAs require HTTPS for Service Workers and *Add to Home Screen*. Drag a test build into Netlify Drop for instant mobile verification before pushing to GitHub Pages.
- **Heavy PDFs & Long GPU Runs:** Offload heavy dark-mode PDFs to a 5-second Colab WeasyPrint script (using inline `<svg>` for rare Unicode glyphs that standard fonts render as `□` boxes). For multi-model GPU sweeps, checkpoint every model to Drive as `.pt` and clear `~/.cache/huggingface/hub/` between models so Colab disk never overflows.

## 6. Pacing & Scope Discipline
- **One focused milestone per turn.** Never bundle a 5-file refactor, a PDF recompile, and release notes into a single giant turn when steady, verified steps are cleaner.
- If a turn runs dense or the user asks to slow down, drop immediately to plain-English bullets and one small checkpoint.
