FROM python:3.8.20-slim-bookworm

ARG SENTRY_RELEASE

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000 \
    SENTRY_RELEASE=${SENTRY_RELEASE}

LABEL org.opencontainers.image.source="https://github.com/DamienLadoux/Python-OC-Lettings-FR" \
      org.opencontainers.image.revision="${SENTRY_RELEASE}"

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --upgrade pip \
    && python -m pip install --requirement requirements.txt

COPY . .
RUN python manage.py collectstatic --noinput \
    && sed -i 's/\r$//' docker-entrypoint.sh \
    && chmod +x docker-entrypoint.sh \
    && groupadd --system django \
    && useradd --system --gid django --home-dir /app django \
    && chown -R django:django /app

USER django

EXPOSE 8000

ENTRYPOINT ["./docker-entrypoint.sh"]
