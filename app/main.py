from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from app.routers.employee import router as employee_router
from app.routers.auth import router as auth_router

app = FastAPI(
    title="Employee Management API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # React
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    employee_router,
    prefix="/employees",
    tags=["Employees"]
)

@app.get("/")
def root():
    return {"message": "Employee Management API is running"}

app.include_router(auth_router)