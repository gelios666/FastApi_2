from sqlalchemy.orm import Session

from . import models
from . import schemas
from . import auth


# =========================
# USERS
# =========================

def create_user(
    db: Session,
    user_data: schemas.UserCreate
):
    hashed_password = auth.hash_password(
        user_data.password
    )

    db_user = models.User(
        username=user_data.username,
        password=hashed_password,
        role="user"
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user


def get_user(
    db: Session,
    user_id: int
):
    return db.query(models.User).filter(
        models.User.id == user_id
    ).first()


def get_users(db: Session):
    return db.query(models.User).all()


def get_user_by_username(
    db: Session,
    username: str
):
    return db.query(models.User).filter(
        models.User.username == username
    ).first()


def update_user(
    db: Session,
    user_id: int,
    user_data: schemas.UserUpdate
):
    user = get_user(db, user_id)

    if not user:
        return None

    update_data = user_data.dict(
        exclude_unset=True
    )

    if "password" in update_data:
        update_data["password"] = (
            auth.hash_password(
                update_data["password"]
            )
        )

    for field, value in update_data.items():
        setattr(user, field, value)

    db.commit()

    db.refresh(user)

    return user


def delete_user(
    db: Session,
    user_id: int
):
    user = get_user(db, user_id)

    if not user:
        return None

    db.delete(user)

    db.commit()

    return user


# =========================
# LOGIN
# =========================

def login_user(
    db: Session,
    login_data: schemas.LoginRequest
):
    user = get_user_by_username(
        db,
        login_data.username
    )

    if not user:
        return None

    valid_password = auth.verify_password(
        login_data.password,
        user.password
    )

    if not valid_password:
        return None

    token = auth.create_token(
        user.id,
        user.role
    )

    return token


# =========================
# ADVERTISEMENTS
# =========================

def create_ad(
    db: Session,
    ad_data: schemas.AdvertisementCreate,
    owner_id: int
):
    db_ad = models.Advertisement(
        title=ad_data.title,
        description=ad_data.description,
        price=ad_data.price,
        owner_id=owner_id
    )

    db.add(db_ad)

    db.commit()

    db.refresh(db_ad)

    return db_ad


def get_ad(
    db: Session,
    ad_id: int
):
    return db.query(models.Advertisement).filter(
        models.Advertisement.id == ad_id
    ).first()


def update_ad(
    db: Session,
    ad_id: int,
    ad_data: schemas.AdvertisementUpdate
):
    ad = get_ad(db, ad_id)

    if not ad:
        return None

    update_data = ad_data.dict(
        exclude_unset=True
    )

    for field, value in update_data.items():
        setattr(ad, field, value)

    db.commit()

    db.refresh(ad)

    return ad


def delete_ad(
    db: Session,
    ad_id: int
):
    ad = get_ad(db, ad_id)

    if not ad:
        return None

    db.delete(ad)

    db.commit()

    return ad


def search_ads(
    db: Session,
    title: str = None,
    min_price: float = None,
    max_price: float = None,
    limit: int = 10,
    offset: int = 0
):
    query = db.query(models.Advertisement)

    if title:
        query = query.filter(
            models.Advertisement.title.ilike(
                f"%{title}%"
            )
        )

    if min_price is not None:
        query = query.filter(
            models.Advertisement.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            models.Advertisement.price <= max_price
        )

    total = query.count()

    items = query.offset(offset).limit(limit).all()

    return {
        "total": total,
        "items": items
    }