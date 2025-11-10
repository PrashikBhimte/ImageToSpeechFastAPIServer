import io
import uvicorn
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
from gtts import gTTS
from fastapi.middleware.cors import CORSMiddleware

# from easyOCRModel import OcrReader
from complexOCRModel import SuryaDetectTrocrRecognize

server = FastAPI(title="Image to Audio API")

origins = [
    "*"
]

server.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# ocr_reader = OcrReader()
ocr_reader = SuryaDetectTrocrRecognize()

@server.post("/image-to-audio/", response_class=StreamingResponse)
async def create_audio_from_image(file: UploadFile = File(...)):
    
    image_contents = await file.read()
    
    extracted_text_list = ocr_reader.read_text_from_bytes(image_contents)
    
    if not extracted_text_list.strip():
        extracted_text_list = "No text could be extracted from the image."

    print(f"Extracted Text: {extracted_text_list}")

    try:
        tts = gTTS(text=extracted_text_list, lang='en')

        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        return StreamingResponse(audio_buffer, media_type="audio/mpeg", headers={
            "Content-Disposition": "attachment; filename=speech.mp3"
        })

    except Exception as e:
        return {"error": f"Failed to generate audio: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(server, host="127.0.0.1", port=8000)