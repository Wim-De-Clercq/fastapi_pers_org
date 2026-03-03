from datetime import datetime, timezone

from pers_org.persoon.model import Persoon
from pers_org.persoon.schema import PersoonCreate, PersoonUpdate


def build_persoon(data: PersoonCreate) -> Persoon:
    return Persoon(
        naam=data.naam,
        zichtbaarheid=data.zichtbaarheid,
        updated_at=data.systemfields.updated_at or datetime.now(timezone.utc),
        updated_by_uri=data.systemfields.updated_by.uri,
        updated_by_description=data.systemfields.updated_by.description,
    )


def apply_update(persoon: Persoon, data: PersoonUpdate) -> None:
    persoon.naam = data.naam
    persoon.zichtbaarheid = data.zichtbaarheid
    persoon.updated_at = data.systemfields.updated_at or datetime.now(timezone.utc)
    persoon.updated_by_uri = data.systemfields.updated_by.uri
    persoon.updated_by_description = data.systemfields.updated_by.description
