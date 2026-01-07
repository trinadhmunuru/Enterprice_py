from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.db_models import ComplianceRecord
from app.models.schemas import ComplianceRequest
from app.services.engine import IntelligenceEngine
from app.workflows.orchestrator import run_enterprise_workflow
from utils.logger import logger

router = APIRouter()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

# INTELLIGENCE ENGINE (3 POSTS)
@router.post("/intelligence/analyze", tags=["1. Intelligence-Engine"])
async def analyze_realtime(payload: ComplianceRequest):
    return IntelligenceEngine.run_complex_analysis(payload.dict())

@router.post("/intelligence/batch", tags=["1. Intelligence-Engine"])
async def batch_process(payload: list[ComplianceRequest]):
    return {"status": "Batch processing started", "count": len(payload)}

@router.post("/intelligence/validate", tags=["1. Intelligence-Engine"])
async def validate_rules(payload: ComplianceRequest):
    return {"status": "Rules Validated", "id": payload.transaction_id}

# WORKFLOWS (3 POSTS)
@router.post("/workflow/trigger", tags=["2. Enterprise-Workflows"])
async def trigger_workflow(payload: ComplianceRequest, db: Session = Depends(get_db)):
    result = await run_enterprise_workflow(payload.dict())
    new_record = ComplianceRecord(
        transaction_id=payload.transaction_id,
        department=payload.department,
        amount=payload.amount,
        compliance_score=result['compliance_score']
    )
    db.add(new_record)
    db.commit()
    return result

@router.post("/workflow/escalate", tags=["2. Enterprise-Workflows"])
async def escalate(txn_id: str):
    return {"id": txn_id, "action": "ESCALATED"}

@router.post("/workflow/sync", tags=["2. Enterprise-Workflows"])
async def sync(txn_id: str):
    return {"id": txn_id, "sync": "COMPLETED"}

# SUMMARY (1 GET)
@router.get("/intelligence/summary", tags=["3. Monitoring"])
def get_summary(db: Session = Depends(get_db)):
    total = db.query(ComplianceRecord).count()
    return {"total_records": total, "status": "Healthy"}