# DT402 Guided Project, Completed Reference

This folder is the **completed reference** for the DT402 Guided Project (the sibling `Guided Project (Weather Dashboard)/` folder). Every `TODO` from the starter is filled in: the Flask dashboard runs end to end, the tests pass, the SBOM exists, Dependabot and the GitHub Actions workflow are wired up, and `RELEASE.md` is populated.

It is the end state your fork should reach by the end of Week 7 of DT402.

**Use this folder as a hint, not a shortcut.** Look here only if you are stuck after reading the eLearning materials. Diff your work against it (`diff -u` or VS Code's compare feature) once you have produced your own version, to see what you might have done differently. Copying without understanding teaches very little and is detectable.

## Quick start (Codespaces)

```bash
python load_data.py
flask --app app run --debug --host=0.0.0.0
```

The dashboard at `localhost:5000` will show four charts (temperatures, cold days per month, rolling 7-day mean, forecast) and a filter form.

## What is in here

Identical layout to the starter. The differences from the starter:

- `app.py` has all routes, the `query_db` helper, caching, async, CSRF and error handlers wired in.
- `static/dashboard.css` is the styled version.
- `static/dashboard.js` has the data-driven chart configuration array and the renderChart helper.
- `templates/dashboard.html` is the full template with four canvases and a CSRF filter form.
- `Procfile` declares the production start command.
- `tests/` contains the unit, integration and Playwright end-to-end tests.
- `.github/workflows/ci-cd.yml` runs ruff and pytest on every push.
- `.github/dependabot.yml` opens weekly PRs for pip and github-actions updates.
- `Dockerfile` builds a portable container image for whichever DT403 platform is eventually picked.
- `RELEASE.md` is the release-readiness checklist plus the platform-agnostic deploy and rollback procedures.
- `requirements-dev.txt` pins the development dependencies (pytest, ruff, playwright, cyclonedx-bom).

## Run the completed reference

The Codespace post-create command installs dependencies and runs `load_data.py` automatically, so this folder runs out of the box. Open the Codespace terminal and `flask --app app run --debug --host=0.0.0.0`, then open the forwarded port in your browser.
