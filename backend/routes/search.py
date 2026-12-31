####################################################
###DEBTOR SEARCH FIELDS. THIS WILL SHOW THE OUTPUT##
####################################################

from pydantic import BaseModel
from typing import Optional
from fastapi import Depends, APIRouter
from backend.routes.auth import get_current_user
from backend.models.user import User
from backend.models.search import Search
from backend.database import SessionLocal
from backend.services.serper import serper_search
from backend.models.result import Result
from backend.services.classify import classify_url
from backend.services.scoring import score_result
from backend.services.email_guess import email_guess
from backend.services.email_check import check_email_mx
from backend.models.email import Email
from datetime import datetime, timedelta
from backend.config import DAILY_SEARCH_LIMIT
from fastapi import HTTPException

router = APIRouter()

class SearchDebtor(BaseModel):
    name : str
    city : str
    province : str
    phone : Optional[str] = None
    employer : Optional[str] = None
    email : Optional[str] = None
    employer_domain : Optional[str] = None

@router.post("/search")
def search(request : SearchDebtor, user_verify : User = Depends(get_current_user)):
    db = SessionLocal()

    limit_since = datetime.utcnow() - timedelta(hours=24)
    daily_search = db.query(Search).filter(Search.user_id == user_verify.id, Search.searched_at >= limit_since).count()
    if daily_search >= DAILY_SEARCH_LIMIT:
        raise HTTPException(status_code=429, detail="You have reached your daily search limit")

    new_search = Search(user_id = user_verify.id, name = request.name, email = request.email, city = request.city, province = request.province, phone = request.phone, employer = request.employer)
    db.add(new_search) #creating Search row in db. 
    db.commit() #adding to the db.
    name_split = request.name.split()
    first = name_split[0]
    if len(name_split) == 1:
        last = ""
    else:
        last = name_split[-1]
    # print(first, last)
    if request.employer_domain:
        guesses = email_guess(first, last, request.employer_domain)
        for guess in guesses:
            mx = check_email_mx(guess["email"])
            # Build database row from this
            new_email = Email( 
                search_id = new_search.id,
                email = guess["email"],
                is_inferred = True,
                mx_check = mx,
                found_publicly = False,
                confidence = guess["confidence"],
                note = guess["note"],  
            )
            db.add(new_email)
            
    query = f"{request.name} {request.city}"
    results = serper_search(query)
        
    for item in results:
        result_type = classify_url(item["link"])
        score = score_result(item, request.name, request.city, request.employer, result_type)
        new_result = Result(search_id=new_search.id, type=result_type, url=item["link"], title=item.get("title"), snippet=item.get("snippet"), is_inferred=False, confidence=score)
        db.add(new_result)
    db.commit()

    return{"search_id" : new_search.id, "name" : request.name,  "city":request.city, "user": user_verify.email, "results": results
}

@router.get("/search/history")
def search_history(user_verify: User = Depends(get_current_user)):
    db = SessionLocal()
    results = db.query(Search).filter(Search.user_id == user_verify.id).all()
    return results
# def search_history(user_verify : User = Depends(get_current_user), db = Depends(get_db)):
#     # db = SessionLocal() #start a db session but it does not closes it
#     # db = Depends(get_db) #not to include as separate variable inside function, as call will be done by now
#     db.query(Search).filter(Search.user_id == user_verify.id).all()   
#     return db.query(Search).filter(Search.user_id == user_verify.id).all()

@router.get("/search/{id}")
def get_search(id: int, user_verify: User = Depends(get_current_user)):
    db = SessionLocal()
    search_result = db.query(Search).filter(Search.id == id, Search.user_id == user_verify.id).first()
    return search_result

#SessionLocal() this is to start a db session. 

@router.get("/results/{search_id}/emails")
def get_emails(search_id: int, user_verify: User = Depends(get_current_user)):
    db = SessionLocal()
    search = db.query(Search).filter(Search.id == search_id, Search.user_id == user_verify.id).first()
    if not search:
        raise HTTPException(status_code=404, detail="Search not found")
    emailss = db.query(Email).filter(Email.search_id == search_id).order_by(Email.confidence.desc().nullslast()).all()
    return emailss