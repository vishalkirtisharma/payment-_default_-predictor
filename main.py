from fastapi import FastAPI,Request
from router.v1 import predict
from auth import oauth2
from router import user
from fastapi.middleware.cors import CORSMiddleware
from log.setup import logger
from config import APP_NAME, APP_VERSION, HOST, PORT
import uvicorn
from db.datebase import engine
from db import model
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION
)


@app.middleware('http')
async def log_requests(request:Request,call_next):
    logger.info(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response status: {response.status_code}")
    return response



@app.get("/health")
def health_check():
    logger.info("Home endpoint accessed")
    return {"status": "healthy", "version": "1.0.0"}

for route in [predict,user,oauth2]:
    app.include_router(route.router)
    
    
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model.Base.metadata.create_all(engine)

if __name__ == "__main__":
    uvicorn.run("main:app --reload", host=HOST, port=PORT, reload=True)