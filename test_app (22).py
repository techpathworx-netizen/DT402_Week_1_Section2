# DT402 Guided Project, London Outreach Weather Dashboard

A Flask data dashboard for the fictional London Outreach charity. You start
with this templated skeleton and develop it, section by section across
Weeks 5, 6 and 7 of DT402, into a complete, tested, release-ready
data dashboard.

## Quick start (GitHub Codespaces)

1. Click the green **Code** button on the repository page, then **Codespaces**, then **Create codespace on main**.
2. Wait 30 to 60 seconds for the container to build. The post-create command installs all Python dependencies and runs `load_data.py` for you, so the SQLite database is ready before you open the editor.
3. Open the Codespace terminal and run:

   ```bash
   flask --app app run --debug --host=0.0.0.0
   ```

4. A "Port forwarded" toast appears in VS Code (port 5000). Click **Open in Browser**.

You should now see the project's current state in your browser. Right now it shows a placeholder message because none of the sections has been completed yet. Your job, across Weeks 5, 6 and 7, is to address every `TODO` marker in the project files and watch the dashboard grow.

No local Python install is required. Everything runs inside the Codespace.

## Working methodology

This project is built **incrementally** across eleven tutorial sections (four in Week 5, four in Week 6, and three tutorial sections in Week 7 plus a reflective close). Each section of the eLearning materials is a small tutorial that walks you through the files and the `TODO` markers it asks you to complete.

The pattern, every section:

1. **Read the corresponding section** of the eLearning materials (Week 5, 6 or 7 of DT402).
2. **Open the named file** in your Codespace.
3. **Find the `TODO` markers tagged with this week and section** (the Todo Tree extension in the bottom-left panel makes this easy).
4. **Write the code described in the tutorial step.**
5. **Save the file.** The Flask server is running with `--debug`, so it reloads automatically.
6. **Refresh your browser preview** and confirm the change is visible.
7. **Commit your work** at the end of each section.

If you get stuck, a completed reference is in the sibling folder `Guided Project (Weather Dashboard) - Completed/`. Treat it as a hint, not a shortcut. Diffing your work against it teaches more than copying it.

### Why the starter does not "just work"

The starter is a deliberate skeleton. Each `TODO` is an explicit gap. Until you complete it, one of three things will happen:

- A placeholder string appears on the page instead of a proper response.
- An endpoint raises `NotImplementedError` (visible as a 500 in your browser).
- A piece of the dashboard is simply missing.

Each of these is the project asking for the next step of your work. Read the error or the page state, find the matching `TODO`, and address it.

## File layout

```
.
├── .devcontainer/devcontainer.json   # Codespaces configuration (do not edit)
├── .env.example                      # Documents required env vars
├── .github/
│   ├── dependabot.yml                # Weekly dependency PRs (TODO Week 7 §3)
│   └── workflows/ci-cd.yml           # Run tests on push (TODO Week 7 §2)
├── .gitignore                        # Ignores secrets and runtime artefacts
├── Dockerfile                        # Portable container image (TODO Week 7 §2)
├── Procfile                          # Production start command (TODO Week 6 §4)
├── README.md                         # This file
├── RELEASE.md                        # Release-readiness checklist (TODO Week 7 §3)
├── app.py                            # Flask backend; the bulk of your work
├── load_data.py                      # CSV to SQLite, already complete
├── pytest.ini                        # Pytest config (markers for slow tests)
├── requirements.txt                  # Pinned production dependencies
├── requirements-dev.txt              # Pinned development dependencies (TODO Week 7 §1)
├── data/
│   └── open-meteo-london.csv         # The Open-Meteo historical dataset
├── instance/
│   └── dashboard.db                  # SQLite database (generated, gitignored)
├── static/
│   ├── dashboard.css                 # Page styling (TODO Week 5 §3)
│   └── dashboard.js                  # Fetch + Chart.js (TODOs across both weeks)
├── templates/
│   └── dashboard.html                # The dashboard page (TODOs across both weeks)
└── tests/
    ├── conftest.py                   # Shared fixtures (TODO Week 7 §1)
    ├── test_db.py                    # Unit test (TODO Week 7 §1)
    ├── test_app.py                   # Integration tests (TODO Week 7 §1)
    └── test_e2e.py                   # End-to-end test (TODO Week 7 §1)
```

## End-of-week milestones

By the end of **Week 5** the project will:

- Show a styled welcome page at `/`.
- Serve JSON from `/api/temperatures` and `/api/cold_days_by_month`.
- Render those two endpoints as charts on the dashboard.
- Handle 404 and 500 errors cleanly.
- Log every request to `app.log`.

By the end of **Week 6** the project will additionally:

- Cache the temperatures endpoint with a 5-minute TTL.
- Serve a third chart (rolling 7-day mean).
- Pull a 7-day forecast from Open-Meteo (async) and render a fourth chart.
- Have a CSRF-protected filter form that re-renders for a chosen month.
- Pass an accessibility audit (keyboard navigation, 200% zoom, contrast).

By the end of **Week 7** the project will additionally:

- Have a pytest suite covering one unit, two integration and one end-to-end concern.
- Run those tests on every push via GitHub Actions.
- Be **release-ready** (a portable container image via the Dockerfile, a verified local production run via gunicorn). The actual public deployment is the opening topic of DT403.
- Have a committed `sbom.json` (CycloneDX format) listing every dependency.
- Have Dependabot enabled (weekly PRs for pip and github-actions).
- Have a tick-box `RELEASE.md` with the pre-release checks, a platform-agnostic deploy procedure and a documented rollback plan.

## Troubleshooting

**Codespace will not finish building.** Check the **Codespace logs** in the VS Code Command Palette (`Codespaces: View Creation Log`). Most issues are network glitches; rebuilding usually fixes them.

**`load_data.py` fails with `FileNotFoundError`.** Check `data/open-meteo-london.csv` is present. It ships as part of the starter and should not be removed.

**`flask --app app run` errors on import.** Either an unaddressed `TODO` is raising `NotImplementedError`, or `instance/dashboard.db` is missing. Run `python load_data.py` first.

**Port 5000 not forwarded.** Open the VS Code **Ports** panel and confirm port 5000 is listed. If not, click **Forward a Port** and add 5000. The forwarded URL is the one to open in the browser.

**Browser preview shows "Welcome route not yet implemented".** This is correct. Complete Week 5 Section 1 of the eLearning materials to replace it with a real welcome page.

**My change does not appear in the browser.** Check the Flask terminal for an error. Confirm you saved the file. As a last resort, restart the Flask server with Ctrl+C and re-running the command.
