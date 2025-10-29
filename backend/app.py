from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/predict-attrition")
def predict_attrition(emp_id: int):
    # Dummy prediction logic
    return {"emp_id": emp_id, "attrition_risk": "Low"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)
