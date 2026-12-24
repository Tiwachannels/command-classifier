# Telecom Voice and Text Command Classifier


#  Experience the live demo version of this project at the following link
#  https://voice-text-command-classifier.streamlit.app/

Classifies telecom customer commands, typed or spoken, into 16 intents such as balance checks, airtime recharge, SIM blocking and fraud reports.

## How it works

1. Audio is transcribed with OpenAI Whisper (text input skips this step).
2. A TF-IDF and logistic regression model predicts the intent.
3. Predictions below 35% confidence are returned as `unrecognized`.

The model is trained on 640 synthetic examples, including casual and Nigerian Pidgin phrasing, so performance on real customer speech may differ.

## Project structure

```
command-classifier-api/   FastAPI backend, model, data and Dockerfile
command-classifier-ui/    Streamlit interface
```

## Run locally

You need Python 3.11 or later, and FFmpeg for audio input.

Start the API:

```bash
cd command-classifier-api
pip install -r requirements.txt
uvicorn api.main:app --reload
```

In a second terminal, from the project root, start the interface:

```bash
cd command-classifier-ui
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The interface connects to `http://localhost:8000` by default. Set `API_URL` to use another address.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/intents` | List supported intents |
| POST | `/predict/text` | Classify text: `{"text": "check my balance"}` |
| POST | `/predict/audio` | Classify an audio file (form field `file`) |

Interactive documentation is available at `http://localhost:8000/docs`.

## Docker (API only)

```bash
cd command-classifier-api
docker build -t command-classifier .
docker run -p 8000:8000 command-classifier
```

Set `WHISPER_MODEL_SIZE` at build time to change the Whisper model (default: `tiny`).

## Retrain the model

```bash
cd command-classifier-api
python models/train_baseline.py
```
