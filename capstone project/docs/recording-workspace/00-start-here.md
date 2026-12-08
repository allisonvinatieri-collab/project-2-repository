# Recording workspace — start here

This folder puts the recording materials in order. The numbered pages link to the original files; no code, data, or submission files have been moved or duplicated.

1. [Video 1 — build and AI check](01-video-1.md) — maximum 6 minutes.
2. [Video 2 — technical walkthrough](02-video-2.md) — maximum 10 minutes.
3. [Video 3 — committee presentation](03-video-3.md) — maximum 8 minutes; begin with the app already running.
4. [After recording — transcripts and submission](04-after-recording.md).

## Before you begin

Open this folder in VS Code and use **Open Preview** on a numbered Markdown page to follow its links. Keep the speaking draft open beside the material you are showing. In VS Code, right-click a tab and choose **Split Right** to keep the script visible. Links open existing local files; the app itself must be started separately.

From a PowerShell terminal in the `capstone project` folder:

```powershell
.\.venv\Scripts\Activate.ps1
streamlit run capstone_app.py
```

Open the local URL printed by Streamlit. The default should show `v2-reconstructed`, a 65% BIL / 35% VT candidate, 6.10% historical net return, 5.28% volatility, and DEFER. If your environment has not been installed, follow [README setup](../../README.md#run-locally) first.

Set up your webcam and microphone, keep your key off screen, and rehearse with a timer. The scripts are speaking drafts; the `transcript-video-*.txt` files must be replaced with corrected transcripts of what you actually say.
