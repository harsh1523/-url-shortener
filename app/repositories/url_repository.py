from sqlalchemy.orm import Session
from app.models.url import URL

class URLRepository:

    @staticmethod
    def create_url(
            db: Session,
            original_url: str,
            short_code: str
    ):
        db.add(URL)
        db.commit()
        db.refresh(URL)

        return URL
    
    @staticmethod
    def get_by_original_url(
        db: Session,
        original_url: str
    ):
        return (
            db.query(URL)
            .filter(URL.original_url == original_url)
            .first()
        )
        
    @staticmethod
    def get_by_short_code(
        db: Session,
        short_code: str
    ):
        return(
            db.query(URL)
            .filter(URL.short_code == short_code)
            .first()
        )