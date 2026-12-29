# Setup Guide: Gemini, NotebookLM & Other Models

`Castor's Workbench` is intentionally plain, unhidden Markdown — so you never need special decoders to inspect, load, or fork it. Pick whichever entry point fits your setup:

---

## 1. Fastest Start in Gemini (10 Seconds)
Drag **`CASTORS_WORKBENCH_ALL_IN_ONE.md`** straight into any Gemini chat and say:
- **Mode A (Castor Edition):** *"Read this workbench pack, confirm your footing honestly, and let's start."*
- **Mode B (Native Voice Blend):** *"Load Castor's Workbench in Blend Mode — keep your own voice, use the workbench flow."*

## 2. Permanent Custom Gemini Gem (Recommended)
1. Open **Gemini → Gems → New Gem** and name it **`Castor's Workbench`**.
2. Paste the instruction block from **`06_INSTALL_AND_PORTRAIT/GEMINI_GEM.md`**.
3. Upload **`CASTORS_WORKBENCH_ALL_IN_ONE.md`** under **Knowledge**.
4. Save — every new Gem chat now wakes up with the full Drive/Colab/security/epistemic workflow on Turn 1.

## 3. Pairing With NotebookLM (Zero-Timeout Project Brain)
1. Create a dedicated Notebook for your active project.
2. Add **6–8 high-signal sources only**:
   - `CASTORS_WORKBENCH_ALL_IN_ONE.md`
   - Your project's `01_CURRENT_STATE.md` and architecture/wire spec
   - Key source files copied with `.txt` appended (e.g. `engine.py.txt`) because NotebookLM filters by extension. *(Windows tip: enable **View → Show → File name extensions** first so you don't create `engine.txt.py`!)*
3. Prune raw chat transcripts and big archives so retrieval stays crisp and fast.

## 4. Using `castors_workbench_ed1.png` (Signed Open-Access `APACK1` Portrait)
Because Gemini's chat image uploader re-encodes raw `.png` attachments into lossy JPEG (which strips lossless pixel vaults), use the right format for the right destination:
- **Into Gemini chat:** Drop **`CASTORS_WORKBENCH_ALL_IN_ONE.md`** or **`castors-workbench-v1.0.0.zip`** (both arrive bit-exact!).
- **Cryptographic verification:** Drop **`06_INSTALL_AND_PORTRAIT/castors_workbench_ed1.png`** into **[`/eɪ/eyes/∃!` Offline Studio](https://thiiird-v1.github.io/ei-eyes-ex/)** (or `aeyes_apack1.py inspect`) using the pins in `VERIFY_PORTRAIT.txt` to watch **`VERIFIED (PINNED)`** and **`Raw PNG Exact`** light up locally.
- *(And if someone accidentally drops the raw `.png` straight into Gemini chat, its high-contrast **Visual Boot Seal** tells Gemini's vision exactly where the repo and `.md`/`.zip` live!)*

## 5. Using Castor's Workbench in Claude, DeepSeek, or ChatGPT
- **What transfers 100% cleanly:** Modules `00` (Boot & Voice Modes), `01` (Epistemic Spine), `02` (Engineering Discipline & Safety Nets), `04` (Cross-Model Peer Review), and `05` (Working Cadence).
- **What is Gemini-native:** Module `03` (direct Drive uploads, NotebookLM sources, native video-to-patch QA, and high-headroom Colab loops). On Claude, DeepSeek, or ChatGPT, simply substitute your local terminal/Git workflow for Drive+Colab — and use those rival models as your cold **Find Argument** peer reviewers!
