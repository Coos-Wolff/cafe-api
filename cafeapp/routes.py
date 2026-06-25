from . import service

from flask import Blueprint, render_template, jsonify, request
from .models import Cafe

cafe_bp = Blueprint("cafe", __name__, url_prefix="/cafe")

@cafe_bp.route("/")
def home():
    """Home page
    ---
    tags:
      - General
    responses:
      200:
        description: Rendered HTML home page
    """
    return render_template("index.html"), 200

# HTTP GET - Read Record
@cafe_bp.route("/all")
def get_all_cafes():
    """Get all cafes
    ---
    tags:
      - Cafes
    responses:
      200:
        description: List of all cafes
        schema:
          type: array
          items:
            $ref: '#/definitions/Cafe'
    """
    cafes = service.get_all_cafes()
    return jsonify(cafes), 200

@cafe_bp.route("/all_pagination")
def get_all_pagination():
    """Get all cafes with pagination
    ---
    tags:
      - Cafes
    parameters:
      - name: page
        in: query
        type: integer
        default: 1
      - name: per_page
        in: query
        type: integer
        default: 2
    responses:
      200:
        description: Paginated list of cafes
        schema:
          $ref: '#/definitions/PaginatedCafes'
    """
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 2, type=int)
    cafes = service.get_all_cafes_pagination(page, per_page)
    return jsonify(cafes), 200

@cafe_bp.route("/random")
def get_random_cafe():
    """Get a random cafe
    ---
    tags:
      - Cafes
    responses:
      200:
        description: A randomly selected cafe
        schema:
          $ref: '#/definitions/Cafe'
    """
    cafe = service.get_random_cafe()
    return jsonify(cafe), 200

@cafe_bp.route("/search")
def search_cafe():
    """Search cafes by location
    ---
    tags:
      - Cafes
    parameters:
      - name: location
        in: query
        type: string
        required: true
        description: Location to search for
      - name: page
        in: query
        type: integer
        default: 1
      - name: per_page
        in: query
        type: integer
        default: 2
    responses:
      200:
        description: Paginated cafes matching the location
        schema:
          $ref: '#/definitions/PaginatedCafes'
      400:
        description: Missing location query parameter
        schema:
          $ref: '#/definitions/Error'
      404:
        description: No cafes found at this location
        schema:
          $ref: '#/definitions/Error'
    """
    location = request.args.get('location')
    if not location:
        return jsonify(error="Missing 'location' query parameter"), 400
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 2, type=int)
    result = service.search_cafes(location, page, per_page)
    if not result:
        return jsonify(error="No cafes found at this location"), 404
    return jsonify(result), 200

# HTTP POST - Create Record
@cafe_bp.route("/", methods=["POST"])
def add_cafe():
    """Create a new cafe
    ---
    tags:
      - Cafes
    parameters:
      - in: body
        name: body
        required: true
        schema:
          $ref: '#/definitions/CafeInput'
    responses:
      201:
        description: Cafe created successfully
        schema:
          $ref: '#/definitions/Cafe'
      400:
        description: Missing JSON body
        schema:
          $ref: '#/definitions/Error'
    """
    data = request.get_json()
    if not data:
        return jsonify(error="Missing JSON body"), 400

    cafe = Cafe(
        name=data["name"],
        map_url=data["map_url"],
        img_url=data["img_url"],
        location=data["location"],
        seats=data["seats"],
        has_toilet=bool(data["has_toilet"]),
        has_wifi=bool(data["has_wifi"]),
        has_sockets=bool(data["has_sockets"]),
        can_take_calls=bool(data["can_take_calls"]),
        coffee_price=data["coffee_price"],
    )
    service.add_cafe(cafe)
    return jsonify(cafe.to_dict()), 201


# HTTP PUT/PATCH - Update Record
@cafe_bp.route("/<cafe_id>", methods=["PATCH"])
def patch_cafe(cafe_id):
    """Update the coffee price of a cafe
    ---
    tags:
      - Cafes
    parameters:
      - name: cafe_id
        in: path
        type: integer
        required: true
        description: ID of the cafe to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - coffee_price
          properties:
            coffee_price:
              type: string
              example: "£3.50"
    responses:
      200:
        description: Cafe updated successfully
        schema:
          $ref: '#/definitions/Cafe'
      400:
        description: Missing coffee_price in body
        schema:
          $ref: '#/definitions/Error'
      404:
        description: Cafe not found
        schema:
          $ref: '#/definitions/Error'
    """
    coffee_price = request.get_json().get("coffee_price")
    if not coffee_price:
        return jsonify(error="Missing 'coffee_price' in body"), 400

    cafe = service.update_coffee_price(cafe_id, coffee_price)
    if not cafe:
        return jsonify(error="Cafe not found"), 404
    return jsonify(cafe.to_dict()), 200

# HTTP DELETE - Delete Record
@cafe_bp.route("/<int:cafe_id>", methods=["DELETE"])
def delete_cafe(cafe_id):
    """Delete a cafe
    ---
    tags:
      - Cafes
    parameters:
      - name: cafe_id
        in: path
        type: integer
        required: true
        description: ID of the cafe to delete
    responses:
      200:
        description: Cafe deleted successfully
        schema:
          type: object
          properties:
            message:
              type: string
              example: Cafe deleted
      404:
        description: Cafe not found
        schema:
          $ref: '#/definitions/Error'
    """
    deleted = service.delete_cafe(cafe_id)
    if not deleted:
        return jsonify(error="Cafe not found"), 404
    return jsonify(message="Cafe deleted"), 200

def register_routes(app):
    app.register_blueprint(cafe_bp)