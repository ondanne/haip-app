from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="HAIP API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "OK"}

# 정기접종(누락판단) — 입력/출력은 아직 스텁
@app.post("/api/schedule/suggest")
def suggest_schedule(payload: dict):
    # TODO: 규칙엔진 연결 전까지는 더미 응답
    return {
        "plan": [],
        "notes": ["rule engine not connected"],
    }

# 여행자 권고 — 스텁
@app.post("/api/travel/recommend")
def travel_recommend(payload: dict):
    return {
        "country": payload.get("country"),
        "recommendations": [],
        "notes": ["travel engine not connected"],
    }

# 이상반응 안내 — 스텁
@app.post("/api/aefi/guide")
def aefi_guide(payload: dict):
    return {
        "vaccine": payload.get("vaccine"),
        "common": [],
        "alert": [],
        "report_url": None,
    }