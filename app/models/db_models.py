from sqlalchemy import Column, Integer, String, Float
from app.db.session import Base

class ComplianceRecord(Base):
    __tablename__ = "compliance_records"
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, index=True)
    department = Column(String)
    amount = Column(Float)
    compliance_score = Column(Float)