from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse

from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.url import URLCreate
from app.services.url_service import URLService
from app.repositories.url_repository import URLRepository

app = FastAPI()

@app.post("/urls")
def create_url(
    url: URLCreate,
    db: Session = Depends(get_db)
):
    return URLService.create_short_url(
        db = db,
        original_url = url.original_url
    )

@app.get("/{short_code}")
def redirect_url(
    short_code: str,
    db: Session = Depends(get_db)
):
    
    url = URLRepository.get_by_short_code(
        db,
        short_code
    )

    if not url:
         raise HTTPException(
            status_code = 404,
            detail = "Short URL not found"
        )

    return RedirectResponse(url.original_url)