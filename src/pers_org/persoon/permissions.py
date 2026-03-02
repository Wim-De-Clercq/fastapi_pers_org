from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from pers_org.auth import get_current_user
from pers_org.persoon.dependencies import existing_persoon
from pers_org.persoon.model import Persoon

_FORBIDDEN = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN,
    detail="Insufficient permissions",
)


async def can_list(user: dict = Depends(get_current_user)) -> None:
    scopes = set(user.get("scopes", []))
    if not (scopes & {"personen:read", "personen:read-basic"}):
        raise _FORBIDDEN


async def can_create(user: dict = Depends(get_current_user)) -> None:
    if "personen:write" not in user.get("scopes", []):
        raise _FORBIDDEN


async def can_read(
    persoon: Persoon = Depends(existing_persoon),
    user: dict = Depends(get_current_user),
) -> None:
    scopes = set(user.get("scopes", []))
    if not (scopes & {"personen:read", "personen:read-basic"}):
        raise _FORBIDDEN
    if not persoon.zichtbaarheid and "personen:read" not in scopes:
        raise _FORBIDDEN


async def can_update(
    persoon: Persoon = Depends(existing_persoon),
    user: dict = Depends(get_current_user),
) -> None:
    _require_write(persoon, user)


async def can_delete(
    persoon: Persoon = Depends(existing_persoon),
    user: dict = Depends(get_current_user),
) -> None:
    _require_write(persoon, user)


def _require_write(persoon: Persoon, user: dict) -> None:
    scopes = set(user.get("scopes", []))
    if "personen:write" not in scopes:
        raise _FORBIDDEN
    if not persoon.zichtbaarheid and "personen:read" not in scopes:
        raise _FORBIDDEN
