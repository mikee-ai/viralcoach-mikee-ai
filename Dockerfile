FROM python:3.12-slim

# Run as non-root for defense in depth
RUN useradd --create-home --uid 10001 app
WORKDIR /home/app/site

# System deps (none needed beyond python — but tini for clean signal handling)
RUN apt-get update && apt-get install -y --no-install-recommends tini ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps as root, run as app
COPY app/pyproject.toml ./pyproject.toml
COPY app/viral_coach_site ./viral_coach_site
COPY app/static ./static
COPY app/templates ./templates
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -e .

# Bundle is mounted as volume at /home/app/site/bundle so we can update without rebuild
RUN mkdir -p /home/app/site/bundle /home/app/site/data \
    && chown -R app:app /home/app

USER app

# Internal port (matches Settings.port default). docker-compose exposes 8011 → 8088.
EXPOSE 8088

# Health check — hits /healthz
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8088/healthz', timeout=3).status==200 else 1)" || exit 1

ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["viral-coach-site"]
