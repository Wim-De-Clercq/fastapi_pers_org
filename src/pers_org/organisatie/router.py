from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from pers_org.auth import require_scope
from pers_org.organisatie.schema import OrganisatieCreate
from pers_org.organisatie.schema import OrganisatieResponse
from pers_org.organisatie.schema import OrganisatieUpdate
from pers_org.organisatie.service import OrganisatieService
from pers_org.persoon.dependencies import persoon_responder

router = APIRouter(prefix="/organisaties", tags=["organisaties"])


@router.get("/", response_model=list[OrganisatieResponse])
async def list_organisaties(
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:read")),
):
    organisaties = await service.get_organisaties()
    return [OrganisatieResponse.from_orm_model(o) for o in organisaties]


@router.post(
    "/",
    response_model=OrganisatieResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_organisatie(
    data: OrganisatieCreate,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:write")),
):
    organisatie = await service.create_organisatie(data)
    return OrganisatieResponse.from_orm_model(organisatie)


@router.get("/{organisatie_id}", response_model=OrganisatieResponse)
async def get_organisatie(
    organisatie_id: int,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:read")),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    return OrganisatieResponse.from_orm_model(organisatie)


@router.put("/{organisatie_id}", response_model=OrganisatieResponse)
async def update_organisatie(
    organisatie_id: int,
    data: OrganisatieUpdate,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:write")),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    organisatie = await service.update_organisatie(organisatie, data)
    return OrganisatieResponse.from_orm_model(organisatie)


@router.delete("/{organisatie_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_organisatie(
    organisatie_id: int,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:write")),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    await service.delete_organisatie(organisatie)


@router.get("/{organisatie_id}/personen")
async def get_personen(
    organisatie_id: int,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:read")),
    respond=Depends(persoon_responder),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    return [respond(p) for p in organisatie.personen]


@router.post(
    "/{organisatie_id}/personen/{persoon_id}",
    response_model=OrganisatieResponse,
)
async def koppel_persoon(
    organisatie_id: int,
    persoon_id: int,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:write")),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    result = await service.add_persoon(organisatie, persoon_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Persoon niet gevonden",
        )
    return OrganisatieResponse.from_orm_model(result)


@router.delete(
    "/{organisatie_id}/personen/{persoon_id}",
    response_model=OrganisatieResponse,
)
async def ontkoppel_persoon(
    organisatie_id: int,
    persoon_id: int,
    service: OrganisatieService = Depends(OrganisatieService),
    _: dict = Depends(require_scope("organisaties:write")),
):
    organisatie = await service.get_organisatie(organisatie_id)
    if organisatie is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organisatie niet gevonden",
        )
    result = await service.remove_persoon(organisatie, persoon_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Persoon niet gevonden",
        )
    return OrganisatieResponse.from_orm_model(result)
