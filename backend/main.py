from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from jose import JWTError, jwt
from passlib.context import CryptContext

# Initialize FastAPI app
app = FastAPI(title="Sweet Shop Backend")

# Enable CORS (so frontend like React/Next.js can connect)
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT Secret Key (for demo purpose only)
SECRET_KEY = "yoursecretkey"
ALGORITHM = "HS256"

# Root route
@app.get("/")
def root():
    return {"message": "Welcome to Sweet Shop Backend!"}


# Example: Get list of products
@app.get("/products")
def get_products():
    products = [
        {"id": 1, "name": "Gulab Jamun", "price": 50},
        {"id": 2, "name": "Rasgulla", "price": 40},
        {"id": 3, "name": "Kaju Katli", "price": 60}
    ]
    return {"products": products}


# Example: Get single product by ID
@app.get("/products/{product_id}")
def get_product(product_id: int):
    products = [
        {"id": 1, "name": "Gulab Jamun", "price": 50},
        {"id": 2, "name": "Rasgulla", "price": 40},
        {"id": 3, "name": "Kaju Katli", "price": 60}
    ]
    for p in products:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")


# Example: Dummy user registration
@app.post("/register")
def register_user(username: str, password: str):
    hashed = pwd_context.hash(password)
    return {"username": username, "hashed_password": hashed}


# Example: Dummy login (JWT not fully implemented here)
@app.post("/login")
def login_user(username: str, password: str):
    # For testing — accept any username/password
    token = jwt.encode({"sub": username}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}
