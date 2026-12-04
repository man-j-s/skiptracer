from fastapi import Depends, APIRouter, HTTPException
from backend.routes.auth import get_current_user
from backend.models.user import User
from backend.models.search import Search
from backend.models.result import Result
from backend.database import SessionLocal

router = APIRouter()

@router.get("/results/{search_id}")
def get_results(search_id: int, user_verify: User = Depends(get_current_user)):
    db = SessionLocal()
    search = db.query(Search).filter(Search.id == search_id, Search.user_id == user_verify.id).first()
    if not search:
        raise HTTPException(status_code=404, detail="Search not found")
    results = db.query(Result).filter(Result.search_id == search_id).order_by(Result.confidence.desc().nullslast()).all()
    return results