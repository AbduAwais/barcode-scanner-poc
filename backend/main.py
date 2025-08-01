from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow CORS (for frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root route for health check
@app.get("/")
def read_root():
    return {"message": "API is working"}

# Mock product database
PRODUCTS = {
    "123456789012": {
        "name": "Lays Classic Chips",
        "description": "Crispy potato chips lightly salted.",
        "price": "$2.99"
    },
    "987654321098": {
        "name": "Doritos Nacho Cheese",
        "description": "Bold cheesy flavored tortilla chips.",
        "price": "$3.49"
    }
}

# Request model
class BarcodeRequest(BaseModel):
    barcode: str

# Barcode lookup endpoint
@app.post("/lookup")
def lookup_product(request: BarcodeRequest):
    product = PRODUCTS.get(request.barcode)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"product": product}
