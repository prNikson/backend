from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse


app = FastAPI()
filename = 'data.txt'

origins=["http://frontend:8000",  "http://backend:8000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"mes": "hello, World!"}

@app.post("/set_text")
async def set_text(message: str):
    Path(filename).write_text(message)

@app.get("/get_text", response_class=PlainTextResponse)
async def get_text():
    return Path(filename).read_text(encoding="utf-8")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
