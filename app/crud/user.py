from sqlalchemy.orm import Session
from app.models import user as models_user
from app.schemas.user import UserCreate
from passlib.context import CryptContext
from app.schemas.user import UserUpdate
import qrcode
import base64
from io import BytesIO
import json
import re




pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


   

def get_users(db: Session):
    return db.query(models_user.User).all()

def get_user(db: Session, user_id: int):
    return db.query(models_user.User).filter(models_user.User.id == user_id).first(
    
)



def is_base64_image(data: str):
    return bool(re.match(r'^data:image\/(png|jpg|jpeg);base64,', data))


def create_user(db: Session, user_create: UserCreate):
    if not isinstance(user_create.password, str):
        raise ValueError("Password must be a string!")

    if user_create.foto:
        if not is_base64_image(user_create.foto):
            raise ValueError("Foto harus berupa base64 dengan format data:image/jpeg;base64,...")

    hashed_password = pwd_context.hash(user_create.password)
    db_user = models_user.User(
        fullname=user_create.fullname,
        username=user_create.username,
        password=hashed_password,
        gmail=user_create.gmail,
        Birthday=user_create.Birthday,
        foto = user_create.foto,
        role=user_create.role
    )
  

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    qr_data = {
    "id": db_user.id,
    "username": db_user.username,
    "role": db_user.role
    }

    qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
    )

    qr.add_data(json.dumps(qr_data))
    qr.make(fit=True)  # <— ini penting!

# Buat image
    img = qr.make_image(fill_color="black", back_color="white")
    buffered = BytesIO()
    img.save(buffered, format="PNG")

# Convert ke Base64 untuk simpan di DB atau tampil di <img>
    qr_code_base64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
    db_user.qr_token = f"data:image/png;base64,{qr_code_base64}"


    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db:Session,user_update:UserUpdate,user_id:int):
    db_user = db.query(models_user.User).filter(models_user.User.id == user_id).first()
    if not db_user:
        return None
    if user_update.fullname:
        db_user.fullname = user_update.fullname
    if user_update.username:
        db_user.username = user_update.username
    if user_update.foto:
        db_user.foto = user_update.foto
    if user_update.gmail:
        db_user.gmail = user_update.gmail
    if user_update.Birthday:
        db_user.Birthday = user_update.Birthday
    if user_update.password:
        db_user.password = pwd_context.hash(user_update.password)
    if user_update.role:
        db_user.role = user_update.role
    db.commit()
    db.refresh(db_user)
    qr_data = {
        "id": db_user.id,
        "username": db_user.username,
        "role": db_user.role
    }

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    qr.add_data(json.dumps(qr_data))
    qr.make(fit=True)  # <— ini penting!

    # Buat image
    img = qr.make_image(fill_color="black", back_color="white")
    buffered = BytesIO()
    img.save(buffered, format="PNG")

    # Convert ke Base64 untuk simpan di DB atau tampil di <img>
    qr_code_base64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
    db_user.qr_token = f"data:image/png;base64,{qr_code_base64}"

    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session,user_id:int):
    db_user= db.query(models_user.User).filter(models_user.User.id == user_id).first()
    if not db_user:
        return None
    db.delete(db_user)
    db.commit()
    return db_user