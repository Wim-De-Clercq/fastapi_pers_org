from datetime import datetime, timezone

from pers_org.organisatie.model import Organisatie
from pers_org.organisatie.schema import OrganisatieCreate, OrganisatieUpdate


def build_organisatie(data: OrganisatieCreate) -> Organisatie:
    return Organisatie(
        naam=data.naam,
        updated_at=data.systemfields.updated_at or datetime.now(timezone.utc),
        updated_by_uri=data.systemfields.updated_by.uri,
        updated_by_description=data.systemfields.updated_by.description,
    )


def apply_update(organisatie: Organisatie, data: OrganisatieUpdate) -> None:
    organisatie.naam = data.naam
    organisatie.updated_at = data.systemfields.updated_at or datetime.now(timezone.utc)
    organisatie.updated_by_uri = data.systemfields.updated_by.uri
    organisatie.updated_by_description = data.systemfields.updated_by.description
