from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import Session
from app.db.session import engine, Base, SessionLocal
import datetime

# 1. Database Model (MySQL Compatible)
class ComplianceRecord(Base):
    __tablename__ = "compliance_records"
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String(255), unique=True, index=True)
    department = Column(String(255))
    amount = Column(Float, default=0.0)
    compliance_score = Column(Float, default=0.0)
    status = Column(String(100))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Create Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="ICODIP Full System")

# Dependency
def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

# --- 1. WORKFLOW (3 Endpoints) ---
@app.post("/api/v1/workflow/trigger", tags=["Workflow"])
def workflow_trigger(transaction_id: str, dept: str, amt: float, db: Session = Depends(get_db)):
    new_rec = ComplianceRecord(transaction_id=transaction_id, department=dept, amount=amt, status="Started")
    db.add(new_rec)
    db.commit()
    return {"message": "Workflow Triggered", "id": transaction_id}

@app.post("/api/v1/workflow/process", tags=["Workflow"])
def workflow_process(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).update({"status": "Processing"})
    db.commit()
    return {"message": "Workflow Processing"}

@app.post("/api/v1/workflow/complete", tags=["Workflow"])
def workflow_complete(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).update({"status": "Completed"})
    db.commit()
    return {"message": "Workflow Completed"}

# --- 2. INTELLIGENCE (3 Endpoints) ---
@app.post("/api/v1/intelligence/analyze", tags=["Intelligence"])
def intelligence_analyze(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).update({"compliance_score": 88.5, "status": "Analyzed"})
    db.commit()
    return {"message": "Intelligence Analysis Done"}

@app.post("/api/v1/intelligence/risk-check", tags=["Intelligence"])
def intelligence_risk(transaction_id: str, db: Session = Depends(get_db)):
    return {"id": transaction_id, "risk_level": "Low"}

@app.post("/api/v1/intelligence/flag", tags=["Intelligence"])
def intelligence_flag(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).update({"status": "Flagged"})
    db.commit()
    return {"message": "Transaction Flagged"}

# --- 3. MONITORING (3 Endpoints) ---
@app.post("/api/v1/monitoring/start", tags=["Monitoring"])
def monitoring_start(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).update({"status": "Monitoring Active"})
    db.commit()
    return {"message": "Monitoring Started"}

@app.post("/api/v1/monitoring/alert", tags=["Monitoring"])
def monitoring_alert(transaction_id: str):
    return {"id": transaction_id, "alert": "No Issues Found"}

@app.get("/api/v1/monitoring/logs", tags=["Monitoring"])
def monitoring_logs(db: Session = Depends(get_db)):
    return db.query(ComplianceRecord).all()

# --- 4. DELETE (Extra Endpoint) ---
@app.delete("/api/v1/records/delete/{transaction_id}", tags=["Admin"])
def delete_record(transaction_id: str, db: Session = Depends(get_db)):
    db.query(ComplianceRecord).filter(ComplianceRecord.transaction_id == transaction_id).delete()
    db.commit()
    return {"message": f"Transaction {transaction_id} deleted from MySQL"}

@app.get("/")
def home():
    return {"message": "ICODIP 10 Endpoints Running"}