FROM python:3.11-slim

# ffmpeg is required by Whisper to decode audio formats (mp3, m4a, etc.)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Pre-download the Whisper model at build time so the first request isn't
# slow. Defaults to 'tiny' to fit free-tier RAM limits (e.g. Render's 512MB).
# Override at build time with: docker build --build-arg WHISPER_MODEL_SIZE=base .
ARG WHISPER_MODEL_SIZE=tiny
ENV WHISPER_MODEL_SIZE=${WHISPER_MODEL_SIZE}
RUN python -c "import whisper, os; whisper.load_model(os.environ['WHISPER_MODEL_SIZE'])"

EXPOSE 8000

# Render (and most PaaS hosts) inject a PORT env var - fall back to 8000 for
# local/Docker Compose use where PORT isn't set.
CMD uvicorn api.main:app --host 0.0.0.0 --port ${PORT:-8000}
