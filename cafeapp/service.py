from . import repository

def get_random_cafe():
    cafe = repository.get_random_cafe()
    if cafe is None:
        return None
    return cafe.to_dict()

def get_all_cafes():
    cafes = repository.get_all_cafes()
    if cafes is None:
        return None
    return [cafe.to_dict() for cafe in cafes]

def get_all_cafes_pagination(page, per_page):
    pagination = repository.get_all_cafes_pagination(page, per_page)
    return {
        "cafes": [cafe.to_dict() for cafe in pagination.items],
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "has_next": pagination.has_next,
        "has_prev": pagination.has_prev,
    }

def search_cafes(location, page, per_page):
    pagination = repository.search_cafes(location, page, per_page)
    if not pagination.items:
        return None
    return {
        "cafes": [cafe.to_dict() for cafe in pagination.items],
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "has_next": pagination.has_next,
        "has_prev": pagination.has_prev,
    }

def add_cafe(cafe):
    return repository.add_cafe(cafe)

def update_coffee_price(cafe_id, coffee_price):
    return repository.update_coffee_price(cafe_id, coffee_price)

def delete_cafe(cafe_id):
    return repository.delete_cafe(cafe_id)