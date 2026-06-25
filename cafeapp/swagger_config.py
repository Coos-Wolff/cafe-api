swagger_template = {
    "info": {
        "title": "Cafe API",
        "description": "API for managing cafes",
        "version": "1.0.0",
    },
    "definitions": {
        "Cafe": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "map_url": {"type": "string"},
                "img_url": {"type": "string"},
                "location": {"type": "string"},
                "seats": {"type": "string"},
                "has_toilet": {"type": "boolean"},
                "has_wifi": {"type": "boolean"},
                "has_sockets": {"type": "boolean"},
                "can_take_calls": {"type": "boolean"},
                "coffee_price": {"type": "string"},
            }
        },
        "CafeInput": {
            "type": "object",
            "required": ["name", "map_url", "img_url", "location", "seats",
                         "has_toilet", "has_wifi", "has_sockets", "can_take_calls", "coffee_price"],
            "properties": {
                "name": {"type": "string", "example": "Cafe Central"},
                "map_url": {"type": "string", "example": "https://maps.example.com/central"},
                "img_url": {"type": "string", "example": "https://img.example.com/central.jpg"},
                "location": {"type": "string", "example": "London"},
                "seats": {"type": "string", "example": "20"},
                "has_toilet": {"type": "boolean", "example": True},
                "has_wifi": {"type": "boolean", "example": True},
                "has_sockets": {"type": "boolean", "example": True},
                "can_take_calls": {"type": "boolean", "example": False},
                "coffee_price": {"type": "string", "example": "£2.50"},
            }
        },
        "PaginatedCafes": {
            "type": "object",
            "properties": {
                "cafes": {
                    "type": "array",
                    "items": {"$ref": "#/definitions/Cafe"}
                },
                "page": {"type": "integer"},
                "per_page": {"type": "integer"},
                "total": {"type": "integer"},
                "has_next": {"type": "boolean"},
                "has_prev": {"type": "boolean"},
            }
        },
        "Error": {
            "type": "object",
            "properties": {
                "error": {"type": "string"}
            }
        }
    }
}