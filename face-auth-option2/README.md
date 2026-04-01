# Face Authentication 

This version uses the exact flow you described:

1. **Detection / tracking request**
   - The frontend sends frames to `/detect`
   - The backend returns the target coordinates
   - The frontend draws the tracking design on the canvas overlay
   - While waiting for auth, the overlay shows a moving scan bar

2. **Authorization request**
   - The frontend sends a separate request to `/authorize`
   - The backend returns `authorized: true` or `authorized: false`
   - The frontend changes the overlay and top banner to:
     - green → **Target recognized — success**
     - red → **Not authorized — access denied**

---

## What changed

### Frontend behavior
- Live video stays visible all the time
- The first request only tracks the person and returns coordinates
- The second request decides whether access is allowed
- The rectangle overlay is animated while auth is pending
- The top banner updates to success or denied

### Backend behavior
- `/detect` → tracking stage
- `/authorize` → auth stage
- the services are separated, so you can plug in your Python code more easily

---

## Project structure

```text
face-auth-option2/
  frontend/
    src/
      components/
        AuthStatusBanner.jsx
        AuthorizationResultCard.jsx
        CameraPanel.jsx
        ControlButton.jsx
        JsonPanel.jsx
        LogsPanel.jsx
        SettingsPanel.jsx
        StatusBadge.jsx
        TargetSnapshotCard.jsx
        TrackingLegend.jsx
      config/
        appConfig.js
      hooks/
        useAuthorizationFlow.js
        useCameraStream.js
        useDetectionPolling.js
      services/
        recognitionApi.js
      utils/
        drawDetectionScene.js
      App.jsx
  backend/
    app/
      services/
        authorization_service.py
        detection_service.py
        image_decoder.py
        engines/
           deep-face_engine.py
      main.py
```

---

## Backend API

### `POST /detect`
Accepts `multipart/form-data`
- `file` → image blob
- `timestamp`
- `camera_id`

Response example:

```json
{
  "ok": true,
  "detections": [
    {
      "target_id": "target-1",
      "bbox": {
        "x": 160,
        "y": 90,
        "width": 220,
        "height": 320
      },
      "tracking_state": "tracking",
      "label": "Target acquired"
    }
  ],
  "meta": {
    "processing_ms": 14.7
  }
}
```

### `POST /authorize`
Accepts `multipart/form-data`
- `file` → image blob
- `timestamp`
- `camera_id`
- `target_id`

Response example:

```json
{
  "ok": true,
  "authorized": true,
  "target_id": "target-1",
  "message": "Target recognized — success",
  "person": {
    "id": "EMP-001",
    "name": "John Doe"
  },
  "confidence": 0.97
}
```

---

## How to run

### 1) Backend

```bash
cd backend
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the API:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Endpoints:
- `http://localhost:8000/health`
- `http://localhost:8000/detect`
- `http://localhost:8000/authorize`

---

### 2) Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```


