import os
import tempfile
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from analyze import analyze_cuts

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health():
  return {"status": "ok", "service": "remixcut-api"}


@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
  suffix = os.path.splitext(file.filename or "video.mp4")[1] or ".mp4"
  with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
    tmp.write(await file.read())
    tmp_path = tmp.name

  try:
    result = analyze_cuts(tmp_path)
    return result
  finally:
    if os.path.exists(tmp_path):
      os.remove(tmp_path)
      
