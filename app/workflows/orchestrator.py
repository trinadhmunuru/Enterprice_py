import asyncio
from app.services.engine import IntelligenceEngine
from utils.logger import logger

async def run_enterprise_workflow(payload: dict):
    """
    Section 4.3: Orchestrates multiple steps including Intelligence Analysis.
    """
    logger.info(f"Workflow started for Transaction ID: {payload.get('transaction_id')}")
    
   
    analysis_result = IntelligenceEngine.run_complex_analysis(payload)
    
    # Step 2: Logic Branching based on Score
    await asyncio.sleep(0.5)  # Simulating async processing delay
    
    if analysis_result['compliance_score'] < 40:
        analysis_result['workflow_status'] = "ESCALATED_FOR_REVIEW"
        logger.warning("Transaction marked as HIGH RISK.")
    else:
        analysis_result['workflow_status'] = "COMPLETED_SUCCESSFULLY"
        logger.info("Transaction approved by logic engine.")
        
    return analysis_result