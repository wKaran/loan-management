from fastapi import FastAPI
from src.lending_system.routers.auth import router as auth_router
from src.lending_system.routers.borrower import router as borrower_router
from src.lending_system.routers.lender import router as lender_router

app = FastAPI(title='Lending System')

app.include_router(auth_router)
app.include_router(borrower_router)
app.include_router(lender_router)