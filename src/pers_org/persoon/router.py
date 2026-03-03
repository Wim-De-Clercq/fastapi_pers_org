from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from pers_org.persoon import permissions
from pers_org.persoon.dependencies import existing_persoon
from pers_org.persoon.dependencies import persoon_responder
from pers_org.persoon.model import Persoon
from pers_org.persoon.schema import OrganisatieRef
from pers_org.persoon.schema import PersoonCreate
from pers_org.persoon.schema import PersoonUpdate
from pers_org.persoon.service import PersoonService

router = APIRouter(prefix="/personen", tags=["personen"])


@router.get("/", dependencies=[Depends(permissions.can_list)])
async def list_personen(
    service: PersoonService = Depends(PersoonService),
    respond=Depends(persoon_responder),
):
    personen = await service.get_personen()
    return [respond(p) for p in personen]


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(permissions.can_create)],
)
async def create_persoon(
    data: PersoonCreate,
    service: PersoonService = Depends(PersoonService),
    respond=Depends(persoon_responder),
):
    persoon = await service.create_persoon(data)
    return respond(persoon)


@router.get("/{persoon_id}", dependencies=[Depends(permissions.can_read)])
async def get_persoon(
    persoon: Persoon = Depends(existing_persoon),
    respond=Depends(persoon_responder),
):
    return respond(persoon)


@router.put("/{persoon_id}", dependencies=[Depends(permissions.can_update)])
async def update_persoon(
    data: PersoonUpdate,
    persoon: Persoon = Depends(existing_persoon),
    service: PersoonService = Depends(PersoonService),
    respond=Depends(persoon_responder),
):
    persoon = await service.update_persoon(persoon, data)
    return respond(persoon)


@router.delete(
    "/{persoon_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(permissions.can_delete)],
)
async def delete_persoon(
    persoon: Persoon = Depends(existing_persoon),
    service: PersoonService = Depends(PersoonService),
):
    await service.delete_persoon(persoon)


@router.get("/{persoon_id}/organisaties", dependencies=[Depends(permissions.can_read)])
async def get_organisaties(persoon: Persoon = Depends(existing_persoon)):
    return [OrganisatieRef(id=o.id, naam=o.naam) for o in persoon.organisaties]


@router.post(
    "/{persoon_id}/organisaties/{org_id}",
    dependencies=[Depends(permissions.can_update)],
)
async def koppel_organisatie(
    org_id: int,
    persoon: Persoon = Depends(existing_persoon),
    service: PersoonService = Depends(PersoonService),
    respond=Depends(persoon_responder),
):
    result = await service.add_organisatie(persoon, org_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    return respond(result)


@router.delete(
    "/{persoon_id}/organisaties/{org_id}",
    dependencies=[Depends(permissions.can_delete)],
)
async def ontkoppel_organisatie(
    org_id: int,
    persoon: Persoon = Depends(existing_persoon),
    service: PersoonService = Depends(PersoonService),
    respond=Depends(persoon_responder),
):
    result = await service.remove_organisatie(persoon, org_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    return respond(result)
