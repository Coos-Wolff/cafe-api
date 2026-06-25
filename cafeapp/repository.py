import random

from sqlalchemy import func, select
from .models import db, Cafe

def get_random_cafe():
    count = db.session.scalar(select(func.count()).select_from(Cafe))
    if count == 0:
        return None
    offset = random.randrange(count)
    return db.session.scalar(select(Cafe).offset(offset))

def get_all_cafes():
    return db.session.scalars(select(Cafe)).all()

def get_all_cafes_pagination(page, per_page):
    return db.paginate(
        db.select(Cafe).order_by(Cafe.id),
        page=page,
        per_page=per_page,
        error_out=False
    )

def search_cafes(location, page, per_page):
   return db.paginate(
       db.select(Cafe).where(Cafe.location.ilike(f"%{location}%")).order_by(Cafe.id),
       page=page,
       per_page=per_page,
       error_out=False
   )

def add_cafe(cafe):
    try:
        db.session.add(cafe)
        db.session.commit()
        return cafe
    except Exception as ex:
        db.session.rollback()
        raise ex

def update_coffee_price(cafe_id, coffee_price):
    cafe = db.session.get(Cafe, cafe_id)
    if cafe is None:
        return None
    try:
        cafe.coffee_price = coffee_price
        db.session.commit()
        return cafe
    except Exception as ex:
        db.session.rollback()
        raise ex

def delete_cafe(cafe_id):
    cafe = db.session.get(Cafe, cafe_id)
    if cafe is None:
        return False
    try:
        db.session.delete(cafe)
        db.session.commit()
        return True
    except Exception as ex:
        db.session.rollback()
        raise ex