name: ci-cd

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5

      - uses: actions/setup-python@v6
        with:
          python-version: "3.12"
          cache: pip

      - name: Install dependencies
        run: |
          pip install -r "Guided Project (Weather Dashboard) - Completed/requirements.txt"

      - name: Load the dataset
        working-directory: "Guided Project (Weather Dashboard) - Completed"
        run: python load_data.py

      - name: Lint with ruff
        working-directory: "Guided Project (Weather Dashboard) - Completed"
        run: ruff check .

      - name: Run tests (skip end-to-end)
        working-directory: "Guided Project (Weather Dashboard) - Completed"
        run: pytest -m "not e2e" --cov=app --cov-report=term

  # No deploy job in DT402 — the actual deploy is the opening topic of
  # DT403. Once a platform is chosen there:
  #   - Render auto-deploys on push to main once the service is connected
  #     (no second job needed).
  #   - Fly.io would add a second job that runs `flyctl deploy` with a
  #     FLY_API_TOKEN secret.
  #   - DigitalOcean App Platform also auto-deploys on push.
