from fastapi import APIRouter
from controllers.compliance_controller import check_compliance,query_ai

router = APIRouter(prefix="/compliance")

@router.post("/check")
async def compliance_check(data: dict):
    return check_compliance(data)

@router.post("/query")
async def query_search(data: dict):
    return query_ai(data)