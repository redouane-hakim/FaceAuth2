import time
from datetime import datetime
from typing import Any


def run_target_authorization(
    frame,
    timestamp: str | None = None,
    camera_id: str | None = None,
    target_id: str | None = None,
) -> dict[str, Any]:
    """
    Replace this mock with your real face recognition / authorization stage.

    Current demo behavior:
    - waits a little so the frontend can show the loading animation
    - alternates between authorized / denied based on the current second
      so you can test both green and red UI states
    """
    start = time.perf_counter()
    height, width = frame.shape[:2]

    time.sleep(1.15)
    second = datetime.now().second
    authorized = second % 2 == 0

    if authorized:
        message = 'Target recognized — success'
        person = {
            'id': 'EMP-001',
            'name': 'Demo User',
            'department': 'Security',
            'role': 'Authorized profile',
            'email': 'demo.user@example.com',
        }
    else:
        message = 'Not authorized — access denied'
        person = {
            'id': 'UNKNOWN',
            'name': 'Unknown target',
            'department': 'N/A',
            'role': 'Access denied',
            'email': 'N/A',
        }

    return {
        'ok': True,
        'authorized': authorized,
        'target_id': target_id or 'target-demo-1',
        'message': message,
        'person': person,
        'confidence': 0.97 if authorized else 0.41,
        'meta': {
            'processing_ms': round((time.perf_counter() - start) * 1000, 2),
            'camera_id': camera_id,
            'timestamp': timestamp,
            'frame_size': {'width': width, 'height': height},
        },
    }
