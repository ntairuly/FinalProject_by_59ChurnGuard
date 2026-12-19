# ChurnGuard backup

## Codespaces preview (online)

The team preview runs on port **8559**. In VS Code connected to Codespaces, open
**Ports → 8559 → Open in Browser**. If the port is not listed, choose **Forward a
Port**, enter **8559**, and keep **Port Visibility** set to **Private**. This
preview needs an active Codespace and internet. Stopping the Codespace stops
the preview.

## Download and set up on Windows x64 (online once)

1. Open the repository's [main branch](https://github.com/ntairuly/FinalProject_by_59ChurnGuard/tree/main)
   and choose **Code → Download ZIP**. Extract the whole archive to a short
   local path such as `C:\Demo`. Do not run the files from inside the ZIP.
2. Install [Python 3.14 for Windows x64](https://www.python.org/downloads/)
   (standard, non-free-threaded build). Open the extracted folder containing
   [app.py](../app.py) in **local** VS Code. Check that the status bar is not
   connected to Codespaces.
3. In a local PowerShell terminal, run `.\SETUP_WINDOWS.bat`. It creates a
   local environment, installs the pinned dependencies, checks them with pip
   and tests the saved model. Wait for **Setup complete** before going offline.
   A Linux virtual environment from Codespaces cannot be reused on Windows.

## Start and rehearse offline

1. Run `.\CHECK_BACKUP.bat` for a **PASS**, then run `.\START_OFFLINE.bat`
   (or double-click it). The launcher opens your default browser after the
   local server is healthy. If it does not open, use the printed address
   (normally `http://127.0.0.1:8559/`). [run_app.bat](../run_app.bat) also
   starts the backup after setup. Keep the window open; press **Ctrl+C** there
   to stop the server.
2. For the rehearsal, stop the local server and disconnect the laptop from the
   internet manually. Restart the backup, reload its local page, and visit all
   three tabs. In **Live Prediction**, **Reset → Predict** should show
   **Likely to stay**. Load the complaint what-if and press **Predict** again:
   **Likely to leave**, with one changed input. Review the matrix, Customer 76
   and Wrap-up in **Model Evaluation**. Restore internet connectivity afterward.
3. On exam day, keep the local tab ready alongside the
   [public Streamlit app](https://churnguard59.streamlit.app/). Share the public
   link with the instructor, not the private preview or the laptop's local URL.

## Troubleshooting

- **Setup or smoke check fails:** read the terminal error, confirm Python
  3.14 x64 and internet access, and check that both model files under
  `artifacts` were extracted. Rerun setup online. If the existing `.venv`
  is incompatible, rename it (for example, to `.venv.old`) before retrying.
- **Port 8559 is not available:** stop your previous backup with **Ctrl+C**
  or close the other application using the port, then retry. The launcher
  does not reuse someone else's server.
- **Moved folder:** keep the extracted project in its final location after
  setup. If it moves, rename the old `.venv` and run setup again while online.
