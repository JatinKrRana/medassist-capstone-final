# mock_insurance_api.py
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InsRequest(BaseModel):
    age: int
    plan: str
    preexisting: bool

@app.get("/insurance/{patient_id}")
def get_insurance(patient_id: str):
    # demo deterministic logic
    # patient_id used only to vary response in demo
    if patient_id.endswith("A"):
        return {"patient_id": patient_id, "eligible": True, "plan": "premium"}
    return {"patient_id": patient_id, "eligible": False, "plan": "basic", "reason": "demo rule"}

@app.post("/insurance/check")
def post_check(req: InsRequest):
    # same logic as tools_config
    if req.preexisting and req.plan == "basic":
        return {"eligible": False, "reason": "preexisting excluded"}
    if req.age > 75:
        return {"eligible": False, "reason": "manual review required"}
    return {"eligible": True, "reason": "demo"}
