from contextlib import asynccontextmanager

from fastapi import FastAPI

from pers_org.database import engine
from pers_org.exceptions import BusinessRuleViolation, business_rule_violation_handler
from pers_org.persoon.router import router as personen_router
from pers_org.organisatie.router import router as organisaties_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(
    exception_handlers={BusinessRuleViolation: business_rule_violation_handler},
    title="Persoon & Organisatie API",
    description="REST API voor het beheren van personen en organisaties",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(personen_router)
app.include_router(organisaties_router)


@app.get("/health")
async def health():
    return {"status": "ok"}
