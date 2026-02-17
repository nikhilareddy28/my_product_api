📦 Product Catalog API with Redis Caching
🚀 Overview

This project is a high-performance backend API for managing a product catalog.
It implements the Cache-Aside pattern using Redis to improve response times and reduce database load.

The system is fully containerized using Docker & Docker Compose, making it production-ready and easy to deploy.

🏗 Tech Stack

FastAPI – Backend framework

Redis – Distributed caching

SQLite – Persistent database

SQLAlchemy – ORM

Docker & Docker Compose – Container orchestration

Pytest – Automated testing

🧠 Caching Strategy (Cache-Aside Pattern)
🔹 Read Flow (GET /products/{id})

Check Redis for product data

If found → Cache HIT 🚀

If not found → Cache MISS ❌

Fetch from database

Store in Redis with TTL

Return response

🔹 Write Flow (POST / PUT / DELETE)

Update database first

Invalidate corresponding Redis cache entry

Future GET requests re-fetch from database

This ensures:

Reduced database load

Faster response times

Data consistency

📂 Project Structure
'my-product-api/
│
├── src/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── main.py
│   ├── config.py
│
├── tests/
│   └── test_products.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md '

⚙️ Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/your-username/my-product-api.git
cd my-product-api

2️⃣ Run with Docker (Recommended)
docker compose up --build


Open in browser:

http://localhost:8080/docs

3️⃣ Run Tests

Inside Docker:

docker compose exec api-service pytest


Or locally:

python -m pytest

📡 API Endpoints
Method	Endpoint	Description
POST	/products/	Create product
GET	/products/{id}	Retrieve product
PUT	/products/{id}	Update product
DELETE	/products/{id}	Delete product
GET	/health	Health check
🧪 Example Request
Create Product
{
  "name": "Gaming Laptop",
  "description": "RTX 4060 16GB RAM",
  "price": 1499.99,
  "stock_quantity": 10
}

🔥 Cache Demonstration

Example logs:

Cache MISS ❌
Cache HIT 🚀


After update:

Cache MISS ❌
Cache HIT 🚀


After delete:

404 Not Found

🐳 Docker Services

api-service

redis

All services run with:

docker compose up

🔐 Environment Variables

See .env.example

API_PORT=8080
DATABASE_URL=sqlite:///./products.db
REDIS_HOST=redis
REDIS_PORT=6379
CACHE_TTL_SECONDS=60



🎯 Key Features

✔ Cache-Aside pattern implementation
✔ Redis TTL-based caching
✔ Cache invalidation on update/delete
✔ Graceful Redis error handling
✔ Dockerized architecture
✔ Automated tests
✔ Production-ready structure

🏁 Conclusion

This project demonstrates real-world backend engineering concepts:

Performance optimization

Distributed caching

Data consistency management

Containerized deployment

Scalable architecture design