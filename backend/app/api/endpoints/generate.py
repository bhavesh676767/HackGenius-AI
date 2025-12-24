from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter()

@router.post("/")
async def generate_idea(
    db: AsyncSession = Depends(get_db)
):
    """
    Generate hackathon ideas based on requirements.
    """
    return {"message": "Idea generation not implemented yet"}
