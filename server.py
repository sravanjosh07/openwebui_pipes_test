import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from basic_pipe import Pipeline

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

pipeline = Pipeline()

@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/v1/models")
def get_models():
    return {
        "data": [
            {
                "id": "toxicity-checker",
                "object": "model",
                "created": 1677610602,
                "owned_by": "pipeline"
            }
        ]
    }

@app.post("/v1/chat/completions")
def chat_completions(body: dict):
    filtered_body = pipeline.inlet(body)
    return {
        "choices": [
            {
                "message": {
                    "role": "assistant", 
                    "content": filtered_body["messages"][-1]["content"]
                }
            }
        ]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9099)