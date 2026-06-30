# Dockerfile, develop in Week 7 Section 2.
#
# TODO Week 7 Section 2:
#   Replace this comment block with the six-line Dockerfile from the
#   Week 7 Section 2 tutorial. The image:
#     - Starts from python:3.12-slim.
#     - Installs requirements.txt.
#     - Copies the project in.
#     - Runs load_data.py to populate the SQLite database.
#     - Exposes port 8000.
#     - Starts gunicorn bound to 0.0.0.0:8000.
#
#   You do not need to deploy this image as part of DT402; the actual
#   deploy is the opening topic of DT403. Committing the Dockerfile
#   now means the repository is portable across platforms (Render uses
#   the Procfile, Fly.io uses the Dockerfile, others read either).
