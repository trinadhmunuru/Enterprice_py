from pydantic import BaseModel

class ComplianceRequest(BaseModel):
    transaction_id: str
    department: str
    amount: float
    risk_index: float