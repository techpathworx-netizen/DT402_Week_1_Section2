# ============================================================
# PRODUCTION deployment manifest, used by ./Dockerfile.
#
# DO NOT `pip install -r requirements.txt` in your Codespace --
# the root devcontainer (../../.devcontainer/devcontainer.json)
# already installs all dev dependencies, including these.
#
# Edit this file only when adding/removing a runtime dependency
# that the deployed Flask app needs in production.
# ============================================================

Flask[async]~=3.1.0
python-dotenv~=1.0.1
Flask-WTF~=1.2.1
Flask-Caching~=2.3.0
pandas~=3.0.2
httpx~=0.27.2
gunicorn~=23.0.0
pip-audit~=2.7.3
ruff~=0.15