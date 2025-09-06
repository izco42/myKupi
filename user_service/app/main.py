from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.v1.endpoints import user
from api.v1.endpoints import ticket
from api.v1.endpoints import metrics
from api.v1.endpoints import coupon
from api.v1.endpoints import revenue
from core.db import init_db

app = FastAPI()

app.add_middleware(
	CORSMiddleware,
	# allow_origins=["http://localhost:8081"],
    allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    init_db()

app.include_router(user.router, prefix="/users", tags=["user"])
app.include_router(ticket.router, prefix="/tickets", tags=["ticket"])
app.include_router(metrics.router, prefix="/metrics", tags=["metrics"])
app.include_router(coupon.router, prefix="/coupons", tags=["coupon"])
app.include_router(revenue.router, prefix="/revenue", tags=["revenue"])


