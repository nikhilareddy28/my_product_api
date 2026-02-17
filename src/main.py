from fastapi import FastAPI
from src.api.products import router as product_router
from src.config import engine, Base

app = FastAPI()

# Create tables
Base.metadata.create_all(bind=engine)

app.include_router(product_router)

@app.get("/")
def root():
    return {"message": "Product API is running 🚀"}
@app.get("/health")
def health():
    return {"status": "ok"}
