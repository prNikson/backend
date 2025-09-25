from fastapi import FastAPI
from pathlib import Path


app = FastAPI()
filename = 'data.txt'

@app.get("/")
def root():
    return {"mes": "hello, World!"}

@app.post("/set_text")
async def set_text(message: str):
    Path(filename).write_text(message)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
