from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.database import engine, Base
from routes.ingredients import router as ingredient_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Ingredient Analyzer API")

# CORS middleware to allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(ingredient_router, prefix="/api", tags=["ingredients"])

@app.get("/")
def read_root():
    return {"message": "Smart Ingredient Analyzer API is running"}