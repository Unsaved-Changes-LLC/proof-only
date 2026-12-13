FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY pyproject.toml README.md ./
COPY proof_only ./proof_only
COPY tests ./tests

RUN python -m pip install --upgrade pip  && (python -m pip install -e . || python -m pip install .)

# The image is a runnable verification surface: importing the package must not raise,
# and the suite must pass inside the same interpreter the container ships.
RUN python -c "import proof_only"

CMD ["python", "-m", "pytest", "-q"]
