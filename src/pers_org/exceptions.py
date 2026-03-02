from fastapi import Request
from fastapi.responses import JSONResponse


class BusinessRuleViolation(Exception):
    def __init__(self, field: str, message: str) -> None:
        self.field = field
        self.message = message


async def business_rule_violation_handler(
    request: Request, exc: BusinessRuleViolation
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={"detail": [{"field": exc.field, "msg": exc.message}]},
    )
