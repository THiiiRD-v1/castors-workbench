#!/usr/bin/env python3
"""
Castor's Workbench — Universal 1-Click Drive -> Colab Runner (v1.0.0)
=====================================================================
Paste into a single Google Colab cell (or run directly) to execute any script
uploaded by Gemini into Google Drive:
  - Forces Drive cache refresh (`force_remount=True`) so newly uploaded scripts appear immediately
  - Auto-discovers the script via `rglob(...)` (immune to slash/symbol folder rewrites)
  - Runs under `python3 -B -O` (fail-closed zero-assert check, no __pycache__ clutter)
  - Explicitly prints full `stdout` and `stderr` (Colab hides child stdout otherwise)
  - Auto-downloads the newest generated output ZIP locally so you keep dual copies (Drive + local)

Zero `assert` statements (`python3 -O` safe).
"""

from pathlib import Path
import subprocess
import sys

SCRIPT_NAME = "your_patcher_or_runner.py"   # <-- Change ONLY this filename
DOWNLOAD_GLOB = "*.zip"                     # <-- Optional: set "" to skip local auto-download


def run_drive_script(script_name: str = SCRIPT_NAME, download_glob: str = DOWNLOAD_GLOB) -> int:
    from google.colab import drive, files  # Imported here so local syntax audits pass outside Colab

    drive.mount("/content/drive", force_remount=True)
    root = Path("/content/drive/MyDrive")
    hits = sorted(root.rglob(script_name))
    if not hits:
        raise FileNotFoundError(
            f"Could not find {script_name!r} anywhere under {root}. "
            "Verify the upload finished in Google Drive and re-run."
        )

    script = hits[0]
    if len(hits) > 1:
        print(f"[INFO] Multiple matches found; running most recently modified copy:")
        hits.sort(key=lambda p: p.stat().st_mtime, reverse=True)
        script = hits[0]

    print(f"[FOUND] {script}")
    res = subprocess.run(
        [sys.executable, "-B", "-O", str(script)],
        capture_output=True,
        text=True,
    )
    if res.stdout:
        print(res.stdout)
    if res.returncode != 0:
        if res.stderr:
            print(res.stderr, file=sys.stderr)
        raise SystemExit(res.returncode)

    if download_glob:
        outputs = sorted(
            script.parent.glob(download_glob),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if outputs:
            newest = outputs[0]
            print(f"[DOWNLOADING LOCAL BACKUP] {newest.name} ({newest.stat().st_size / 1024:.1f} KB)")
            files.download(str(newest))
    return 0


if __name__ == "__main__":
    raise SystemExit(run_drive_script())
