from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import seed_database, get_schema_summary
from app.sql_analyst import NLToSQLAnalyst

app = FastAPI(title="Natural Language to SQL & Data Analyst Assistant")
seed_database()
analyst = NLToSQLAnalyst()

class SQLQuestionRequest(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/schema")
def schema():
    return {"schema": get_schema_summary()}

@app.post("/ask")
def ask_database(req: SQLQuestionRequest):
    res = analyst.ask(req.question)
    if not res["success"]:
        raise HTTPException(status_code=400, detail=res["error"])
    return {
        "question": req.question,
        "sql_query": res["sql_query"],
        "insight": res["insight"],
        "attempts": res["attempts"],
        "rows": res["dataframe"].to_dict(orient="records")
    }
