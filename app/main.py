import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from arq import create_pool
from arq.connections import RedisSettings

from app.auth.routes import router as auth_router
from app.employees.routes import router as employee_router
from app.trainings.routes import router as training_router
from app.database.database import Base, engine
from app.sections.routes import router as section_router  # Ensure service is imported

# THE LIFESPAN - Handles startup and shutdown cleanly
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 1. DATABASE SETUP (The Async Way)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database tables created/verified")
    
    # 2. REDIS SETUP (Detect if we are on Mac or Docker)
    redis_host = os.getenv("REDIS_HOST", "localhost")
    app.state.arq_pool = await create_pool(
        RedisSettings(host=redis_host, port=6379)
    )
    print(f"✅ Redis connected to: {redis_host}")
    
    yield  # The app runs while it's "yielding"
    
    # 3. SHUTDOWN LOGIC
    await app.state.arq_pool.close()
    print("🛑 Shutdown Complete: Redis connection closed")

# Initialize the app with the lifespan
app = FastAPI(lifespan=lifespan)

# Include your routers
app.include_router(auth_router)
app.include_router(employee_router)
app.include_router(training_router)
app.include_router(section_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

if __name__ == "__main__":
    import uvicorn
    # When running locally, uvicorn will use the lifespan above
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)