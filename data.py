LISTINGS = [
    {"id": 1, "title": "Chill Studio near SJSU", "location": "San Jose, CA", "price": 120000, "description": "Minimalist studio close to campus."},
    {"id": 2, "title": "Sunny One-Bedroom", "location": "Santa Clara, CA", "price": 150000, "description": "Bright 1BR with desk space."},
    {"id": 3, "title": "Quiet Suburban Room", "location": "Cupertino, CA", "price": 950, "description": "Private room in a quiet neighborhood."}
]

def get_listing(listing_id: int):
    return next((l for l in LISTINGS if l["id"] == listing_id), None)
