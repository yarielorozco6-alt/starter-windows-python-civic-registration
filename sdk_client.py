"""Client for the on-premise liveness service (port 8093)."""
import base64
import os

import httpx


class LivenessClient:
    def __init__(self, base_url: str | None = None) -> None:
        self.base_url = base_url or os.environ.get("FACE_SDK_URL", "http://127.0.0.1:8093")

    def check(self, image: bytes) -> dict:
        resp = httpx.post(
            f"{self.base_url}/api/v1/liveness/detect",
            json={"image": base64.b64encode(image).decode()},
            timeout=30,
        )
        data = resp.json()
        if "pass" not in data:  # error envelope: {success, code, message, result}
            raise ValueError(data.get("message", "liveness check failed"))
        return {"passed": data["pass"], "score": data["score"], "result": data["result"]}
