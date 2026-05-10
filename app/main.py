from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Response
)

from sqlalchemy.orm import Session

from .database import (
    SessionLocal,
    engine
)

from .dependencies import (
    get_current_user
)

from . import (
    models,
    schemas,
    crud
)


models.Base.metadata.create_all(
    bind=engine
)

app = FastAPI()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# =========================
# LOGIN
# =========================

@app.post(
    "/login",
    response_model=schemas.TokenResponse
)
def login(
    login_data: schemas.LoginRequest,
    db: Session = Depends(get_db)
):
    token = crud.login_user(
        db,
        login_data
    )

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    return {"token": token}


# =========================
# USERS
# =========================

@app.post(
    "/user",
    response_model=schemas.UserOut,
    status_code=201
)
def create_user(
    user_data: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    existing_user = crud.get_user_by_username(
        db,
        user_data.username
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    return crud.create_user(
        db,
        user_data
    )


@app.get(
    "/user",
    response_model=list[schemas.UserOut]
)
def get_users(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    if current_user.role != "admin":
        raise HTTPException(
            status_code=403
        )

    return crud.get_users(db)


@app.get(
    "/user/{user_id}",
    response_model=schemas.UserOut
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = crud.get_user(
        db,
        user_id
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


@app.patch(
    "/user/{user_id}",
    response_model=schemas.UserOut
)
def update_user(
    user_id: int,
    user_data: schemas.UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    is_admin = current_user.role == "admin"

    is_owner = current_user.id == user_id

    if not is_admin and not is_owner:
        raise HTTPException(
            status_code=403
        )

    if (
        user_data.role is not None
        and not is_admin
    ):
        raise HTTPException(
            status_code=403,
            detail="Only admin can change role"
        )

    updated_user = crud.update_user(
        db,
        user_id,
        user_data
    )

    if not updated_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return updated_user


@app.delete(
    "/user/{user_id}",
    status_code=204
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    is_admin = current_user.role == "admin"

    is_owner = current_user.id == user_id

    if not is_admin and not is_owner:
        raise HTTPException(
            status_code=403
        )

    deleted_user = crud.delete_user(
        db,
        user_id
    )

    if not deleted_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return Response(
        status_code=204
    )


# =========================
# ADVERTISEMENTS
# =========================

@app.post(
    "/advertisement",
    response_model=schemas.AdvertisementOut,
    status_code=201
)
def create_ad(
    ad_data: schemas.AdvertisementCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    return crud.create_ad(
        db,
        ad_data,
        current_user.id
    )


@app.get(
    "/advertisement/{ad_id}",
    response_model=schemas.AdvertisementOut
)
def get_ad(
    ad_id: int,
    db: Session = Depends(get_db)
):
    ad = crud.get_ad(
        db,
        ad_id
    )

    if not ad:
        raise HTTPException(
            status_code=404,
            detail="Advertisement not found"
        )

    return ad


@app.patch(
    "/advertisement/{ad_id}",
    response_model=schemas.AdvertisementOut
)
def update_ad(
    ad_id: int,
    ad_data: schemas.AdvertisementUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    ad = crud.get_ad(
        db,
        ad_id
    )

    if not ad:
        raise HTTPException(
            status_code=404,
            detail="Advertisement not found"
        )

    is_admin = current_user.role == "admin"

    is_owner = ad.owner_id == current_user.id

    if not is_admin and not is_owner:
        raise HTTPException(
            status_code=403
        )

    return crud.update_ad(
        db,
        ad_id,
        ad_data
    )


@app.delete(
    "/advertisement/{ad_id}",
    status_code=204
)
def delete_ad(
    ad_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if not current_user:
        raise HTTPException(
            status_code=401
        )

    ad = crud.get_ad(
        db,
        ad_id
    )

    if not ad:
        raise HTTPException(
            status_code=404,
            detail="Advertisement not found"
        )

    is_admin = current_user.role == "admin"

    is_owner = ad.owner_id == current_user.id

    if not is_admin and not is_owner:
        raise HTTPException(
            status_code=403
        )

    crud.delete_ad(
        db,
        ad_id
    )

    return Response(
        status_code=204
    )


@app.get("/advertisement")
def search_ads(
    title: str = None,
    min_price: float = None,
    max_price: float = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    return crud.search_ads(
        db,
        title,
        min_price,
        max_price,
        limit,
        offset
    )