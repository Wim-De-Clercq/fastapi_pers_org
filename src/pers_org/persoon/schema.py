from pydantic import BaseModel, Field

from pers_org.shared.schema import SystemFields
from pers_org.shared.schema import UpdatedBy


class OrganisatieRef(BaseModel):
    id: int
    naam: str


class PersoonBasicResponse(BaseModel):
    """Returned when the caller only has personen:read-basic."""
    id: int
    naam: str  # always "Anoniem"
    zichtbaarheid: bool

    @classmethod
    def from_orm_model(cls, obj) -> "PersoonBasicResponse":
        return cls(id=obj.id, naam="Anoniem", zichtbaarheid=obj.zichtbaarheid)


class PersoonLinks(BaseModel):
    orgs: str


class PersoonFullResponse(BaseModel):
    """Returned when the caller has personen:read."""
    id: int
    naam: str
    zichtbaarheid: bool
    systemfields: SystemFields
    organisaties: list[OrganisatieRef] = []
    links: PersoonLinks = Field(serialization_alias="_links")

    @classmethod
    def from_orm_model(cls, obj) -> "PersoonFullResponse":
        return cls(
            id=obj.id,
            naam=obj.naam if obj.zichtbaarheid else "Anoniem",
            zichtbaarheid=obj.zichtbaarheid,
            systemfields=SystemFields(
                updated_at=obj.updated_at,
                updated_by=UpdatedBy(
                    uri=obj.updated_by_uri or "",
                    description=obj.updated_by_description or "",
                ),
            ),
            organisaties=[
                OrganisatieRef(id=o.id, naam=o.naam) for o in obj.organisaties
            ],
            links=PersoonLinks(orgs=f"/personen/{obj.id}/organisaties"),
        )


class PersoonCreate(BaseModel):
    naam: str
    zichtbaarheid: bool = True
    systemfields: SystemFields


class PersoonUpdate(BaseModel):
    naam: str
    zichtbaarheid: bool
    systemfields: SystemFields
