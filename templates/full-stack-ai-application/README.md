# Full-Stack AI Application Template

A clean separation between web UI, API orchestration, AI capabilities, data, evaluation, and operations. Start with one end-to-end use case and add complexity only when evidence requires it.

## Run the starter API

```bash
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

The starter exposes `GET /health`. Add authentication, persistence, AI providers, and evaluation deliberately; never commit secrets.
