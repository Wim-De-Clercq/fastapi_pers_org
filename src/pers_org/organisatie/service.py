from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from pers_org.database import get_db
from pers_org.organisatie import mapper
from pers_org.organisatie import rules
from pers_org.organisatie.model import Organisatie
from pers_org.organisatie.schema import OrganisatieCreate
from pers_org.organisatie.schema import OrganisatieUpdate


class OrganisatieService:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def get_organisaties(self) -> list[Organisatie]:
        result = await self.db.execute(select(Organisatie))
        return list(result.scalars().all())

    async def get_organisatie(self, organisatie_id: int) -> Organisatie | None:
        result = await self.db.execute(
            select(Organisatie).where(Organisatie.id == organisatie_id)
        )
        return result.scalar_one_or_none()

    async def create_organisatie(self, data: OrganisatieCreate) -> Organisatie:
        organisatie = mapper.build_organisatie(data)
        rules.check(organisatie)
        self.db.add(organisatie)
        await self.db.flush()
        await self.db.refresh(organisatie)
        return organisatie

    async def update_organisatie(
        self, organisatie: Organisatie, data: OrganisatieUpdate
    ) -> Organisatie:
        mapper.apply_update(organisatie, data)
        rules.check(organisatie)
        await self.db.flush()
        await self.db.refresh(organisatie)
        return organisatie

    async def delete_organisatie(self, organisatie: Organisatie) -> None:
        await self.db.delete(organisatie)

    async def add_persoon(
        self, organisatie: Organisatie, persoon_id: int
    ) -> Organisatie | None:
        from pers_org.persoon.model import Persoon

        result = await self.db.execute(
            select(Persoon).where(Persoon.id == persoon_id)
        )
        persoon = result.scalar_one_or_none()
        if persoon is None:
            return None
        if persoon not in organisatie.personen:
            organisatie.personen.append(persoon)
            await self.db.flush()
            await self.db.refresh(organisatie)
        return organisatie

    async def remove_persoon(
        self, organisatie: Organisatie, persoon_id: int
    ) -> Organisatie | None:
        from pers_org.persoon.model import Persoon

        result = await self.db.execute(
            select(Persoon).where(Persoon.id == persoon_id)
        )
        persoon = result.scalar_one_or_none()
        if persoon is None:
            return None
        if persoon in organisatie.personen:
            organisatie.personen.remove(persoon)
            await self.db.flush()
            await self.db.refresh(organisatie)
        return organisatie
