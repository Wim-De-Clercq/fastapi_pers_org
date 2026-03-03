from pydantic import BaseModel

from pers_org.shared.schema import SystemFields
from pers_org.shared.schema import UpdatedBy


class PersoonRef(BaseModel):
    id: int
    naam: str
    zichtbaarheid: bool

    @classmethod
    def from_orm_model(cls, obj) -> "PersoonRef":
        naam = obj.naam if obj.zichtbaarheid else "Anoniem"
        return cls(id=obj.id, naam=naam, zichtbaarheid=obj.zichtbaarheid)


class OrganisatieResponse(BaseModel):
    id: int
    naam: str
    systemfields: SystemFields
    personen: list[PersoonRef] = []

    @classmethod
    def from_orm_model(cls, obj) -> "OrganisatieResponse":
        return cls(
            id=obj.id,
            naam=obj.naam,
            systemfields=SystemFields(
                updated_at=obj.updated_at,
                updated_by=UpdatedBy(
                    uri=obj.updated_by_uri or "",
                    description=obj.updated_by_description or "",
                ),
            ),
            personen=[PersoonRef.from_orm_model(p) for p in obj.personen],
        )


class OrganisatieCreate(BaseModel):
    naam: str
    systemfields: SystemFields


class OrganisatieUpdate(BaseModel):
    naam: str
    systemfields: SystemFields
