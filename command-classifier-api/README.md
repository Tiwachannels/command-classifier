# Command Classifier API

FastAPI backend: text and voice intent classification for telecom IVR-style commands.

## Deploy to Render

1. Push this folder to its own GitHub repo (e.g. `command-classifier-api`).
2. Go to https://dashboard.render.com → **New** → **Web Service**.
3. Connect your GitHub account and select this repo.
4. Render will detect the `Dockerfile` automatically. Confirm:
   - **Environment:** Docker
   - **Instance type:** Free (512MB RAM) is enough with the default `tiny`
     Whisper model. If you need better transcription accuracy, upgrade the
     instance and set the build arg `WHISPER_MODEL_SIZE=base` or `small`.
5. Click **Create Web Service**. First build takes a few minutes (installs
   PyTorch + downloads Whisper weights).
6. Once live, Render gives you a URL like `https://command-classifier-api.onrender.com`.
   Test it: `curl https://command-classifier-api.onrender.com/health`

### Free tier notes
- The free instance spins down after 15 minutes of inactivity. The next
  request will take 30-60s to "wake up" — this is normal, not a bug.
- 750 free instance-hours/month is enough for one always-on service.

## Environment variables
- `WHISPER_MODEL_SIZE` (optional): `tiny` (default), `base`, `small`, etc.
  Larger = more accurate transcription, more RAM/time needed.
- `PORT`: set automatically by Render — the app reads it directly, no action needed.

## Local development
```bash
pip install -r requirements.txt
uvicorn api.main:app --reload --port 8000
```
Docs at `http://localhost:8000/docs`.

## Endpoints
- `GET /health`
- `GET /intents`
- `POST /predict/text` — body: `{"text": "..."}`
- `POST /predict/audio` — multipart form upload, field name `file`
