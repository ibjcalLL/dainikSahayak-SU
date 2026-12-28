FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir --require-hashes -r requirements.txt \
    && useradd --create-home --uid 10001 appuser

COPY --chown=appuser:appuser src ./src
USER appuser

EXPOSE 8080
CMD ["uvicorn", "dainik_sahayak_api.main:app", "--app-dir", "src", "--host", "0.0.0.0", "--port", "8080"]
