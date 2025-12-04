from fastapi import FastAPI, HTTPException
from runner import run_advice_agent

app = FastAPI()


@app.get("/health")
async def health():
    return {"message": "OK"}


@app.post("/generate-advice")
async def generate_advice(input: dict):
    try:
        print(input)
        result = await run_advice_agent(input)
        return result
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=f"조언 생성 중 오류 발생: {str(e)}")
