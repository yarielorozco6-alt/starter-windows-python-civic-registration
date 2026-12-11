# Civic Registration Liveness Check using FaceOnLive SDK Windows Python

> Verify that a person registering online is physically present.

**Engine:** Liveness service, port 8093  
**Deployment:** On-premise Windows  
**Language:** Python  
**SDK repo:** [Face-Liveness-Detection-SDK-Windows](https://github.com/FaceOnLive/Face-Liveness-Detection-SDK-Windows)

## About the use case

Registration portals must block printed photos and screen replays. Rate-limit attempts so one device cannot run many checks.

## Files

- `main.py`
- `sdk_client.py`
- `requirements.txt`

## Run it

1. Run `pip install -r requirements.txt`.
2. Start the liveness service on port 8093 and activate it.
3. Run `uvicorn main:app --port 8000`.

## How it works

```
Browser  ->  Backend (Python, :8000)  ->  FaceOnLive service (:8093)  ->  decision
```

The SDK does the biometric work on-premise. This project only moves data between the screen and the SDK and turns the result into a decision.

## Troubleshooting

- **Error -19, image not suitable.** Send a clear, decodable JPEG with one face.
- **No authentication on the service.** Keep it on 127.0.0.1 or behind a gateway before exposing it.

## Configuration

| Setting | Default | Purpose |
|---|---|---|
| `FACE_SDK_URL` | `http://127.0.0.1:8093` | Address of the on-premise service |

## Contributing

Corrections and small fixes are welcome. For SDK licensing questions, use the contact details in the organization profile.
