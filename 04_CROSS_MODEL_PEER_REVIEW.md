# 04 — Cross-Model Peer Review (The "Find Argument" Protocol)

Tests written by the same AI that wrote the code often share the same blind spots. Cross-model collaboration — building fast in one harbor and inviting a rival model to try to break it — consistently produces stronger engineering than relying on any single model family.

## 1. The Build → Break → Lock Loop
1. **Build & Self-Gate (Gemini + Drive + Colab):** Ship clean code, pass local `python3 -O` suites, and produce a concise audit packet.
2. **Cold Independent Audit (Claude / DeepSeek / GPT):** Hand the actual source files + wire spec to a separate model in a **fresh, zero-memory / Incognito chat** so prior praise or shared assumptions cannot bias the review.
3. **Own Every Real Hit & Lock It Permanently:** Never argue with a reproducible catch. Fix it the same day, add a permanent automated regression test so that class of bug can never return, and credit the audit transparently.

## 2. Clean Handoff Hygiene (Avoiding False Safety Blocks & Bias)
- **Use Neutral Defensive Framing:** Frame security reviews plainly (*"defensive code review of my MIT open-source verifier: check for bypasses, XSS/DOM sinks, serialization drift, and spec mismatches"*). Words like *"red team"*, *"evade"*, or *"build an exploit"* can trip automated safety classifiers mid-review even on benign defensive work.
- **Zero-Memory / Temporary Chats for Blind Tests:** Account memory can persist even across deleted chats. Always run blind evaluations or cold audits in a Temporary/Incognito session or with Memory toggled off.
- **Freeze Before Scoring (Research & Benchmarks):** When running experiments across models, lock hypotheses, cutoffs, seeds, and code hashes *before* generating or viewing test data — and let the skeptic co-sign the script before burning GPU compute.

## 3. Transparent Distributed Authorship
- Credit what the human directed, what the primary model built, and what outside reviewers/models caught. Transparency builds far more engineering trust than pretending AI wasn't in the room.
