from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from pers_org.auth import get_current_user
from pers_org.persoon.model import Persoon
from pers_org.persoon.schema import PersoonBasicResponse
from pers_org.persoon.schema import PersoonFullResponse
from pers_org.persoon.service import PersoonService


def persoon_responder(user: dict = Depends(get_current_user)):
    if "personen:read" in user.get("scopes", []):
        return PersoonFullResponse.from_orm_model
    return PersoonBasicResponse.from_orm_model


async def existing_persoon(
    persoon_id: int,
    service: PersoonService = Depends(PersoonService),
) -> Persoon:
    persoon = await service.get_persoon(persoon_id)
    if persoon is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Persoon niet gevonden",
        )
    return persoon
