from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.database import get_db
from app.models import user as models_user
from app.schemas.auth import LoginRequest,LoginResponse
from app.core.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/login", response_model=LoginResponse)
def login(form: LoginRequest, db: Session = Depends(get_db)):
    # Ambil user berdasarkan username
    user = db.query(models_user.User).filter(
        models_user.User.username == form.username
    ).first()

    # Validasi username atau password salah
    if not user or not pwd_context.verify(form.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid username or password"
        )

    # Generate JWT token
    access_token = create_access_token(data={"sub":  str(user.id), "id": user.id, "username": user.username,"role": user.role.name, "fullname": user.fullname})

    return {
        "user": {
            "id": user.id,
            "fullname": user.fullname,
            "username": user.username,
            "role": user.role.name.lower(),
            "gmail": user.gmail,
            "created_at": user.created_at,
            "Birthday": user.Birthday,
        },
        "access_token": access_token,
        "token_type": "bearer"
    }
