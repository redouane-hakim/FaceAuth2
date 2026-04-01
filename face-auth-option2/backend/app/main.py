from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from app.services.authorization_service import run_target_authorization
from app.services.detection_service import run_person_detection
from app.services.image_decoder import decode_uploaded_image

app = FastAPI(title='Face Authentication API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


@app.get('/health')
def health_check():
    return {
        'ok': True,
        'service': 'face-auth-backend',
        'flow': {
            'detect': '/detect',
            'authorize': '/authorize',
        },
        'message': 'Backend is running.',
    }


@app.post('/detect')
async def detect_people(
    file: UploadFile = File(...),
    timestamp: str | None = Form(default=None),
    camera_id: str | None = Form(default=None),
):
    try:
        file_bytes = await file.read()
        if not file_bytes:
            raise HTTPException(status_code=400, detail='Uploaded image is empty.')

        frame = decode_uploaded_image(file_bytes)
        return run_person_detection(frame, timestamp=timestamp, camera_id=camera_id)
    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except Exception as error:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f'Detection failed: {error}') from error


@app.post('/authorize')
async def authorize_target(
    file: UploadFile = File(...),
    timestamp: str | None = Form(default=None),
    camera_id: str | None = Form(default=None),
    target_id: str | None = Form(default=None),
):
    try:
        file_bytes = await file.read()
        if not file_bytes:
            raise HTTPException(status_code=400, detail='Uploaded image is empty.')

        frame = decode_uploaded_image(file_bytes)
        return run_target_authorization(
            frame,
            timestamp=timestamp,
            camera_id=camera_id,
            target_id=target_id,
        )
    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except Exception as error:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f'Authorization failed: {error}') from error
