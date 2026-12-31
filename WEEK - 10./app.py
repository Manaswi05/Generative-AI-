from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI(title="DSA Tutor")

models = {}

def load_model(name):
    if name not in models:

        if name == "BERT":
            models[name] = pipeline(
                "question-answering",
                model="distilbert-base-cased-distilled-squad"
            )

        elif name == "DistilGPT2":
            models[name] = pipeline(
                "text-generation",
                model="distilgpt2"
            )

        elif name == "FLAN-T5":
            models[name] = pipeline(
                "text2text-generation",
                model="google/flan-t5-small"
            )

    return models[name]


class TutorRequest(BaseModel):
    question: str
    model: str


@app.get("/")
def home():
    return FileResponse("index.html")


@app.post("/ask")
def ask_question(data: TutorRequest):

    try:
        model = load_model(data.model)

        if data.model == "BERT":
            result = model(
                question=data.question,
                context=(
                    "A stack is a linear data structure that "
                    "follows Last In First Out. "
                    "A queue follows First In First Out. "
                    "A binary search tree stores data in nodes. "
                    "Binary search works on sorted arrays."
                )
            )
            answer = result["answer"]

        elif data.model == "DistilGPT2":
            result = model(
                data.question,
                max_new_tokens=80,
                num_return_sequences=1
            )
            answer = result[0]["generated_text"]

        else:
            result = model(
                data.question,
                max_new_tokens=100
            )
            answer = result[0]["generated_text"]

        return {
            "model": data.model,
            "answer": answer
        }

    except Exception as e:
        return {"error": str(e)}