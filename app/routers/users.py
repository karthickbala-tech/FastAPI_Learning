from fastapi import APIRouter, Depends
from ..core.security import get_current_user
from .. import schemas

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=schemas.UserResponse)
def read_current_user(current_user = Depends(get_current_user)):
    return current_user