from fastapi import FastAPI
from database import Base, engine
import models
from routers import auth, transactions

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Expense Tracker API")

app.include_router(auth.router)
app.include_router(transactions.router)


@app.get("/")
def root():
    return {"message": "Expense Tracker API"}
