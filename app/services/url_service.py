from sqlalchemy.orm import Session
from app.repositories.url_repository import URLRepository
from app.utils.generator import generate_short_code

class URLService:

    @staticmethod
    def create_short_url(
        db: Session,
        original_url: str
    ):
        
        existing_url = URLRepository.get_by_original_url(
            db,
            original_url
        )

        if existing_url:
            return existing_url
        
        while True:

            short_code = generate_short_code()
            
            if not URLRepository.get_by_short_code(
                db,
                short_code
            ):
                break
        
        return URLRepository.create_url(
            db = db,
            original_url = original_url,
            short_code = short_code
        )